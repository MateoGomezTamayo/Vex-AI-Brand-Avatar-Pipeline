# MyFinance explicado por Vex, contado como historia: arranca en frío (sin marca) con la quincena que se derrite,
# Vex se asoma asustado, entra girando y presenta la app. Vex tiene gestos propios de este video: ojos de susto con gota
# de sudor, ojos felices, ojos de plata ($), saludo con la mano, señala el celular y celebra.
# Las capturas de la app usan DATOS DE EJEMPLO, nunca los de Mateo.
import sys, pathlib
d = pathlib.Path(__file__).parent; sys.path.insert(0, str(d.parent / 'comun'))
from base_html import armar

V, V2 = '#15803D', '#4ADE80'
CSS = f'''.esc {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; opacity: 0; pointer-events: none; }}
.brand, .tag {{ opacity: 0; }}
#flash {{ position: absolute; inset: 0; background: #fff; opacity: 0; z-index: 50; pointer-events: none; }}
#oscuro {{ position: absolute; inset: 0; background: radial-gradient(circle at 50% 40%, rgba(0,0,0,0) 30%, rgba(0,6,16,.6) 100%); pointer-events: none; }}
#barra {{ position: absolute; top: 40px; left: 70px; right: 70px; display: flex; gap: 10px; z-index: 40; opacity: 0; }}
#barra i {{ flex: 1; height: 8px; border-radius: 8px; background: rgba(255,255,255,.18); overflow: hidden; }}
#barra i b {{ display: block; height: 100%; width: 0; background: {V2}; }}
.slam {{ position: absolute; left: 0; right: 0; text-align: center; font-weight: 800; letter-spacing: -3px; line-height: 1; text-shadow: 0 16px 50px rgba(0,0,0,.55); opacity: 0; }}
.cal {{ position: absolute; left: 340px; width: 400px; top: 170px; height: 380px; border-radius: 44px; background: #fff; color: #0B1B2E; text-align: center; overflow: hidden; box-shadow: 0 50px 100px -30px rgba(0,0,0,.85); transform-origin: 50% 0; opacity: 0; }}
.cal .top {{ background: #DC2626; color: #fff; font-weight: 800; font-size: 40px; letter-spacing: 6px; padding: 22px 0; }}
.cal .n {{ font-weight: 800; font-size: 210px; line-height: 1.15; letter-spacing: -8px; font-variant-numeric: tabular-nums; }}
.saldo {{ position: absolute; left: 0; right: 0; top: 650px; text-align: center; font-weight: 800; font-size: 150px; letter-spacing: -6px; font-variant-numeric: tabular-nums; text-shadow: 0 16px 50px rgba(0,0,0,.6); }}
.saldo-k {{ position: absolute; left: 0; right: 0; top: 600px; text-align: center; font-weight: 700; font-size: 38px; color: #C9DCEB; letter-spacing: 2px; opacity: 0; }}
.rec {{ position: absolute; left: 0; top: 0; background: #FFFDF7; color: #0B1B2E; font-weight: 800; font-size: 36px; border-radius: 14px; padding: 16px 24px 22px; box-shadow: 0 20px 40px -14px rgba(0,0,0,.7); white-space: nowrap; opacity: 0; }}
.rec small {{ display: block; font-size: 22px; color: #6B7A8C; letter-spacing: 2px; }}
.rec b {{ color: #DC2626; }}
.logo {{ font-weight: 800; font-size: 170px; letter-spacing: -6px; }}
.logo b {{ color: {V2}; font-weight: 800; }}
.phone {{ position: absolute; border-radius: 70px; background: #0B1B2E; padding: 16px; box-shadow: 0 60px 120px -30px rgba(0,0,0,.85), 0 0 0 3px #1F5A3A; }}
.phone .scr {{ position: relative; width: 100%; height: 100%; border-radius: 56px; overflow: hidden; background: #F3F7F4; }}
.phone .scr img {{ position: absolute; left: 0; top: 0; width: 100%; }}
.chip {{ position: absolute; left: 70px; background: rgba(74,222,128,.18); border: 3px solid rgba(74,222,128,.8); color: #fff; font-weight: 800; font-size: 32px; border-radius: 999px; padding: 14px 28px; white-space: nowrap; opacity: 0; }}
.burbuja {{ position: absolute; background: #fff; color: #0B1B2E; font-weight: 800; font-size: 44px; border-radius: 40px; padding: 22px 36px; box-shadow: 0 30px 60px -20px rgba(0,0,0,.7); white-space: nowrap; opacity: 0; transform-origin: 0 100%; }}
.burbuja::after {{ content: ""; position: absolute; left: 50px; bottom: -26px; border: 16px solid transparent; border-top: 20px solid #fff; border-left-width: 4px; }}
.alerta {{ position: absolute; left: 70px; right: 70px; top: 230px; background: #fff; color: #0B1B2E; border-radius: 34px; padding: 26px 34px; display: flex; align-items: center; gap: 24px; box-shadow: 0 50px 100px -30px rgba(0,0,0,.8); opacity: 0; z-index: 5; }}
.alerta .ic {{ width: 84px; height: 84px; flex: none; border-radius: 22px; background: #DCE8FB; color: #2563C9; display: grid; place-items: center; font-size: 50px; font-weight: 800; }}
.alerta small {{ display: block; font-size: 26px; color: #4A5B70; font-weight: 600; }}
.alerta b {{ display: block; font-size: 38px; }}
.alerta .m {{ margin-left: auto; font-weight: 800; font-size: 44px; color: #2563C9; white-space: nowrap; }}
.toque {{ position: absolute; width: 110px; height: 110px; border-radius: 50%; border: 8px solid #fff; background: rgba(74,222,128,.35); opacity: 0; z-index: 7; }}
.aviso {{ position: absolute; left: 70px; top: 800px; background: #FEF3C7; color: #78350F; font-weight: 800; font-size: 32px; border-radius: 22px; padding: 18px 26px; box-shadow: 0 30px 60px -20px rgba(0,0,0,.7); white-space: nowrap; opacity: 0; z-index: 5; }}
.cont {{ position: absolute; left: 70px; right: 70px; top: 320px; font-weight: 800; font-size: 150px; line-height: .9; letter-spacing: -6px; white-space: nowrap; font-variant-numeric: tabular-nums; color: {V2}; }}
.cont small {{ font-size: 60px; letter-spacing: 0; color: #B9E8C9; margin-left: 12px; }}
.cont-k {{ position: absolute; left: 76px; top: 255px; font-size: 40px; font-weight: 700; color: #C9DCEB; opacity: 0; }}
.paso {{ position: absolute; left: 70px; right: 70px; background: #fff; color: #0B1B2E; border-radius: 30px; padding: 26px 32px; display: flex; align-items: center; gap: 26px; box-shadow: 0 40px 80px -24px rgba(0,0,0,.75); opacity: 0; }}
.paso i {{ font-style: normal; width: 70px; height: 70px; flex: none; border-radius: 50%; display: grid; place-items: center; font-weight: 800; font-size: 38px; color: #fff; background: {V}; }}
.paso b {{ display: block; font-size: 40px; }} .paso small {{ display: block; font-size: 28px; color: #4A5B70; font-weight: 600; margin-top: 4px; }}
.frasco {{ position: absolute; left: 110px; top: 1050px; width: 270px; height: 330px; border: 8px solid rgba(220,240,255,.85); border-top-width: 0; border-radius: 30px 30px 70px 70px; overflow: hidden; background: rgba(255,255,255,.06); opacity: 0; }}
.frasco::before {{ content: ""; position: absolute; left: -8px; right: -8px; top: 0; height: 14px; background: rgba(220,240,255,.85); border-radius: 8px; }}
.frasco i {{ position: absolute; left: 0; right: 0; bottom: 0; height: 0; background: linear-gradient(180deg, #FCD34D, #D97706); }}
.frasco span {{ position: absolute; left: 0; right: 0; bottom: 18px; text-align: center; font-weight: 800; font-size: 34px; color: #fff; text-shadow: 0 2px 8px rgba(0,0,0,.6); }}
.moneda {{ position: absolute; width: 74px; height: 74px; margin: -37px 0 0 -37px; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #FDE68A, #F59E0B 60%, #B45309); border: 4px solid #92400E; color: #78350F; font-weight: 800; font-size: 40px; display: grid; place-items: center; opacity: 0; z-index: 6; }}
.ej {{ position: absolute; right: 70px; top: 262px; font-size: 26px; letter-spacing: 3px; color: #8FB4DA; font-weight: 700; opacity: 0; }}
'''

RECIBOS = [('ARRIENDO', 700000, 170, 300, -18), ('MERCADO', 320000, 880, 330, 14), ('TARJETA', 118000, 540, 1400, -6),
           ('RAPPI', 85000, 140, 1040, -10), ('TAXI', 60000, 920, 1040, 12), ('CELULAR', 55000, 540, 1180, 6),
           ('SALIDAS', 180000, 190, 1290, 8), ('SUSCRIPCIONES', 45000, 850, 1290, -14)]
fmt = lambda n: '−$ ' + f'{n:,}'.replace(',', '.')
RECS = ''.join(f'<div class="rec" id="r{i}"><small>{n}</small><b>{fmt(v)}</b></div>' for i, (n, v, *_) in enumerate(RECIBOS))
MONEDAS = ''.join(f'<div class="moneda" id="mo{i}">$</div>' for i in range(12))

HTML = f'''
<div id="oscuro"></div>
<div id="barra">{''.join('<i><b></b></i>' for _ in range(6))}</div>
<div class="esc" id="c-frio">
  <div class="cal" id="cal"><div class="top">QUINCENA</div><div class="n" id="dia">1</div></div>
  <div class="saldo-k" id="sk">En tu cuenta</div>
  <div class="saldo" id="saldo">$ 0</div>
  {RECS}
</div>
<div class="esc" id="c-giro">
  <div class="slam logo" id="lg" style="top:300px">My<b>Finance</b></div>
  <div class="slam" id="lgs" style="top:500px;font-size:46px;letter-spacing:1px;color:#B9E8C9;font-weight:700">Tu plata, en orden</div>
</div>
<div class="esc" id="c-vex">
  <div class="burbuja" id="bb" style="left:600px;top:300px">¡Hola!</div>
  <div class="chip" id="ia" style="left:auto;right:70px;top:450px">Avatar de IA</div>
</div>
<div class="esc" id="c-registro">
  <div class="phone" id="ph1" style="left:430px;top:330px;width:580px;height:1130px"><div class="scr"><img src="img/nuevo.webp" alt=""></div></div>
  <div class="toque" id="tq1" style="left:742px;top:697px"></div>
  <div class="toque" id="tq2" style="left:843px;top:1382px"></div>
  <div class="chip" id="r0" style="top:600px">Dos toques</div>
  <div class="alerta" id="al"><div class="ic">↑</div><div><small>Alerta del banco · ahora</small><b>Te consignaron</b></div><div class="m">+ $ 800.000</div></div>
  <div class="chip" id="ok" style="top:420px;background:{V};border-color:{V}">✓ Registrado solo</div>
</div>
<div class="esc" id="c-caja">
  <div class="chip" id="k0" style="top:420px">Para mover hoy</div>
  <div class="chip" id="k1" style="top:540px">Pagos que vienen</div>
  <div class="aviso" id="av">⏰ Arriendo en 2 días</div>
  <div class="chip" id="k3" style="top:660px">Me deben · Debo</div>
  <div class="phone" id="ph2" style="left:430px;top:290px;width:580px;height:1210px"><div class="scr">
    <img id="i2" src="img/resumen.webp" alt=""><img id="i3" src="img/caja.webp" alt="" style="transform:translateX(100%)">
  </div></div>
</div>
<div class="esc" id="c-asesor">
  <div class="cont-k" id="ck">Tu asesor: puedes ahorrar</div>
  <div class="ej" id="ej">DATOS DE EJEMPLO</div>
  <div class="cont"><span id="num">$ 0</span><small>/mes</small></div>
  <div class="paso" id="s0" style="top:560px"><i>1</i><div><b>Tarjeta en cero</b><small>Febrero de 2027</small></div></div>
  <div class="paso" id="s1" style="top:720px"><i>2</i><div><b>Fondo de emergencia</b><small>Mayo de 2027</small></div></div>
  <div class="frasco" id="fr"><i id="frl"></i><span id="frt">$ 0</span></div>
  {MONEDAS}
</div>
<div class="cta" id="cta"><div class="btn" style="background:{V};box-shadow:0 20px 50px rgba(21,128,61,.5)">Una app así, para ti</div><p>vextrumlabs.com</p></div>
<div id="flash"></div>
'''

JS = 'const RECIBOS = ' + str([list(r) for r in RECIBOS]).replace("'", '"') + ';\n' + '''
const cl = x => Math.max(0, Math.min(1, x));
const back = x => { x = cl(x); const c1 = 1.9, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
const pop = (el, t0, t, extra = '', d = 0.42) => { el.style.opacity = cl((t - t0) / 0.12); el.style.transform = `${extra} scale(${t < t0 ? 0.3 : 0.3 + 0.7 * back((t - t0) / d)})`; };
const toque = (el, t0, t) => { const k = cl((t - t0) / 0.5); el.style.opacity = Math.sin(k * Math.PI); el.style.transform = `scale(${0.6 + k * 0.6})`; };
const COP = n => '$ ' + Math.round(n).toLocaleString('es-CO');
const SEC = DATOS.secciones;
// Lugar de Vex en cada escena: [escala, x, y, giro]. En el frío empieza escondido abajo y se asoma en "¿y la plata?"
const POS = { frio0: [0.7, 1050, 420, -30], frio: [0.7, 420, 380, -26], giro: [0.78, 0, 230, 0], vex: [0.95, -60, 60, 0],
              registro: [0.42, -330, 330, 0], caja: [0.42, -330, 330, 0], asesor: [0.46, 300, 450, 0], cta: [0.85, 0, -170, 0] };
let K = null;
function claves() {
  K = { quin: kw('frio', 'quincena'), cinco: kw('frio', '5'), plata: kw('frio', 'plata'), my: kw('giro', ['myfinance', 'my']),
        hola: kw('vex', 'soy'), ia: kw('vex', 'avatar'), rap: kw('vex', 'rapidito'),
        toq: kw('registro', 'toques'), gasto: kw('registro', 'gasto'), cons: kw('registro', 'consignan'), solo: kw('registro', 'solo'),
        mover: kw('caja', 'mover'), pagos: kw('caja', 'pagos'), pasen: kw('caja', 'pasen'), debe: kw('caja', 'debe'),
        mejor: kw('asesor', 'mejor'), ahorrar: kw('asesor', 'ahorrar'), tarj: kw('asesor', 'tarjeta'), fondo: kw('asesor', 'fondo'),
        quieres: kw('cta', 'quieres'), esc: kw('cta', 'escribenos') };
}
function vexLugar(t) {
  let i = 0; while (i < SEC.length - 1 && t >= SEC[i + 1].start - 0.45) i++;
  const id = SEC[i].id;
  let a, b, k, salto = 0, giro = 0;
  if (id === 'frio') { a = POS.frio0; b = POS.frio; k = back((t - K.plata + 0.15) / 0.5); }
  else {
    const t0 = SEC[i].start - 0.45; a = POS[SEC[i - 1].id]; b = POS[id]; k = back((t - t0) / 0.6);
    salto = Math.sin(cl((t - t0) / 0.6) * Math.PI) * 80;
    if (id === 'giro') { giro = 360 * ease((t - t0) / 0.8); salto = Math.sin(cl((t - t0) / 0.8) * Math.PI) * 260; k = back((t - t0) / 0.8); }
  }
  const s = a[0] + (b[0] - a[0]) * k, x = a[1] + (b[1] - a[1]) * k, y = a[2] + (b[2] - a[2]) * k - salto, r = a[3] + (b[3] - a[3]) * k + giro;
  let sq = 0; SEC.slice(1).forEach(S => { const c = t - (S.start + 0.15); if (c > 0 && c < 0.5) sq = Math.max(sq, Math.sin(c / 0.5 * Math.PI) * Math.exp(-c * 4) * 0.12); });
  $('vex').setAttribute('transform', `translate(${540 + x} ${950 + y}) rotate(${r}) scale(${s * (1 + sq)} ${s * (1 - sq)}) translate(-540 -950)`);
}

// ---- Gestos propios de Vex: se aplican después del render base (ojos, gota de sudor, manos) ----
const NS = 'http://www.w3.org/2000/svg';
const mk = (tag, attrs, parent) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); parent.appendChild(e); return e; };
let G2 = null;
function gestos() {
  const cara = $('cara'), cab = $('cabeza');
  G2 = { plata: [450, 630].map(x => { const e = mk('text', { x, y: 812, 'text-anchor': 'middle', 'font-size': 130, 'font-weight': 800, fill: '#4ADE80', stroke: 'none', 'font-family': 'M, sans-serif', opacity: 0 }, cara); e.textContent = '$'; return e; }),
         feliz: [450, 630].map(x => mk('path', { d: `M${x - 36} 792 Q${x} 728 ${x + 36} 792`, fill: 'none', 'stroke-width': 18, 'stroke-linecap': 'round', opacity: 0 }, cara)),
         gota: mk('path', { d: 'M0 -40 C 22 -6 26 10 0 22 C -26 10 -22 -6 0 -40 Z', fill: '#9FD8FF', stroke: '#fff', 'stroke-width': 4, opacity: 0 }, cab) };
}
function modoOjos(t) {
  if (t >= K.plata - 0.1 && t < SEC[1].start - 0.3) return 'susto';
  if (t >= K.my && t < K.my + 1.6) return 'feliz';
  if (t >= K.ahorrar && t < K.tarj + 0.2) return 'plata';
  if (t >= K.esc) return 'feliz';
  return 'normal';
}
function vexExtra(t) {
  if (!K) claves();
  if (!G2) gestos();
  const m = modoOjos(t), ab = Math.max(0.08, parpadeo(t));
  let dx = Math.sin(t * 0.7) * 10, dy = 0, sc = 1;
  if (t > K.cons && t < K.solo + 1) { dx = 24; dy = -26; }                    // mira la alerta del banco
  else if ((t > SEC[3].start && t < K.cons) || (t > SEC[4].start && t < SEC[5].start - 0.3)) { dx = 26; dy = 4; }  // mira el celular
  if (m === 'susto') sc = 1.3;
  const abiertos = m === 'normal' || m === 'susto';
  [['ojoI', 450], ['ojoD', 630]].forEach(([id, x]) => { $(id).setAttribute('transform', `translate(${x + dx} ${770 + dy}) scale(${sc} ${sc * ab})`); $(id).style.opacity = abiertos ? 1 : 0; });
  G2.plata.forEach((e, i) => { e.setAttribute('opacity', m === 'plata' ? 1 : 0); e.setAttribute('transform', `translate(0 ${Math.sin(t * 9 + i * 2) * 6})`); });
  G2.feliz.forEach(e => e.setAttribute('opacity', m === 'feliz' ? 1 : 0));
  const g = cl((t - K.plata) / 1.4);
  G2.gota.setAttribute('opacity', m === 'susto' ? Math.min(1, g * 4) : 0);
  G2.gota.setAttribute('transform', `translate(735 ${520 + g * 110}) scale(${0.8 + g * 0.3})`);
  if (m === 'susto' && t > K.plata + 0.5) bocas.forEach(b => b.style.display = b.dataset.m === 'E' ? '' : 'none');
  const mi = $('manoI'), md = $('manoD');
  if (m === 'susto') { mi.setAttribute('transform', `translate(330 ${880 + Math.sin(t * 30) * 5}) rotate(10)`); md.setAttribute('transform', `translate(750 ${880 + Math.cos(t * 30) * 5}) rotate(-10)`); }
  else if (t >= K.hola - 0.2 && t < K.rap + 0.4) md.setAttribute('transform', `translate(905 ${760 + Math.sin(t * 7) * 10}) rotate(${-20 + Math.sin(t * 14) * 30})`);
  else if ((t > SEC[3].start + 0.2 && t < SEC[3].end) || (t > SEC[4].start + 0.2 && t < SEC[4].end)) md.setAttribute('transform', `translate(${960 + Math.sin(t * 5) * 10} 1010) rotate(-55)`);
  else if (t >= K.quieres) { const j = Math.sin(t * 8) * 22; mi.setAttribute('transform', `translate(170 ${820 + j}) rotate(-25)`); md.setAttribute('transform', `translate(910 ${820 - j}) rotate(25)`); }
}
const _base = render;
render = function (t) { _base(t); vexExtra(t); };

function animar(t) {
  if (!K) claves();
  vexLugar(t);
  let fl = 0, z = 0, sx = 0, sy = 0;
  SEC.slice(1).forEach(S => { const h = S.start - 0.06; if (t >= h) { fl = Math.max(fl, 0.55 * Math.exp(-(t - h) * 13)); z += 0.035 * Math.exp(-(t - h) * 8); } });
  [K.plata, K.my, K.ahorrar].forEach(h => { if (t >= h) { const e = Math.exp(-(t - h) * 9); z += 0.03 * e; sx += Math.sin((t - h) * 80) * 14 * e; sy += Math.cos((t - h) * 67) * 10 * e; } });
  $('flash').style.opacity = fl;
  document.body.style.transform = `translate(${sx}px, ${sy}px) scale(${1 + z})`;
  const mar = cl((t - K.my - 0.4) / 0.5);
  document.querySelector('.brand').style.opacity = mar; document.querySelector('.tag').style.opacity = mar; $('barra').style.opacity = mar;
  $('oscuro').style.opacity = 1 - cl((t - SEC[1].start + 0.3) / 0.4);
  [...$('barra').children].forEach((el, i) => { const s = SEC[i + 1]; el.firstChild.style.width = (s ? cl((t - s.start) / (s.end - s.start)) * 100 : 0) + '%'; });

  // 1. Frío: calendario de quincena, el saldo sube y los recibos se lo llevan; el día 5 queda en rojo
  const f0 = SEC[0].start, fin = SEC[1].start - 0.3;
  $('c-frio').style.opacity = 1 - cl((t - fin) / 0.3); $('c-frio').style.transform = 'none';
  const flip = cl((t - K.cinco + 0.1) / 0.35);
  pop($('cal'), f0, t, `perspective(900px) rotateX(${(flip < 0.5 ? flip : 1 - flip) * 160}deg) rotate(${-3 + Math.sin(t * 2) * 1.5}deg)`);
  $('dia').textContent = flip >= 0.5 ? '5' : '1';
  pop($('sk'), f0 + 0.3, t);
  const sube = ease((t - K.quin) / 0.55), r0 = K.quin + 0.75, r1 = K.cinco - 0.05;
  let gastado = 0;
  RECIBOS.forEach(([n, v, x, y, rot], i) => {
    const t0 = r0 + (r1 - r0) * i / RECIBOS.length, k = cl((t - t0) / 0.45), el = $('r' + i);
    el.style.opacity = t < t0 ? 0 : 1 - cl((t - K.plata + 0.1) / 0.3);
    el.style.left = (540 + (x - 540) * back(k)) + 'px'; el.style.top = (720 + (y - 720) * back(k)) + 'px';
    el.style.transform = `translate(-50%, -50%) rotate(${rot * k + Math.sin(t * 3 + i) * 3 * k}deg) scale(${0.4 + 0.6 * back(k)})`;
    gastado += v * cl((t - t0) / 0.25);
  });
  $('saldo').textContent = COP(gastado > 0 ? Math.max(37000, 1600000 * sube - gastado) : 1600000 * sube);
  $('saldo').style.color = t >= K.cinco ? '#FCA5A5' : (sube > 0 ? '#4ADE80' : '#fff');
  $('saldo').style.transform = `scale(${1 + (t > K.quin ? 0.14 * Math.exp(-(t - K.quin) * 5) : 0) + (t > K.plata ? 0.06 * Math.exp(-(t - K.plata) * 5) : 0)})`;

  // 2. Giro: el logo cae de golpe
  pop($('lg'), K.my, t); pop($('lgs'), K.my + 0.4, t);

  // 3. Vex saluda
  pop($('bb'), K.hola, t, 'rotate(-4deg)'); pop($('ia'), K.ia, t, 'rotate(3deg)');

  // 4. Registro: celular, dos toques, y la alerta del banco cae sola
  const ph = cl((t - SEC[3].start + 0.2) / 0.55);
  $('ph1').style.transform = `translateX(${(1 - back(ph)) * 600}px) rotate(${(1 - ph) * 14}deg)`;
  pop($('r0'), K.gasto, t, 'rotate(-3deg)'); toque($('tq1'), K.toq - 0.35, t); toque($('tq2'), K.toq + 0.15, t);
  const al = cl((t - K.cons) / 0.5);
  $('al').style.opacity = cl((t - K.cons) / 0.15);
  $('al').style.transform = `translateY(${(1 - back(al)) * -260}px) rotate(${Math.sin(cl((t - K.cons) / 0.6) * Math.PI * 3) * 2}deg)`;
  pop($('ok'), K.solo + 0.1, t, 'rotate(-2deg)');

  // 5. Caja: resumen, aviso del arriendo que se mueve como alarma, y la cartera
  const p2 = cl((t - SEC[4].start + 0.2) / 0.55);
  $('ph2').style.transform = `translateX(${(1 - back(p2)) * 600}px) rotate(${(1 - p2) * 14}deg)`;
  const sw = cl((t - K.debe + 0.15) / 0.3);
  $('i2').style.transform = `translateX(${-sw * 100}%)`; $('i3').style.transform = `translateX(${(1 - sw) * 100}%) translateY(${-cl((t - K.debe - 0.4) / 2.2) * 40}%)`;
  pop($('k0'), K.mover, t, 'rotate(-2deg)'); pop($('k1'), K.pagos, t, 'rotate(2deg)'); pop($('k3'), K.debe, t, 'rotate(-2deg)');
  pop($('av'), K.pasen - 0.25, t, `rotate(${Math.sin(t * 22) * 4 * Math.exp(-Math.max(0, t - K.pasen) * 1.5)}deg)`);
  if (t > K.debe) $('av').style.opacity = 1 - cl((t - K.debe) / 0.3);

  // 6. Asesor: contador, pasos del plan y monedas que caen al frasco
  pop($('ck'), K.mejor, t); pop($('ej'), SEC[5].start + 0.3, t);
  $('num').textContent = COP(Math.round(920000 * ease((t - K.mejor) / Math.max(0.6, K.ahorrar - K.mejor + 0.3)) / 1000) * 1000);
  pop($('s0'), K.tarj, t, `translateX(${(1 - cl((t - K.tarj) / 0.3)) * 300}px)`);
  pop($('s1'), K.fondo, t, `translateX(${(1 - cl((t - K.fondo) / 0.3)) * 300}px)`);
  pop($('fr'), K.ahorrar - 0.3, t);
  let dentro = 0;
  for (let i = 0; i < 12; i++) {
    const t0 = K.ahorrar + i * 0.4, k = cl((t - t0) / 0.6), el = $('mo' + i);
    const x = 245 + Math.sin(i * 2.3) * 60, y0 = 470, y1 = 1320 - Math.min(i, 9) * 16;
    el.style.opacity = t < t0 || k >= 1 || t > SEC[6].start - 0.3 ? 0 : 1;
    el.style.left = x + 'px'; el.style.top = (y0 + (y1 - y0) * k * k) + 'px';
    el.style.transform = `rotateY(${t * 540 + i * 40}deg)`;
    if (k >= 1) dentro++;
  }
  $('frl').style.height = (dentro / 12 * 80) + '%'; $('frt').textContent = COP(Math.round(dentro / 12 * 920000 / 1000) * 1000);

  // 7. Cierre
  const tc = K.esc; $('cta').style.opacity = ease((t - tc) / 0.4); $('cta').style.transform = `scale(${0.8 + 0.2 * back((t - tc) / 0.45)})`;
  $('subs').style.visibility = t >= tc ? 'hidden' : 'visible';
}
'''

MODO = "{ frio: [0.7, 380], giro: [0.78, 230], vex: [0.95, 60], registro: [0.42, 330], caja: [0.42, 330], asesor: [0.46, 450], cta: [0.85, -170] }"
armar(d, 'NUEVO · MYFINANCE', MODO, HTML, JS, CSS)
