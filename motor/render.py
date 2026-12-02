#!/usr/bin/env python3
"""
BRABO Motion — renderiza uma peça HTML (feita a partir de assets/template.html) em MP4.

Captura frame a frame num Chromium headless (Playwright) chamando window.__seek(n),
e entrega os frames ao ffmpeg. Também gera stills, montagens de revisão e um QA
automático (margem, sobreposição, eyebrow/rodapé, frames vazios, cortes secos, fontes, linha do tempo).

Uso:
  python render.py peca.html --stills 0,45,90 --montage   # frames-chave numa imagem só (rápido)
  python render.py peca.html --transitions                # uma linha de frames por passagem de cena
  python render.py peca.html -o peca.mp4 --sheet          # vídeo + contact sheet
  python render.py peca.html -o peca.mp4 --range 0:120    # renderiza só um trecho
  python render.py peca.html -o final.mp4 --best          # qualidade máxima (mais lento)

Captura padrão: JPEG q95 pelo protocolo do Chrome (~2x mais rápido que PNG, sem perda
visível depois do H.264). Use --png para captura sem perda.

Requisitos: pip install playwright pillow && playwright install chromium ; ffmpeg no PATH.
"""
import argparse
import base64
import functools
import http.server
import io
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

CHECK_JS = r"""
() => {
  const M = window.__MOTION, sx = M.safe.x, sy = M.safe.y;
  const stage = document.querySelector('#stage');
  const blurOf = cs => { const m = cs.filter.match(/blur\(([\d.]+)px\)/); return m ? parseFloat(m[1]) : 0; };
  const settled = n => { const cs = getComputedStyle(n); return parseFloat(cs.opacity) >= 0.98 && blurOf(cs) <= 0.6; };
  const visible = el => {           // opacidade efetiva e ausência de blur na cadeia até o stage
    let o = 1;
    for (let n = el; n && n !== stage; n = n.parentElement) {
      const cs = getComputedStyle(n);
      if (cs.display === 'none' || cs.visibility === 'hidden') return 0;
      o *= parseFloat(cs.opacity);
      if (blurOf(cs) > 0.6) return 0;
    }
    return o;
  };
  const rectOf = el => {
    if (el.dataset.check === 'box') return el.getBoundingClientRect();
    const parts = el.querySelectorAll('.w,.ch');
    if (parts.length) {
      let u = null;
      for (const p of parts) {
        if (!settled(p)) continue;
        const r = p.getBoundingClientRect(); if (r.width < 1) continue;
        u = u ? { left: Math.min(u.left, r.left), top: Math.min(u.top, r.top), right: Math.max(u.right, r.right), bottom: Math.max(u.bottom, r.bottom) }
              : { left: r.left, top: r.top, right: r.right, bottom: r.bottom };
      }
      return u;
    }
    if (el.textContent.trim()) { const rg = document.createRange(); rg.selectNodeContents(el); return rg.getBoundingClientRect(); }
    return el.getBoundingClientRect();
  };
  const name = el => el.id ? '#' + el.id : (el.textContent || '').trim().slice(0, 32);
  const items = [];
  for (const el of stage.querySelectorAll('[data-check]')) {
    if (visible(el) < 0.98) continue;
    const r = rectOf(el); if (!r || (r.right - r.left) < 1 || (r.bottom - r.top) < 1) continue;
    items.push({ el, r });
  }
  const out = [];
  for (const { el, r } of items) {
    if (r.left < sx - .5 || r.top < sy - .5 || r.right > M.width - sx + .5 || r.bottom > M.height - sy + .5)
      out.push(['fora da margem segura', name(el), [r.left, r.top, r.right, r.bottom].map(Math.round).join(',')]);
  }
  for (let i = 0; i < items.length; i++) for (let j = i + 1; j < items.length; j++) {
    const a = items[i], b = items[j];
    if (a.el.contains(b.el) || b.el.contains(a.el)) continue;
    const ix = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left);
    const iy = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
    if (ix > 2 && iy > 2) out.push(['sobreposição', name(a.el) + ' × ' + name(b.el), Math.round(ix) + 'x' + Math.round(iy) + 'px']);
  }
  return out;
}
"""

# Mobília de slide que a skill proíbe: eyebrow (texto miúdo logo acima de um título),
# texto miúdo colado nas bordas (rodapé, contador, legenda, coordenadas) e linha de rodapé.
# Rótulos dentro de SVG, de .card ou de data-check="box" (telas de produto) são conteúdo.
EDGE_JS = r"""
() => {
  const M = window.__MOTION, W = M.width, H = M.height, base = Math.min(W, H);
  const stage = document.querySelector('#stage');
  const skip = el => el.closest('svg, .card, [data-check="box"], .bg-layer');
  const eff = el => { let o = 1; for (let n = el; n && n !== stage; n = n.parentElement) { const cs = getComputedStyle(n); if (cs.display === 'none' || cs.visibility === 'hidden') return 0; o *= parseFloat(cs.opacity); } return o; };
  const name = el => el.id ? '#' + el.id : (el.textContent || '').trim().slice(0, 28) || '<' + el.tagName.toLowerCase() + '>';
  const blocks = new Set();
  for (const el of stage.querySelectorAll('*')) {
    if (![...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) continue;
    if (skip(el) || eff(el) < .6) continue;
    let b = el;
    while (b.parentElement && b.parentElement !== stage && getComputedStyle(b).display.startsWith('inline')) b = b.parentElement;
    blocks.add(b);
  }
  const items = [...blocks].map(el => {
    const rg = document.createRange(); rg.selectNodeContents(el);
    return { el, r: rg.getBoundingClientRect(), fs: parseFloat(getComputedStyle(el).fontSize) };
  }).filter(i => i.r.width > 1 && i.r.right > 0 && i.r.left < W && i.r.bottom > 0 && i.r.top < H);
  const out = [];
  for (const i of items) {
    if (i.fs > base * 0.04) continue;
    if (i.r.bottom >= H * 0.86) out.push(['rodapé (proibido)', name(i.el), `texto de ${Math.round(i.fs)}px a ${Math.round(H - i.r.bottom)}px da base`]);
    else if (i.r.top <= H * 0.10) out.push(['texto miúdo na borda superior (proibido)', name(i.el), `${Math.round(i.fs)}px a ${Math.round(i.r.top)}px do topo`]);
  }
  for (const a of items) for (const b of items) {
    if (a === b || b.fs < base * 0.055 || a.fs > b.fs * 0.45) continue;
    const gap = b.r.top - a.r.bottom, ox = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left);
    if (gap >= -4 && gap < b.fs * 1.6 && (ox > 0 || Math.abs(a.r.left - b.r.left) < 40))
      out.push(['eyebrow (proibido)', name(a.el) + ' sobre ' + name(b.el), `${Math.round(a.fs)}px logo acima de ${Math.round(b.fs)}px`]);
  }
  for (const el of stage.querySelectorAll('div, hr, span, i, p')) {
    if (skip(el) || eff(el) < .3) continue;
    const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
    if (r.width < W * 0.4 || r.top < H * 0.82 || r.top > H) continue;
    const hair = r.height > 0 && r.height <= 3 && (cs.backgroundColor !== 'rgba(0, 0, 0, 0)' || cs.backgroundImage !== 'none');
    const border = parseFloat(cs.borderTopWidth) > 0 && cs.borderTopStyle !== 'none';
    if (hair || border) out.push(['linha de rodapé (proibido)', name(el), `${Math.round(r.width)}px de largura a ${Math.round(H - r.top)}px da base`]);
  }
  return out;
}
"""

# Conteúdo visível: texto, SVG, imagem ou forma pintada que não seja fundo (camadas .bg-layer
# e qualquer coisa que cubra ≥ 90% do quadro contam como fundo).
CONTENT_JS = r"""
({ root, minOpacity, maxBlur, limit }) => {
  const M = window.__MOTION, W = M.width, H = M.height;
  const stage = document.querySelector('#stage');
  const base = root ? document.getElementById(root) : stage;
  if (!base) return [];
  const blurOf = cs => { const m = cs.filter.match(/blur\(([\d.]+)px\)/); return m ? parseFloat(m[1]) : 0; };
  const eff = el => {
    let o = 1, b = 0;
    for (let n = el; n && n !== stage; n = n.parentElement) {
      const cs = getComputedStyle(n);
      if (cs.display === 'none' || cs.visibility === 'hidden') return [0, 0];
      o *= parseFloat(cs.opacity); b += blurOf(cs);
    }
    return [o, b];
  };
  const name = el => el.id ? '#' + el.id : (el.textContent || '').trim().slice(0, 24) || '<' + el.tagName.toLowerCase() + '>';
  const svgInk = svg => [...svg.querySelectorAll('path,line,polyline,polygon,circle,ellipse,rect,text,image,use')].some(n => {
    const cs = getComputedStyle(n);
    if (cs.display === 'none' || parseFloat(cs.opacity) === 0) return false;
    if (n.tagName === 'image' || n.tagName === 'use' || n.tagName === 'text') return true;
    const fill = cs.fill !== 'none' && cs.fill !== 'transparent' && parseFloat(cs.fillOpacity) > 0;
    const da = cs.strokeDasharray, hidden = da !== 'none' && parseFloat(cs.strokeDashoffset) >= parseFloat(da) - .5;
    const stroke = cs.stroke !== 'none' && parseFloat(cs.strokeOpacity) > 0 && parseFloat(cs.strokeWidth) > 0 && !hidden;
    return fill || stroke;
  });
  const found = [];
  const walk = node => {
    for (const el of node.children) {
      if (found.length >= limit) return;
      if (el.classList.contains('bg-layer')) continue;
      const cs = getComputedStyle(el);
      if (cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity) === 0) continue;
      const tag = el.tagName.toLowerCase();
      const media = tag === 'svg' || tag === 'img' || tag === 'canvas' || tag === 'video';
      const text = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
      if (tag === 'svg' && !svgInk(el)) continue;          // SVG com traços ainda não desenhados (drawPath em 0)
      const painted = cs.backgroundColor !== 'rgba(0, 0, 0, 0)' || cs.backgroundImage !== 'none' ||
                      (parseFloat(cs.borderTopWidth) + parseFloat(cs.borderLeftWidth) > 0 && cs.borderTopColor !== 'rgba(0, 0, 0, 0)');
      if (text || media || painted) {
        const r = el.getBoundingClientRect();
        const ix = Math.min(r.right, W) - Math.max(r.left, 0), iy = Math.min(r.bottom, H) - Math.max(r.top, 0);
        const isBg = ix * iy >= W * H * 0.9;
        if (!isBg && ix > 0 && iy > 0 && r.width * r.height >= 6) {
          const [o, b] = eff(el);
          if (o >= minOpacity && b <= maxBlur) found.push(name(el));
        }
      }
      if (!media) walk(el);
    }
  };
  walk(base);
  return found;
}
"""

FONTS_JS = r"""
() => {
  const clean = s => s.replace(/["']/g, '').trim();
  const faces = document.fonts ? [...document.fonts] : [];
  const loaded = faces.filter(f => f.status === 'loaded');
  const byFam = {};
  for (const f of loaded) (byFam[clean(f.family)] = byFam[clean(f.family)] || []).push(f);
  const GENERIC = new Set(['serif', 'sans-serif', 'monospace', 'system-ui', 'ui-monospace', 'ui-sans-serif', 'ui-serif', 'ui-rounded', 'cursive', 'fantasy', '-apple-system']);
  const inRange = (w, spec) => { const [a, b] = String(spec).split(/\s+/).map(Number); return b ? w >= a && w <= b : w === a; };
  const issues = new Set();
  for (const el of document.querySelectorAll('#stage *')) {
    if (![...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) continue;
    const cs = getComputedStyle(el);
    let fam = null;
    for (const f of cs.fontFamily.split(',').map(clean)) {
      if (byFam[f]) { fam = f; break; }
      if (GENERIC.has(f)) break;
    }
    if (!fam) { issues.add(`texto em fonte de sistema (font-family: ${cs.fontFamily}) — embuta a fonte com fonts.py e ponha o nome dela PRIMEIRO na lista`); continue; }
    const italic = cs.fontStyle !== 'normal', w = parseInt(cs.fontWeight, 10);
    const ok = byFam[fam].some(f => (f.style !== 'normal') === italic && inRange(w, f.weight));
    if (!ok) {
      const have = [...new Set(byFam[fam].map(f => f.weight + (f.style !== 'normal' ? ' itálico' : '')))].join(', ');
      issues.add(`"${fam}" ${italic ? 'itálico ' : ''}peso ${w} não está embutido (embutido: ${have}) — sai ${italic ? 'sem itálico' : 'em outro peso'}, porque o motor não sintetiza (font-synthesis:none). Ajuste font-weight/font-style no CSS ou embuta essa face com fonts.py`);
    }
  }
  return {
    loaded: Object.keys(byFam),
    failed: [...new Set(faces.filter(f => f.status === 'error').map(f => clean(f.family)))],
    issues: [...issues],
  };
}
"""


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def serve(directory: Path):
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(QuietHandler, directory=str(directory)))
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def parse_frames(spec, fps, total):
    out = []
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        n = round(float(part[:-1]) * fps) if part.endswith("s") else int(part)   # "1.5s" → frame
        out.append(min(total - 1, max(0, n)))
    return out


FONT_CANDIDATES = ["DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "Arial.ttf",
                   "/System/Library/Fonts/Supplemental/Arial.ttf", "/Library/Fonts/Arial.ttf",
                   "C:/Windows/Fonts/arial.ttf", "LiberationSans-Regular.ttf"]


def _font(size):
    """(fonte, suporta_acentos). Tenta uma TTF do sistema; senão a fonte embutida do Pillow (só ASCII)."""
    from PIL import ImageFont
    for cand in FONT_CANDIDATES:
        try:
            return ImageFont.truetype(cand, size), True
        except OSError:
            continue
    try:
        return ImageFont.load_default(size=size), False
    except TypeError:
        return ImageFont.load_default(), False


def _ascii(text):
    import unicodedata
    text = text.replace("→", "->").replace("·", "|").replace("—", "-")
    return unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()


def _thumb(buf, w):
    from PIL import Image
    im = Image.open(io.BytesIO(buf)).convert("RGB")
    return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)


def grid(rows, fps, path, thumb_w, marks=frozenset()):
    """rows = [(título ou None, [(frame, png_bytes), …]), …] → uma imagem com legendas."""
    from PIL import Image, ImageDraw
    pad, label_h, title_h = 12, 26, 30
    cols = max(len(items) for _, items in rows)
    th = _thumb(rows[0][1][0][1], thumb_w).height
    height = pad + sum((title_h if t else 0) + th + label_h + pad for t, _ in rows)
    sheet = Image.new("RGB", (pad + cols * (thumb_w + pad), height), (18, 18, 20))
    draw, (small, uni), (big, _) = ImageDraw.Draw(sheet), _font(15), _font(18)
    txt = (lambda t: t) if uni else _ascii
    y = pad
    for title, items in rows:
        if title:
            draw.text((pad + 2, y + 4), txt(title), fill=(232, 232, 236), font=big)
            y += title_h
        for i, (n, buf) in enumerate(items):
            x = pad + i * (thumb_w + pad)
            sheet.paste(_thumb(buf, thumb_w), (x, y))
            color = (217, 255, 82) if n in marks else (170, 170, 176)
            draw.text((x + 2, y + th + 5), txt(f"f{n}  ·  {n / fps:.2f}s"), fill=color, font=small)
        y += th + label_h + pad
    sheet.save(path)


def runs(frames):
    """[3,4,5,9,10] → [(3,5),(9,10)]"""
    out = []
    for n in sorted(frames):
        if out and n == out[-1][1] + 1:
            out[-1][1] = n
        else:
            out.append([n, n])
    return [tuple(r) for r in out]


def main():
    ap = argparse.ArgumentParser(description="Renderiza uma peça BRABO Motion (HTML) em MP4/PNG.")
    ap.add_argument("html", help="arquivo .html da peça")
    ap.add_argument("-o", "--out", help="arquivo .mp4 de saída (omita para gerar só imagens de revisão)")
    ap.add_argument("--stills", help="frames para salvar: '0,45,90' ou '1.5s,3s'")
    ap.add_argument("--montage", action="store_true", help="junta os --stills numa imagem só (em vez de um PNG por frame)")
    ap.add_argument("--transitions", action="store_true", help="imagem com uma linha de frames por passagem entre cenas")
    ap.add_argument("--sheet", action="store_true", help="contact sheet: frames espaçados por igual pelo vídeo todo")
    ap.add_argument("--sheet-count", type=int, default=16, help="quantos frames no contact sheet (padrão 16)")
    ap.add_argument("--range", help="trecho a renderizar, em frames: '0:120'")
    ap.add_argument("--scale", type=int, default=1, choices=[1, 2], help="2 = renderiza em dobro (ex.: 4K a partir de 1080p)")
    ap.add_argument("--crf", type=int, default=18)
    ap.add_argument("--preset", default="veryfast", help="preset do x264 (padrão veryfast)")
    ap.add_argument("--best", action="store_true", help="qualidade máxima: preset slow, crf 15")
    ap.add_argument("--audio", help="trilha para mixar (o vídeo manda na duração)")
    ap.add_argument("--png", action="store_true", help="captura em PNG sem perda (2x mais lento)")
    ap.add_argument("--no-check", action="store_true", help="desliga o QA")
    args = ap.parse_args()

    html = Path(args.html).resolve()
    if not html.exists():
        sys.exit(f"Arquivo não encontrado: {html}")
    if args.out and not shutil.which("ffmpeg"):
        sys.exit("ffmpeg não encontrado no PATH.")
    if args.best:
        args.preset, args.crf = "slow", 15
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit("Playwright não instalado: pip install playwright && playwright install chromium")

    out_dir = Path(args.out).resolve().parent if args.out else html.parent
    stem = Path(args.out).stem if args.out else html.stem
    httpd = serve(html.parent)
    url = f"http://127.0.0.1:{httpd.server_address[1]}/{html.name}?render=1"
    errors, warnings = [], []
    qa = {}           # (tipo, quem) → [primeiro, último, vezes, detalhe]
    notes = []        # avisos de linha do tempo e de cortes

    def flag(kind, who, n, detail=""):
        k = (kind, who)
        if k not in qa:
            qa[k] = [n, n, 0, detail]
        qa[k][1] = n
        qa[k][2] += 1

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=args.scale)
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda m: warnings.append(m.text) if m.type == "error" and "favicon" not in m.text else None)
        page.on("requestfailed", lambda r: warnings.append(f"falhou ao carregar: {r.url}") if "favicon" not in r.url else None)
        page.goto(url)
        try:
            page.wait_for_function("window.__ready === true", timeout=60000)
        except Exception:
            print("A peça não ficou pronta (window.__ready). Erros do navegador:", *(errors + warnings)[:10], sep="\n  ")
            sys.exit(1)
        if errors:
            print("Erros de JavaScript na peça:", *errors[:10], sep="\n  ")
            sys.exit(1)

        cfg = page.evaluate("window.__MOTION")
        W, H, fps, total = cfg["width"], cfg["height"], cfg["fps"], cfg["frames"]
        vertical = H > W
        page.set_viewport_size({"width": W, "height": H})
        fonts = page.evaluate(FONTS_JS)
        print(f"Peça: {W}×{H} · {fps} fps · {total} frames ({total / fps:.2f}s)")
        print(f"Fontes carregadas: {', '.join(fonts['loaded']) or 'nenhuma (usando fonte de sistema!)'}")
        if fonts["failed"]:
            print(f"ATENÇÃO — fontes que falharam: {', '.join(fonts['failed'])}")

        # Cenas registradas por scene() — ignora camadas que cobrem o vídeo inteiro
        scenes = sorted(((sid, a, d) for sid, (a, d) in page.evaluate("window.__cenas || {}").items()
                         if not (a <= 0 and a + d >= total)), key=lambda s: (s[1], s[0]))
        for (ia, fa, da), (ib, fb, _) in zip(scenes, scenes[1:]):
            if fb > fa + da:
                notes.append(f"buraco na linha do tempo: nenhuma cena entre f{fa + da} e f{fb - 1} ({ia} → {ib}) — frames vazios garantidos")
        for sid, a, d in scenes:
            if a + d > total:
                notes.append(f"{sid} termina em f{a + d}, depois do fim do vídeo (f{total}) — o final dela é cortado")
        if scenes and max(a + d for _, a, d in scenes) < total:
            notes.append(f"de f{max(a + d for _, a, d in scenes)} até o fim não há cena ativa — confira se é intencional")

        cdp = page.context.new_cdp_session(page)
        shot = {"format": "png" if args.png else "jpeg", "optimizeForSpeed": True,
                "clip": {"x": 0, "y": 0, "width": W, "height": H, "scale": 1}}
        if not args.png:
            shot["quality"] = 95

        def seek(n):
            page.evaluate("n => window.__seek(n)", n)

        def snap(n):
            seek(n)
            return base64.b64decode(cdp.send("Page.captureScreenshot", shot)["data"])

        def content(root=None, min_opacity=0.12, max_blur=40, limit=1):   # vazio = nada perceptível
            return page.evaluate(CONTENT_JS, {"root": root, "minOpacity": min_opacity, "maxBlur": max_blur, "limit": limit})

        empty = set()

        def check(n):
            if args.no_check:
                return
            for kind, who, detail in page.evaluate(CHECK_JS) + page.evaluate(EDGE_JS):
                flag(kind, who, n, detail)
            if not content():
                empty.add(n)

        # Quais frames cada saída de revisão precisa
        still_frames = set(parse_frames(args.stills, fps, total)) if args.stills else set()
        a, b = 0, total
        if args.range:
            ra, rb = args.range.split(":")
            a, b = max(0, int(ra or 0)), min(total, int(rb or total))
        frames = list(range(a, b))
        sheet_frames = set()
        if args.sheet:
            k = max(2, min(args.sheet_count, len(frames)))
            sheet_frames = {frames[round(i * (len(frames) - 1) / (k - 1))] for i in range(k)}
        trans_rows = []
        if args.transitions:
            if len(scenes) < 2:
                print("Aviso: --transitions precisa de 2+ cenas registradas com scene().")
            for (ia, fa, da), (ib, fb, _) in zip(scenes, scenes[1:]):
                lo, hi = max(0, min(fb, fa + da) - 6), min(total - 1, max(fb, fa + da) + 10)
                picks = sorted({round(lo + i * (hi - lo) / 5) for i in range(6)})
                trans_rows.append((f"{ia} → {ib}   ({ia} acaba em f{fa + da - 1} · {ib} começa em f{fb})", picks))
        trans_frames = {n for _, ps in trans_rows for n in ps}
        wanted = still_frames | sheet_frames | trans_frames
        bufs = {}

        t0 = time.time()
        if args.out:
            codec_in = "png" if args.png else "mjpeg"
            cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(fps), "-c:v", codec_in, "-i", "-"]
            if args.audio:
                cmd += ["-i", args.audio]
            cmd += ["-c:v", "libx264", "-preset", args.preset, "-crf", str(args.crf), "-pix_fmt", "yuv420p", "-movflags", "+faststart"]
            if args.audio:
                cmd += ["-c:a", "aac", "-b:a", "192k", "-shortest"]
            cmd += [str(Path(args.out).resolve())]
            ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
            step = max(1, len(frames) // 5)
            for i, n in enumerate(frames):
                buf = snap(n)
                check(n)
                ff.stdin.write(buf)
                if n in wanted:
                    bufs[n] = buf
                if errors:
                    ff.stdin.close(); ff.wait()
                    print(f"Erro de JavaScript no frame {n}:", *errors[:10], sep="\n  ")
                    sys.exit(1)
                if (i + 1) % step == 0 or i == len(frames) - 1:
                    print(f"  {i + 1}/{len(frames)} frames · {(i + 1) / (time.time() - t0):.1f} fps de render", flush=True)
            ff.stdin.close()
            if ff.wait() != 0:
                sys.exit("ffmpeg falhou.")
            for n in sorted(wanted - set(bufs)):        # frames de revisão fora do --range
                bufs[n] = snap(n)
        else:
            if not wanted:
                sys.exit("Nada a fazer: passe -o para vídeo, ou --stills / --sheet / --transitions.")
            for n in sorted(wanted):
                bufs[n] = snap(n)
                check(n)
            if errors:
                print("Erros de JavaScript:", *errors[:10], sep="\n  ")
                sys.exit(1)

        # Cortes: conteúdo ainda visível no último frame da cena some de uma vez no corte;
        # conteúdo já pronto no primeiro frame aparece de uma vez (sem entrada).
        if not args.no_check:
            for sid, fa, da in scenes:
                if sid.startswith("cena@"):
                    continue
                last = fa + da - 1
                if last < total - 1:
                    seek(last)
                    left = content(sid, 0.12, 999, 4)
                    if left:
                        notes.append(f"corte seco no fim de #{sid} (f{last}): {', '.join(left)} ainda visível — a saída não terminou dentro da janela da cena")
                if fa > 0:
                    seek(fa)
                    ready = content(sid, 0.9, 1, 4)
                    if ready:
                        notes.append(f"#{sid} começa (f{fa}) com {', '.join(ready)} já pronto na tela — sem entrada (confira se é intencional)")
        browser.close()
    httpd.shutdown()

    # ── Imagens de revisão
    tw = 300 if vertical else 480
    if still_frames:
        if args.montage:
            items = [(n, bufs[n]) for n in sorted(still_frames)]
            cols = 6 if vertical else 4
            path = out_dir / f"{stem}_montage.png"
            grid([(None, items[i:i + cols]) for i in range(0, len(items), cols)], fps, path, tw)
            print(f"Montagem ({len(items)} frames): {path}")
        else:
            from PIL import Image
            names = []
            for n in sorted(still_frames):
                path = out_dir / f"{stem}_f{n:04d}.png"
                if args.png:
                    path.write_bytes(bufs[n])
                else:
                    Image.open(io.BytesIO(bufs[n])).save(path)
                names.append(path.name)
            print(f"Stills ({len(names)}) em {out_dir}: {', '.join(names)}")
    if trans_rows:
        path = out_dir / f"{stem}_transicoes.png"
        grid([(t, [(n, bufs[n]) for n in ps]) for t, ps in trans_rows], fps, path, 260 if vertical else 400)
        print(f"Transições ({len(trans_rows)}): {path}")
    if sheet_frames:
        items = [(n, bufs[n]) for n in sorted(sheet_frames)]
        cols = 6 if vertical else 4
        bounds = {fb for _, fb, _ in scenes if fb > 0}
        path = out_dir / f"{stem}_sheet.png"
        grid([(None, items[i:i + cols]) for i in range(0, len(items), cols)], fps, path, tw, marks=bounds)
        print(f"Contact sheet: {path}")
    if args.out:
        print(f"Vídeo: {Path(args.out).resolve()}  ({time.time() - t0:.0f}s)")

    # ── Avisos e QA
    for w in list(dict.fromkeys(warnings))[:15]:
        print(f"Aviso do navegador: {w}")
    if args.no_check:
        return
    for msg in fonts["issues"]:
        notes.insert(0, f"fonte: {msg}")
    if empty:
        scanned = "todos os frames do trecho" if args.out else "só os frames capturados"
        for lo, hi in runs(empty):
            if lo == 0 and hi - lo < 6:
                continue                                       # abertura curta a partir do fundo é normal
            where = "abertura" if lo == 0 else "fim" if hi == total - 1 else "entre cenas"
            notes.append(f"frame vazio ({where}): f{lo}" + (f"–f{hi} ({hi - lo + 1} frames)" if hi > lo else "") + f" — só fundo na tela [{scanned}]")
    issues = len(qa) + len(notes)
    if issues:
        print(f"\nQA — {issues} ponto(s) para revisar:")
        for msg in notes:
            print(f"  • {msg}")
        for (kind, who), (first, last, count, detail) in sorted(qa.items(), key=lambda kv: kv[1][0]):
            print(f"  • {kind}: {who}  — frames {first}→{last} ({count}x) · {detail}")
    else:
        print("\nQA — nada a apontar (margem, sobreposição, eyebrow/rodapé, frames vazios, cortes, fontes, linha do tempo).")
    print("O QA mede; não julga estética. Olhe as imagens de revisão como diretor de arte.")


if __name__ == "__main__":
    main()
