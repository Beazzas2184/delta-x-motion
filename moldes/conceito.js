const D = __DADOS__; const MARCA = __MARCA__; const TOTAL = Math.round(D.TOTAL * 30), CAPS = D.CAPS, BL = D.BL; const fr = t => Math.round(t * 30);
let capCur = -1, capW = []; const LEN = new Map();
const EL = BL.map((b, i) => { const e = $('#b' + i); const o = { e, dr: [...e.querySelectorAll('.dr')], gw: [...e.querySelectorAll('.gw')], ap: [...e.querySelectorAll('.ap')], w: [] };
  if (b.tipo === 'tela') { const h = e.querySelector('h1'); const toks = []; h.childNodes.forEach(n => { if (n.nodeName === 'BR') toks.push(null); else if (n.nodeType === 3) n.textContent.split(/\s+/).filter(Boolean).forEach(w => toks.push(w)); else toks.push(n.outerHTML); });
    h.innerHTML = toks.map(t => t === null ? '<br>' : (t.startsWith('<') ? t.replace('class="hl"', 'class="hl w"') : `<span class="w">${t}</span>`)).join(' '); o.w = [...h.querySelectorAll('.w')]; }
  return o; });
function render(f) {
  const t = f / 30; const fA = fr(D.CTA);
  apply($('#bg-glow'), { opacity: osc(f, .03, .7, 1) }); grain($('#bg-noise'), f);
  let cheia = false;
  BL.forEach((b, i) => { const o = EL[i]; const on = t >= b.t0 - .05 && t < b.t1 + .12; o.e.style.visibility = on ? 'visible' : 'hidden'; if (!on) return; const lf = f - fr(b.t0), d = fr(b.t1 - b.t0);
    if (b.tipo === 'tela') { cheia = cheia || (t >= b.t0 - .05 && t < b.t1); o.e.style.opacity = t < b.t1 ? ci(lf, [-2, 0], [0, 1]) : 0; o.w.forEach((w, k) => apply(w, combine(entryUp(lf, k * 2.5, 9, 46, 14), exitTo(lf, d - 8 + k * .4, 'up', 70, 7, 14)))); return; }
    apply(o.e, combine(entryUp(lf, 0, 9, 46, 12), exitTo(lf, d - 5, 'up', 70, 7, 12)));
    o.dr.forEach(p => { if (!LEN.has(p)) LEN.set(p, p.getTotalLength()); const L = LEN.get(p), k = +p.dataset.k; const u = ci(lf, [10 + k * 15, 44 + k * 15], [0, 1], E.inOutSine); p.style.strokeDasharray = L; p.style.strokeDashoffset = L * (1 - u); p.style.opacity = u > .005 ? 1 : 0; });
    o.gw.forEach(g => { const k = +g.dataset.k; g.style.transform = `scaleY(${Math.max(.001, spring(lf - 8 - k * 4, SPRING.snappy))})`; });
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
window.__capa = titulo => { ['#caps', '#aviso', '#selo', '#tema'].forEach(s => $(s).style.display = 'none'); const st = $('#stage'); const s = $('#serie'); s.style.cssText += ';left:92px;right:auto;top:372px;font-size:26px;opacity:1';
  const b = $('#blocos'); b.style.transformOrigin = '540px 360px'; b.style.transform = 'translateY(470px) scale(.86)';
  const h = document.createElement('div'); h.style.cssText = 'position:absolute;left:92px;top:420px;width:900px;font-weight:800;font-size:120px;letter-spacing:-.05em;line-height:.98;color:#FCFCF1'; h.innerHTML = titulo; st.appendChild(h);
  const lg = document.createElement('img'); lg.src = MARCA[MARCA.length - 1]; lg.style.cssText = 'position:absolute;left:84px;top:280px;width:332px;height:70px;mix-blend-mode:lighten'; st.appendChild(lg); return lg.decode(); };
Motion.mount({ width: 1080, height: 1920, fps: 30, frames: TOTAL, render });
const __seek0 = window.__seek; if (__seek0) window.__seek = n => { window.__pend = []; const r = __seek0(n); return Promise.all(window.__pend).then(() => r); };
