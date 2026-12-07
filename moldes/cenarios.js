const D = __DADOS__; const MARCA = __MARCA__; const T = D.T, TOTAL = Math.round(D.TOTAL * 30), CAPS = D.CAPS, KEYS = D.KEYS, F = D.F, SOCOS = D.SOCOS, ATOS = D.ATOS, NPRE = D.NPRE, NPOS = D.NPOS;
const fr = t => Math.round(t * 30); const setOp = (sel, v) => { const e = $(sel); if (e) e.style.opacity = v; };
const drawLen = {}; function draw(sel, u) { const p = $(sel); if (!drawLen[sel]) drawLen[sel] = p.getTotalLength(); const L = drawLen[sel]; p.style.strokeDasharray = L; p.style.strokeDashoffset = L * (1 - Math.max(0, Math.min(1, u))); p.style.opacity = u > 0 ? 1 : 0; }
const pct = v => (v >= 0 ? '+' : '−') + Math.abs(v).toFixed(2).replace('.', D.DEC) + '%';
const CAM = $('#cam'); const PCX = F.all[0], PCY = F.all[1];
function camAt(t) { let i = 0; while (i < KEYS.length - 1 && t >= KEYS[i + 1][0]) i++; const a = KEYS[i], b = KEYS[Math.min(i + 1, KEYS.length - 1)];
  const dur = Math.min(1.1, b[0] - a[0]); const uu = a === b ? 1 : E.inOutCubic(Math.max(0, Math.min(1, (t - a[0]) / dur))); const fa = F[a[2]], fb = F[b[2]];
  return { z: lerp(a[1], b[1], uu), fx: lerp(fa[0], fb[0], uu), fy: lerp(fa[1], fb[1], uu) }; }
let capCur = -1, capW = [];
const HW = ATOS.map((a, i) => { const h = $('#ato' + i + ' h1'); const toks = []; h.childNodes.forEach(n => { if (n.nodeName === 'BR') toks.push(null); else if (n.nodeType === 3) n.textContent.split(/\s+/).filter(Boolean).forEach(w => toks.push(w)); else toks.push(n.outerHTML); });
  for (let j = toks.length - 1; j > 0; j--) { const t = toks[j], p = toks[j - 1]; if (t && p && !t.startsWith('<') && p.startsWith('<') && /^[.,!?:;؟،؛…"'»«)\]]+$/.test(t)) { toks[j - 1] = '<span class="w">' + p + t + '</span>'; toks.splice(j, 1); } }
  h.innerHTML = toks.map(t => t === null ? '<br>' : (t.startsWith('<span class="w">') ? t : t.startsWith('<') ? t.replace('class="hl"', 'class="hl w"') : `<span class="w">${t}</span>`)).join(' '); return [...h.querySelectorAll('.w')]; });
function vela(c, f, a0, d0, mola) { const u = mola ? spring(f - a0, SPRING.snappy) : ci(f, [a0, a0 + d0], [0, 1], E.outCubic);
  c.style.transformBox = 'view-box'; c.style.transformOrigin = `${c.dataset.x}px ${c.dataset.yo}px`; c.style.transform = `scaleY(${Math.max(0.001, u)})`; c.style.opacity = ci(f, [a0, a0 + 2], [0, 1]); }
function valor(id, html, cls) { const e = $(id); if (e._h !== html + cls) { e._h = html + cls; e.innerHTML = html; e.className = cls; } return e; }
const pulso = (f, t0, amp = .12) => 1 + amp * ci(f, [fr(t0), fr(t0) + 3, fr(t0) + 14], [0, 1, 0]);
function render(f) {
  const t = f / 30; const fA = fr(T.cta);
  apply($('#bg-glow'), { opacity: osc(f, .03, .7, 1) }); grain($('#bg-noise'), f);
  // frases em tela cheia: entram com a fala e ficam enquanto ela dura
  let emAto = false, chBlur = 0, chScale = 1;
  ATOS.forEach((a, i) => { const on = t >= a.t0 - .07 && t < a.t1; const el = $('#ato' + i); el.style.display = 'flex'; el.style.pointerEvents = 'none'; emAto = emAto || on; const lf = f - fr(a.t0), d = fr(a.t1 - a.t0);
    el.style.opacity = on ? ci(lf, [-2, 0], [0, 1]) : 0; if (on) HW[i].forEach((w, k) => apply(w, combine(entryUp(lf, k * 2.5, 9, 46, 14), exitTo(lf, d - 8 + k * .5, 'up', 70, 7, 14))));
    if (lf >= -5 && lf < 0) { chBlur = ci(lf, [-5, 0], [0, 10]); chScale = ci(lf, [-5, 0], [1, .96]); } const lo = f - fr(a.t1); if (lo >= 0 && lo < 6) { chBlur = ci(lo, [0, 6], [8, 0]); chScale = ci(lo, [0, 6], [1.04, 1]); } });
  const chOn = !emAto && t < T.cta; const cenB = t >= T.cen2, lado = t >= T.lado;
  // candles
  for (let k = 0; k < NPRE; k++) { const c = $('#c' + k); vela(c, f, k * 1.3, 10); c.classList.toggle('hot', D.ANTES && k < 12 && t >= T.antes + .5 && t < T.cen2); }
  for (let k = 0; k < NPOS; k++) { vela($('#va' + k), f, fr(T.parado) + k * 4, 8); vela($('#vb' + k), f, k < 3 ? fr(T.dispara + k * .28) : fr(T.dispara + 1.0) + (k - 3) * 4, 8, k < 3); }
  setOp('#candsA', cenB ? 0 : 1); setOp('#candsB', cenB ? (lado ? ci(f, [fr(T.lado), fr(T.lado) + 10], [1, .2]) : 1) : 0);
  const du = ci(f, [fr(T.linha), fr(T.linha) + 12], [0, 1], E.outCubic); const dl = $('#dado'); dl.setAttribute('y2', lerp(D.YT, D.YB, du)); dl.style.opacity = du > 0 ? (.75 + .25 * osc(f, .12, 0, 1)) : 0;
  apply($('#chip'), chOn ? entryUp(f, fr(T.linha) + 6, 9, 20, 6) : { opacity: 0 });
  const pOn = !cenB && t >= T.parado + .9 && t < Math.min(T.antes, T.cen2); const pu = ci(f, [fr(T.parado + .9), fr(T.parado + 1.3)], [0, 1], E.outCubic); setOp('#parado', pOn ? pu : 0); setOp('#parado-l', pOn ? pu : 0);
  const aOn = D.ANTES && t >= T.antes + .5 && t < T.cen2; const au = ci(f, [fr(T.antes + .5), fr(T.antes + 1.0)], [0, 1], E.outCubic); setOp('#antes', aOn ? au : 0); setOp('#antes-l', aOn ? ci(f, [fr(T.antes + .9), fr(T.antes + 1.3)], [0, 1]) : 0);
  draw('#linA', lado ? ci(f, [fr(T.lado + .2), fr(T.lado + 1.2)], [0, 1], E.outCubic) : 0); draw('#linB', lado ? ci(f, [fr(T.lado + .5), fr(T.lado + 1.6)], [0, 1], E.outCubic) : 0);
  setOp('#linA-l', lado ? ci(f, [fr(T.lado + 1.1), fr(T.lado + 1.5)], [0, 1]) : 0); setOp('#linB-l', lado ? ci(f, [fr(T.lado + 1.5), fr(T.lado + 1.9)], [0, 1]) : 0);
  const vr = $('#var'); let vt = '—', vc = D.CORES.MUTED;
  if (!cenB && t >= T.parado + .3) { vt = pct(D.VA * ci(f, [fr(T.parado + .3), fr(T.parado + 1.6)], [0, 1])); vc = D.CORES.C; }
  if (cenB && t >= T.dispara) { vt = pct(D.VB * ci(f, [fr(T.dispara), fr(T.dispara + 2.4)], [0, 1], E.outCubic)); vc = D.CORES.G; }
  if (vr.textContent !== vt) vr.textContent = vt; vr.style.fill = vc;
  // cartão do dado
  const cdEl = $('#card'); apply(cdEl, entryUp(f, 12, 12, 40, 12)); if (!chOn) cdEl.style.opacity = 0; else if (chBlur) cdEl.style.filter = `blur(${chBlur}px)`;
  const chip = $('#cd-c'); const ctx = D.CEN + (cenB ? ' 2' : ' 1'); if (chip.textContent !== ctx) chip.textContent = ctx; chip.style.transform = `scale(${pulso(f, T.cen2, .25)})`;
  const V = cenB ? D.B : D.A; const eOn = cenB || t >= T.esp; valor('#v0', eOn ? V[0] : '—', eOn ? '' : 'vazio').style.transform = `scale(${pulso(f, T.esp) * pulso(f, T.esp2)})`;
  const rOn = cenB ? t >= T.real2 : t >= T.real1; valor('#v1', rOn ? V[1] : '—', rOn ? (cenB ? 'dest' : '') : 'vazio').style.transform = `scale(${pulso(f, T.real1 + .1) * pulso(f, T.real2 + .1, .18)})`;
  const sOn = cenB ? t >= Math.min(T.surp, T.real2 + 2.2) : t >= T.real1 + 1.2; valor('#v2', sOn ? V[2] : '—', sOn ? (cenB ? (t >= T.surp ? 'dest' : '') : 'mu') : 'vazio').style.transform = `scale(${pulso(f, T.surp, .18)})`;
  const sl = $('#selo'); if (!sl._ok) { sl._ok = 1; sl.src = MARCA[MARCA.length - 1]; } sl.style.opacity = chOn && t > .3 ? .9 : 0; $('#aviso').style.opacity = chOn ? 1 : 0;
  // câmera
  const cam = camAt(t); let z = cam.z, shx = 0, shy = 0, punch = 1, blur = 0;
  SOCOS.forEach(([ts, amp], k) => { const h = fr(ts); const pk = f < h - 1 ? 0 : f < h + 3 ? E.outExpo(ci(f, [h - 1, h + 3], [0, 1])) : 1 - E.inOutSine(ci(f, [h + 3, h + 24], [0, 1]));
    z += amp * pk; const d = f - h; if (d >= 0 && d < 7) { const a = (1 - d / 7) * (5 + 40 * amp); shx += (rand('sx' + k + ':' + f) - .5) * a; shy += (rand('sy' + k + ':' + f) - .5) * a; }
    punch *= 1 + .025 * ci(f, [h, h + 2, h + 10], [0, 1, 0]); if (d >= 0 && d < 3) blur = Math.max(blur, 1.4); });
  CAM.setAttribute('transform', `translate(${PCX + shx} ${PCY + shy}) scale(${z}) translate(${-cam.fx} ${-cam.fy})`);
  apply($('#ch'), { opacity: chOn ? 1 : 0, scale: punch * chScale, blur: Math.max(blur, chBlur) });
  // legendas
  $('#caps').style.opacity = chOn ? 1 : 0; let ci_ = -1; for (let i = CAPS.length - 1; i >= 0; i--) if (t >= CAPS[i].t) { ci_ = i; break; }
  const cp = $('#caps p'); if (ci_ >= 0 && CAPS[ci_].h) { if (capCur !== ci_) { capCur = ci_; cp.innerHTML = CAPS[ci_].h; capW = [...cp.querySelectorAll('.w')]; } const lf = f - fr(CAPS[ci_].t); cp.style.visibility = 'visible'; capW.forEach((w, k) => apply(w, entryUp(lf, k * 1.5 + (w.classList.contains('au') ? 1 : 0), 7, 22, 8))); } else cp.style.visibility = 'hidden';
  // assinatura
  apply($('#black'), { opacity: ci(f, [fA - 6, fA], [0, 1]) }); const m = $('#marca'); const mi = f - fA;
  if (mi >= 0) { m.style.display = 'block'; const k = Math.min(MARCA.length, 1 + Math.floor(mi * 25 / 30)); const im = m.firstElementChild; if (im._cur !== k) { im._cur = k; im.src = MARCA[k - 1]; (window.__pend = window.__pend || []).push(im.decode().catch(() => null)); } } else m.style.display = 'none';
  apply($('#tag'), entryUp(f, fA + fr(1.2), 14, 30, 10)); apply($('#cta'), entryUp(f, fA + fr(2.0), 14, 30, 10));
}
// capa: congela num quadro forte e põe o gancho como título (usado por fazer.py)
window.__capa = titulo => { ['#caps', '#aviso', '#chip', '#card', '#selo'].forEach(s => $(s).style.display = 'none'); const st = $('#stage');
  CAM.setAttribute('transform', ''); const ch = $('#ch'); ch.style.filter = 'none'; ch.style.opacity = 1; ch.style.transform = 'translateY(250px)'; setOp('#candsB', .35);
  const h = document.createElement('div'); h.style.cssText = 'position:absolute;left:92px;top:400px;width:900px;font-weight:800;font-size:124px;letter-spacing:-.05em;line-height:.98;color:#FCFCF1'; if (getComputedStyle($('#caps')).direction === 'rtl') { h.style.direction = 'rtl'; h.style.textAlign = 'right'; } h.innerHTML = titulo; st.appendChild(h);
  const lg = document.createElement('img'); lg.src = MARCA[MARCA.length - 1]; lg.style.cssText = 'position:absolute;left:84px;top:290px;width:332px;height:70px;mix-blend-mode:lighten'; st.appendChild(lg); return lg.decode(); };
Motion.mount({ width: 1080, height: 1920, fps: 30, frames: TOTAL, render });
const __seek0 = window.__seek; if (__seek0) window.__seek = n => { window.__pend = []; const r = __seek0(n); return Promise.all(window.__pend).then(() => r); };
