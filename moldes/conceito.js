const D = __DADOS__; const MARCA = __MARCA__; const TOTAL = Math.round(D.TOTAL * 30), CAPS = D.CAPS, BL = D.BL; const fr = t => Math.round(t * 30);
let capCur = -1, capW = []; const LEN = new Map();

const INK = '#FCFCF1', GOLD = '#C2AF7A', MUT = '#ABB2AB', LIN = '#303632';
function rng32(a) { return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const SIMS = new Map();
function sim(p) { const key = [p.n, p.passos, p.vol, p.semente, p.passo, p.acerto, p.ganho, p.perda, (p.primeiro || []).join('')].join(); if (SIMS.has(key)) return SIMS.get(key); const r = rng32(p.semente || 7), P = [];
  const g = () => Math.sqrt(-2 * Math.log(1 - r())) * Math.cos(6.283185307 * r());
  for (let i = 0; i < p.n; i++) { const a = new Float32Array(p.passos + 1); let v = 0; for (let k = 1; k <= p.passos; k++) { v += p.passo === 'aposta' ? (i === 0 && p.primeiro ? p.primeiro[k - 1] : (r() < p.acerto ? p.ganho : -p.perda)) : (i === 0 && p.primeiro ? p.primeiro[k - 1] : p.passo === 'moeda' ? (r() < .5 ? -1 : 1) : g()) * p.vol; a[k] = v; } P.push(a); } SIMS.set(key, P); return P; }
function drawCv(o, b, lf, f) { const p = o.p, c = o.cv, x = c.getContext('2d'), W = 960, H = 760, L = 112, R = 170, T = 110, B = 92; const P = sim(p), sd = p.sd || p.vol * Math.sqrt(p.passos), ym = p.ymax || sd * 2.7, yc = p.ycentro || 0, un = p.un == null ? '%' : p.un;
  const pc = v => (v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v).toFixed(0) + un; const mono = (s, w) => `${w || 500} ${s}px ${getComputedStyle(c).getPropertyValue('--mono') || 'monospace'}`;
  x.clearRect(0, 0, W, H); x.direction = 'ltr'; x.textBaseline = 'middle';
  if (b.tipo === 'caminhos') { const X = k => L + (W - L - R) * k / p.passos, Y = v => T + (H - T - B) * (1 - (v - yc + ym) / (2 * ym));
    if (p.n <= 80) { const u = ci(lf, [8, 8 + fr(p.dur || 5)], [0, 1]), kd = u * p.passos, tm = b.S.mais, um = tm != null ? ci(f, [fr(tm), fr(tm) + fr(p.dur_mais || 1.8)], [0, 1], E.outCubic) : 0;
      x.strokeStyle = LIN; x.lineWidth = 2; x.beginPath(); x.moveTo(L, Y(0)); x.lineTo(W - R, Y(0)); x.stroke(); x.font = mono(25); x.fillStyle = MUT; x.textAlign = 'right'; x.fillText('0' + un, L - 14, Y(0));
      x.textAlign = 'center'; (p.eixo || []).forEach(d => { x.fillText((p.rotulo_dia || '') + ' ' + d, X(d), H - B + 40); x.strokeStyle = LIN; x.lineWidth = 1; x.beginPath(); x.moveTo(X(d), T + 60); x.lineTo(X(d), H - B); x.stroke(); });
      if (um > 0) { x.strokeStyle = 'rgba(252,252,241,.34)'; x.lineWidth = 2.5; x.lineJoin = 'round'; for (let i = 1; i < p.n; i++) { const ke = um * p.passos; x.beginPath(); for (let k = 0; k <= Math.floor(ke); k++) x.lineTo(X(k), Y(P[i][k])); x.stroke(); if (um >= 1) { x.fillStyle = 'rgba(252,252,241,.7)'; x.beginPath(); x.arc(X(p.passos), Y(P[i][p.passos]), 6, 0, 7); x.fill(); } } }
      const kf = Math.floor(kd), fr2 = kd - kf, a0 = P[0]; x.strokeStyle = GOLD; x.lineWidth = 6; x.lineJoin = 'round'; x.lineCap = 'round'; x.beginPath(); for (let k = 0; k <= kf; k++) x.lineTo(X(k), Y(a0[k])); if (kf < p.passos) x.lineTo(X(kd), Y(a0[kf] + (a0[kf + 1] - a0[kf]) * fr2)); x.stroke();
      if (p.pontos !== false) { x.fillStyle = GOLD; for (let k = 0; k <= kf; k++) { x.beginPath(); x.arc(X(k), Y(a0[k]), 8, 0, 7); x.fill(); } }
      if (kf >= 1 && u < 1 && p.pontos !== false) { const up = a0[kf] > a0[kf - 1]; x.font = mono(40, 700); x.textAlign = 'center'; x.fillStyle = INK; x.fillText(pc(a0[kf] - a0[kf - 1]), X(kf), Y(a0[kf]) + (up ? -44 : 44)); }
      if (u >= 1) { const al = um > 0 ? 1 - .0 : 1; x.globalAlpha = al; x.font = mono(46, 800); x.textAlign = 'left'; x.fillStyle = GOLD; x.fillText(pc(a0[p.passos]), X(p.passos) + 22, Y(a0[p.passos])); x.globalAlpha = 1; }
      (p.marcas || []).forEach(m => { const ts = b.S[m.quando]; const al = ts != null ? ci(f, [fr(ts), fr(ts) + 8], [0, 1]) : 0; if (al <= 0) return; const s = p.vol * Math.sqrt(m.dia); x.globalAlpha = al; x.fillStyle = 'rgba(194,175,122,.14)'; x.fillRect(L, Y(s), W - R - L, Y(-s) - Y(s));
        x.strokeStyle = GOLD; x.lineWidth = 3; x.setLineDash([4, 9]); [s, -s].forEach(v => { x.beginPath(); x.moveTo(L, Y(v)); x.lineTo(W - R, Y(v)); x.stroke(); }); x.setLineDash([]); x.font = mono(34, 700); x.fillStyle = GOLD; x.textAlign = 'right'; x.fillText(pc(s), L - 12, Y(s)); x.fillText(pc(-s), L - 12, Y(-s)); x.globalAlpha = 1; });
      return; }
    if (!o.off) { const q = document.createElement('canvas'); q.width = W; q.height = H; const y = q.getContext('2d'); y.lineJoin = 'round'; y.lineWidth = 1; const nd = Math.min(p.n, p.desenhar || 1400); y.strokeStyle = `rgba(252,252,241,${Math.max(.035, Math.min(.1, 70 / nd))})`;
      P.slice(0, nd).forEach((a, i) => { if (i < (p.destaques || 3)) return; y.beginPath(); for (let k = 0; k <= p.passos; k++) y.lineTo(X(k), Y(a[k])); y.stroke(); });
      if (p.faixa !== false) { y.strokeStyle = GOLD; y.lineWidth = 4; y.setLineDash([2, 9]); y.lineCap = 'round'; [1, -1].forEach(sg => { y.beginPath(); for (let k = 0; k <= p.passos; k++) y.lineTo(X(k), Y(sg * p.vol * Math.sqrt(k))); y.stroke(); }); y.setLineDash([]); }
      if (p.linha) { y.strokeStyle = GOLD; y.lineWidth = 5; y.setLineDash([14, 10]); y.beginPath(); y.moveTo(X(0), Y(0)); y.lineTo(X(p.passos), Y(p.linha * p.passos)); y.stroke(); y.setLineDash([]); }
      y.lineWidth = 3; y.strokeStyle = INK; for (let i = 0; i < (p.destaques || 3); i++) { y.globalAlpha = i ? .55 : 1; y.beginPath(); for (let k = 0; k <= p.passos; k++) y.lineTo(X(k), Y(P[i][k])); y.stroke(); } o.off = q; }
    const u = ci(lf, [8, 8 + fr(p.dur || 5)], [0, 1], E.inOutSine), kd = u * p.passos;
    x.strokeStyle = LIN; x.lineWidth = 1.5; x.font = mono(24); x.fillStyle = MUT; x.textAlign = 'right';
    (p.grade || [-sd, 0, sd]).forEach(v => { x.beginPath(); x.moveTo(L, Y(v)); x.lineTo(W - R, Y(v)); x.stroke(); x.fillText(pc(v), L - 14, Y(v)); });
    x.save(); x.beginPath(); x.rect(0, 0, X(kd) + 1, H); x.clip(); x.drawImage(o.off, 0, 0); x.restore();
    if (u > 0 && u < 1) { x.fillStyle = INK; x.beginPath(); x.arc(X(kd), Y(P[0][Math.round(kd)]), 7, 0, 7); x.fill(); }
    (p.marcas || []).forEach(m => { const ts = b.S[m.quando]; const al = ts != null ? ci(f, [fr(ts), fr(ts) + 8], [0, 1]) : (kd >= m.dia ? 1 : 0); if (al <= 0) return; const s = p.vol * Math.sqrt(m.dia), xx = X(m.dia); x.globalAlpha = al;
      x.strokeStyle = GOLD; x.lineWidth = 5; x.lineCap = 'butt'; x.beginPath(); x.moveTo(xx, Y(s)); x.lineTo(xx, Y(-s)); x.moveTo(xx - 14, Y(s)); x.lineTo(xx + 14, Y(s)); x.moveTo(xx - 14, Y(-s)); x.lineTo(xx + 14, Y(-s)); x.stroke();
      x.lineWidth = 2; x.setLineDash([3, 7]); x.beginPath(); x.moveTo(xx, Y(s) - 8); x.lineTo(xx, T + 34); x.stroke(); x.setLineDash([]); x.fillStyle = GOLD; x.font = mono(44, 700); x.textAlign = 'center'; x.fillText(m.texto, Math.max(L + 30, xx), T + 4); x.fillStyle = MUT; x.font = mono(25); x.textAlign = 'center'; x.fillText(m.rotulo || m.dia, xx, H - B + 40); x.globalAlpha = 1; });
    x.fillStyle = MUT; x.font = mono(25, 600); x.textAlign = 'right'; x.fillText((p.rotulo_dia || '') + ' ' + Math.round(kd), W - 30, 34);
  } else { const nb = p.barras || 35, cnt = new Array(nb).fill(0); let dentro = 0; P.forEach(a => { const v = a[p.passos]; if (Math.abs(v) <= sd) dentro++; const k = Math.floor((v + ym) / (2 * ym) * nb); if (k >= 0 && k < nb) cnt[k]++; }); const mx = Math.max(...cnt);
    const L2 = 50, R2 = 50, T2 = 170, B2 = 96, bw = (W - L2 - R2) / nb, X = v => L2 + (W - L2 - R2) * (v + ym) / (2 * ym); const ts = b.S.faixa, fx = ts != null ? ci(f, [fr(ts), fr(ts) + 10], [0, 1]) : ci(lf, [70, 82], [0, 1]);
    cnt.forEach((n, k) => { const cen = -ym + (k + .5) * 2 * ym / nb, d = Math.abs(k - nb / 2), g = Math.max(0, spring(lf - 8 - d * 1.6, SPRING.snappy)), h = (H - T2 - B2) * n / mx * g, ins = Math.abs(cen) <= sd;
      x.fillStyle = ins ? `rgba(${Math.round(252 - 58 * fx)},${Math.round(252 - 77 * fx)},${Math.round(241 - 119 * fx)},1)` : `rgba(252,252,241,${.9 - .5 * fx})`; x.fillRect(L2 + k * bw + 2, H - B2 - h, bw - 4, h); });
    x.strokeStyle = MUT; x.lineWidth = 2; x.beginPath(); x.moveTo(L2, H - B2); x.lineTo(W - R2, H - B2); x.stroke(); x.font = mono(25); x.fillStyle = MUT; x.textAlign = 'center'; [-2 * sd, -sd, 0, sd, 2 * sd].forEach(v => x.fillText(pc(v), X(v), H - B2 + 40));
    if (fx > 0) { x.globalAlpha = fx; x.strokeStyle = GOLD; x.lineWidth = 3; x.setLineDash([3, 9]); [-sd, sd].forEach(v => { x.beginPath(); x.moveTo(X(v), T2 - 20); x.lineTo(X(v), H - B2); x.stroke(); }); x.setLineDash([]);
      x.fillStyle = GOLD; x.font = mono(84, 800); x.fillText(Math.round(100 * dentro / p.n) + '%', W / 2, 64); x.fillStyle = INK; x.font = mono(25, 500); x.fillText(p.texto || '', W / 2, 128); x.globalAlpha = 1; } }
}
const EL = BL.map((b, i) => { const e = $('#b' + i); const o = { e, dr: [...e.querySelectorAll('.dr')], gw: [...e.querySelectorAll('.gw')], ap: [...e.querySelectorAll('.ap')], w: [], cv: e.querySelector('.cv'), ln: [...e.querySelectorAll('.ln')], ol: [...e.querySelectorAll('.ol')], tr: [...e.querySelectorAll('.tr')], out: e.querySelector('.out') }; if (o.cv) o.p = JSON.parse(o.cv.dataset.p);
  if (b.tipo === 'tela') { const h = e.querySelector('h1'); const toks = []; h.childNodes.forEach(n => { if (n.nodeName === 'BR') toks.push(null); else if (n.nodeType === 3) n.textContent.split(/\s+/).filter(Boolean).forEach(w => toks.push(w)); else toks.push(n.outerHTML); });
    for (let j = toks.length - 1; j > 0; j--) { const t = toks[j], p = toks[j - 1]; if (t && p && !t.startsWith('<') && p.startsWith('<') && /^[.,!?:;؟،؛…"'»«)\]]+$/.test(t)) { toks[j - 1] = '<span class="w">' + p + t + '</span>'; toks.splice(j, 1); } }
    h.innerHTML = toks.map(t => t === null ? '<br>' : (t.startsWith('<span class="w">') ? t : t.startsWith('<') ? t.replace('class="hl"', 'class="hl w"') : `<span class="w">${t}</span>`)).join(' '); o.w = [...h.querySelectorAll('.w')]; }
  return o; });
function render(f) {
  const t = f / 30; const fA = fr(D.CTA);
  apply($('#bg-glow'), { opacity: osc(f, .03, .7, 1) }); grain($('#bg-noise'), f);
  let cheia = false;
  BL.forEach((b, i) => { const o = EL[i]; const on = t >= b.t0 - .05 && t < b.t1 + .12; o.e.style.visibility = on ? 'visible' : 'hidden'; if (!on) return; const lf = f - fr(b.t0), d = fr(b.t1 - b.t0);
    if (b.tipo === 'tela') { cheia = cheia || (t >= b.t0 - .05 && t < b.t1); o.e.style.opacity = t < b.t1 ? ci(lf, [-2, 0], [0, 1]) : 0;
      { const zs = 1 + .010 * Math.max(0, (i % 2 ? (d - lf) : lf) / 30); o.e.style.transformOrigin = '50% 44%'; o.e.style.transform = `scale(${zs.toFixed(4)})`; }
      o.w.forEach((w, k) => apply(w, combine(entryUp(lf, k * 2.5, 9, 46, 14), exitTo(lf, d - 8 + k * .4, 'up', 70, 7, 14)))); return; }
    apply(o.e, combine(entryUp(lf, 0, 9, 46, 12), exitTo(lf, d - 5, 'up', 70, 7, 12)));
    { // câmera contínua e linear (padrão CHAMANOEDIT): nunca pára no meio do plano; alterna in/out por bloco, origem variada
      const RATE = .013, CAP = .12, zin = i % 2 === 0;
      const zs = zin ? 1 + Math.min(CAP, RATE * lf / 30) : 1 + Math.min(CAP, Math.max(0, RATE * (d - lf) / 30));
      const ORG = ['50% 42%', '58% 52%', '44% 55%', '52% 46%']; o.e.style.transformOrigin = ORG[i % 4];
      o.e.style.transform = (o.e.style.transform || '') + ` scale(${zs.toFixed(4)})`; }
    o.dr.forEach(p => { if (!LEN.has(p)) LEN.set(p, p.getTotalLength()); const L = LEN.get(p), k = +p.dataset.k; const u = ci(lf, [10 + k * 15, 44 + k * 15], [0, 1], E.inOutSine); p.style.strokeDasharray = L; p.style.strokeDashoffset = L * (1 - u); p.style.opacity = u > .005 ? 1 : 0; });
    o.gw.forEach(g => { const k = +g.dataset.k; g.style.transform = `scaleY(${Math.max(.001, spring(lf - 8 - k * 4, SPRING.snappy))})`; });
    if (o.cv) drawCv(o, b, lf, f);
    if (o.tr.length) o.tr.forEach((r, k) => { const ts = b.S[r.dataset.q]; apply(r, entryUp(lf, ts != null ? fr(ts) - fr(b.t0) : 8 + k * 14, 10, 34, 8)); });
    if (o.ln.length) { const st = Math.min(9, Math.max(3, (d * .45) / o.ln.length)); o.ln.forEach((l, k) => { const a = lf - 8 - k * st; l.style.clipPath = `inset(0 ${100 - 100 * ci(a, [0, 9], [0, 1])}% 0 0)`; l.classList.toggle('on', a > 12); });
      const fo = b.S.saida != null ? fr(b.S.saida) - fr(b.t0) : 8 + o.ln.length * st + 16; if (o.out) o.out.style.opacity = ci(lf, [fo - 2, fo + 4], [0, 1]); o.ol.forEach((l, k) => apply(l, entryUp(lf, fo + 2 + k * 6, 8, 18, 6))); }
    o.ap.forEach(a => { const k = +a.dataset.k; if (a instanceof SVGElement) a.style.opacity = ci(lf, [10 + k * 7, 18 + k * 7], [0, 1]); else apply(a, entryUp(lf, 4 + k * 5, 10, 30, 8)); }); });
  const intro = BL[0].tipo === 'titulo' && t < BL[0].t1; const cab = !cheia && t < D.CTA;
  const sl = $('#selo'); if (!sl._ok) { sl._ok = 1; sl.src = MARCA[MARCA.length - 1]; } sl.style.opacity = cab && t > .2 ? .9 : 0;
  $('#serie').style.opacity = cab && !intro ? 1 : 0; $('#tema').style.opacity = cab && !intro ? ci(f, [fr(BL[0].t1), fr(BL[0].t1) + 8], [0, 1]) : 0; $('#aviso').style.opacity = cab && !intro ? 1 : 0;
  $('#caps').style.opacity = cab ? 1 : 0; let ci_ = -1; for (let i = CAPS.length - 1; i >= 0; i--) if (t >= CAPS[i].t) { ci_ = i; break; }
  const cp = $('#caps p'); if (ci_ >= 0 && CAPS[ci_].h) { if (capCur !== ci_) { capCur = ci_; cp.innerHTML = CAPS[ci_].h; capW = [...cp.querySelectorAll('.w')]; } const lf = f - fr(CAPS[ci_].t); cp.style.visibility = 'visible'; capW.forEach((w, k) => apply(w, entryUp(lf, k * 1.5 + (w.classList.contains('au') ? 1 : 0), 7, 22, 8))); } else cp.style.visibility = 'hidden';
  apply($('#black'), { opacity: ci(f, [fA - 6, fA], [0, 1]) }); const m = $('#marca'); const mi = f - fA;
  if (mi >= 0) { m.style.display = 'block'; const k = Math.min(MARCA.length, 1 + Math.floor(mi * 25 / 30)); const im = m.firstElementChild; if (im._cur !== k) { im._cur = k; im.src = MARCA[k - 1]; (window.__pend = window.__pend || []).push(im.decode().catch(() => null)); } } else m.style.display = 'none';
  apply($('#tag'), entryUp(f, fA + fr(1.2), 14, 30, 10)); apply($('#cta'), entryUp(f, fA + fr(2.0), 14, 30, 10));
}
window.__capa = titulo => { ['#caps', '#aviso', '#selo', '#tema'].forEach(s => $(s).style.display = 'none'); const st = $('#stage'); $('#serie').style.display = 'none';
  const b = $('#blocos'); b.style.transformOrigin = '540px 360px'; b.style.transform = 'translateY(470px) scale(.86)';
  const h = document.createElement('div'); h.style.cssText = 'position:absolute;left:92px;top:420px;width:900px;font-weight:800;font-size:120px;letter-spacing:-.05em;line-height:.98;color:' + (D.LIGHT ? '#0A0B0C' : '#FCFCF1'); if (getComputedStyle($('#caps')).direction === 'rtl') { h.style.direction = 'rtl'; h.style.textAlign = 'right'; } h.innerHTML = titulo; st.appendChild(h);
  const lg = document.createElement('img'); lg.src = MARCA[MARCA.length - 1]; lg.style.cssText = 'position:absolute;left:84px;top:280px;width:332px;height:70px;' + (D.LIGHT ? 'mix-blend-mode:multiply;filter:invert(1) grayscale(1);opacity:.85' : 'mix-blend-mode:lighten'); st.appendChild(lg); return lg.decode(); };
Motion.mount({ width: 1080, height: 1920, fps: 30, frames: TOTAL, render });
const __seek0 = window.__seek; if (__seek0) window.__seek = n => { window.__pend = []; const r = __seek0(n); return Promise.all(window.__pend).then(() => r); };
