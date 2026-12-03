# MyFinance explicado por Vex (mismo formato dinámico que letsprint-vex): Vex cambia de lugar en cada escena, cortes con
# destello y golpe de zoom, y capturas de la app dentro de un celular. Las capturas usan DATOS DE EJEMPLO, nunca los de Mateo.
import sys, pathlib
d = pathlib.Path(__file__).parent; sys.path.insert(0, str(d.parent / 'comun'))
from base_html import armar

VERDE, VERDE2 = '#15803D', '#4ADE80'
CSS = f'''.esc {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; opacity: 0; pointer-events: none; }}
#flash {{ position: absolute; inset: 0; background: #fff; opacity: 0; z-index: 50; pointer-events: none; }}
#barra {{ position: absolute; top: 40px; left: 70px; right: 70px; display: flex; gap: 10px; z-index: 40; }}
#barra i {{ flex: 1; height: 8px; border-radius: 8px; background: rgba(255,255,255,.18); overflow: hidden; }}
#barra i b {{ display: block; height: 100%; width: 0; background: {VERDE2}; }}
.slam {{ position: absolute; left: 0; right: 0; text-align: center; font-weight: 800; letter-spacing: -3px; line-height: 1; text-shadow: 0 16px 50px rgba(0,0,0,.55); opacity: 0; }}
.ficha {{ position: absolute; background: #fff; color: #0B1B2E; font-weight: 800; font-size: 34px; border-radius: 22px; padding: 18px 26px; box-shadow: 0 30px 60px -20px rgba(0,0,0,.7); white-space: nowrap; opacity: 0; font-variant-numeric: tabular-nums; }}
.ficha s {{ text-decoration: none; display: inline-block; font-size: 24px; color: #fff; border-radius: 10px; padding: 4px 12px; margin-right: 14px; vertical-align: 4px; }}
.in {{ background: #2563C9; }} .out {{ background: #D9731A; }}
.logo {{ font-weight: 800; font-size: 160px; letter-spacing: -6px; }}
.logo b {{ color: {VERDE2}; font-weight: 800; }}
.phone {{ position: absolute; border-radius: 70px; background: #0B1B2E; padding: 16px; box-shadow: 0 60px 120px -30px rgba(0,0,0,.85), 0 0 0 3px #1F5A3A; }}
.phone .scr {{ position: relative; width: 100%; height: 100%; border-radius: 56px; overflow: hidden; background: #F3F7F4; }}
.phone .scr img {{ position: absolute; left: 0; top: 0; width: 100%; }}
.chip {{ position: absolute; left: 70px; background: rgba(74,222,128,.18); border: 3px solid rgba(74,222,128,.8); color: #fff; font-weight: 800; font-size: 32px; border-radius: 999px; padding: 14px 28px; white-space: nowrap; opacity: 0; }}
.alerta {{ position: absolute; left: 70px; right: 70px; top: 230px; background: #fff; color: #0B1B2E; border-radius: 34px; padding: 26px 34px; display: flex; align-items: center; gap: 24px; box-shadow: 0 50px 100px -30px rgba(0,0,0,.8); opacity: 0; z-index: 5; }}
.alerta .ic {{ width: 84px; height: 84px; flex: none; border-radius: 22px; background: #DCE8FB; color: #2563C9; display: grid; place-items: center; font-size: 50px; font-weight: 800; }}
.alerta small {{ display: block; font-size: 26px; color: #4A5B70; font-weight: 600; }}
.alerta b {{ display: block; font-size: 38px; }}
.alerta .m {{ margin-left: auto; font-weight: 800; font-size: 44px; color: #2563C9; white-space: nowrap; }}
.ok {{ position: absolute; left: 70px; top: 410px; background: {VERDE}; color: #fff; font-weight: 800; font-size: 34px; border-radius: 999px; padding: 16px 30px; box-shadow: 0 20px 40px rgba(21,128,61,.5); opacity: 0; z-index: 6; }}
.cont {{ position: absolute; left: 70px; right: 70px; top: 320px; font-weight: 800; font-size: 150px; line-height: .9; letter-spacing: -6px; white-space: nowrap; font-variant-numeric: tabular-nums; color: {VERDE2}; }}
.cont small {{ font-size: 60px; letter-spacing: 0; color: #B9E8C9; margin-left: 12px; }}
.cont-k {{ position: absolute; left: 76px; top: 255px; font-size: 40px; font-weight: 700; color: #C9DCEB; opacity: 0; }}
.fac {{ position: absolute; left: 70px; right: 70px; height: 78px; display: flex; align-items: center; gap: 24px; font-size: 36px; font-weight: 700; opacity: 0; }}
.fac .nm {{ width: 260px; color: #DCE8F5; }}
.fac .br {{ flex: 1; height: 26px; border-radius: 26px; background: rgba(255,255,255,.12); overflow: hidden; }}
.fac .br b {{ display: block; height: 100%; width: 0; border-radius: 26px; }}
.fac .pt {{ width: 120px; text-align: right; font-weight: 800; }}
.paso {{ position: absolute; left: 70px; right: 70px; background: #fff; color: #0B1B2E; border-radius: 30px; padding: 26px 32px; display: flex; align-items: center; gap: 26px; box-shadow: 0 40px 80px -24px rgba(0,0,0,.75); opacity: 0; }}
.paso i {{ font-style: normal; width: 70px; height: 70px; flex: none; border-radius: 50%; display: grid; place-items: center; font-weight: 800; font-size: 38px; color: #fff; background: {VERDE}; }}
.paso b {{ display: block; font-size: 40px; }} .paso small {{ display: block; font-size: 28px; color: #4A5B70; font-weight: 600; margin-top: 4px; }}
.cand {{ position: absolute; left: 50%; top: 520px; width: 260px; height: 260px; margin-left: -130px; border-radius: 70px; background: #fff; display: grid; place-items: center; box-shadow: 0 40px 90px -20px rgba(0,0,0,.8); opacity: 0; }}
.toque {{ position: absolute; width: 110px; height: 110px; border-radius: 50%; border: 8px solid #fff; background: rgba(74,222,128,.35); opacity: 0; z-index: 7; }}'''

FICHAS_D = [('in', 'Sueldo', '+3,2 M'), ('out', 'Arriendo', '−1,1 M'), ('out', 'Mercado', '−168 mil'), ('out', 'Tarjeta', '−250 mil'),
            ('in', 'Freelance', '+800 mil'), ('out', 'Internet', '−90 mil'), ('out', 'Almuerzo', '−32 mil'), ('out', 'Taxi', '−23 mil')]
FICHAS = ''.join(f'<div class="ficha" id="f{i}"><s class="{c}">{n}</s>{m}</div>' for i, (c, n, m) in enumerate(FICHAS_D))
BARRAS = [('Fijos', 44, '#D9731A'), ('Día a día', 30, '#E9B98C'), ('Para ahorrar', 26, VERDE2)]
FACS = ''.join(f'<div class="fac" id="fa{i}" style="top:{520 + i * 88}px"><span class="nm">{n}</span><span class="br"><b id="fb{i}" style="background:{c}"></b></span><span class="pt" style="color:{c}">{p}%</span></div>' for i, (n, p, c) in enumerate(BARRAS))
CAND = '<svg viewBox="0 0 24 24" width="150" height="150" fill="none" stroke="#15803D" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>'

HTML = f'''
<div id="barra">{''.join('<i><b></b></i>' for _ in range(7))}</div>
<div class="esc" id="c-hook">
  <div class="slam" id="qq" style="top:290px;font-size:104px">¿CUÁNTO PUEDES<br>AHORRAR?</div>
  {FICHAS}
</div>
<div class="esc" id="c-intro">
  <div class="slam logo" id="lg" style="top:330px">My<b>Finance</b></div>
  <div class="slam" id="lgs" style="top:530px;font-size:46px;letter-spacing:1px;color:#B9E8C9;font-weight:700">Tus finanzas personales, en orden</div>
</div>
<div class="esc" id="c-registro">
  <div class="phone" id="ph1" style="left:430px;top:330px;width:580px;height:1130px"><div class="scr"><img id="i1" src="img/nuevo.webp" alt=""></div></div>
  <div class="toque" id="tq1" style="left:742px;top:697px"></div>
  <div class="toque" id="tq2" style="left:843px;top:1382px"></div>
  <div class="chip" id="r0" style="top:600px">Dos toques</div>
  <div class="alerta" id="al"><div class="ic">↑</div><div><small>Alerta del banco · ahora</small><b>Recibiste una transferencia</b></div><div class="m">+ $ 800.000</div></div>
  <div class="ok" id="ok">✓ Ingreso registrado solo</div>
</div>
<div class="esc" id="c-caja">
  <div class="chip" id="k0" style="top:420px">Para mover hoy</div>
  <div class="chip" id="k1" style="top:540px">Cuenta por cuenta</div>
  <div class="chip" id="k2" style="top:660px">Pagos que vienen</div>
  <div class="chip" id="k3" style="top:780px">Me deben · Debo</div>
  <div class="phone" id="ph2" style="left:430px;top:290px;width:580px;height:1210px"><div class="scr">
    <img id="i2" src="img/resumen.webp" alt=""><img id="i3" src="img/caja.webp" alt="" style="transform:translateX(100%)">
  </div></div>
</div>
<div class="esc" id="c-asesor">
  <div class="cont-k" id="ck">El asesor: puedes ahorrar</div>
  <div class="cont"><span id="num">$ 0</span><small>/mes</small></div>
  {FACS}
  <div class="paso" id="s0" style="top:820px"><i>1</i><div><b>Tarjeta en cero</b><small>Febrero de 2027</small></div></div>
  <div class="paso" id="s1" style="top:975px"><i>2</i><div><b>Fondo de emergencia</b><small>Mayo de 2027</small></div></div>
  <div class="slam" id="ej" style="top:1150px;left:70px;right:auto;font-size:28px;letter-spacing:2px;color:#8FB4DA;font-weight:700;text-align:left">DATOS DE EJEMPLO</div>
</div>
<div class="esc" id="c-control">
  <div class="slam" id="td" style="top:290px;font-size:150px">SOLO TÚ</div>
  <div class="cand" id="cd">{CAND}</div>
  <div class="slam" id="ns" style="top:840px;font-size:46px;letter-spacing:1px;color:#B9E8C9;font-weight:700">Nadie más ve tus datos</div>
</div>
<div class="cta" id="cta"><div class="btn" style="background:{VERDE};box-shadow:0 20px 50px rgba(21,128,61,.5)">Una app así, para ti</div><p>vextrumlabs.com</p></div>
<div id="flash"></div>
'''

JS = '''
const cl = x => Math.max(0, Math.min(1, x));
const back = x => { x = cl(x); const c1 = 1.9, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
const pop = (el, t0, t, extra = '', d = 0.42) => { el.style.opacity = cl((t - t0) / 0.12); el.style.transform = `${extra} scale(${t < t0 ? 0.3 : 0.3 + 0.7 * back((t - t0) / d)})`; };
const toque = (el, t0, t) => { const k = cl((t - t0) / 0.5); el.style.opacity = Math.sin(k * Math.PI); el.style.transform = `scale(${0.6 + k * 0.6})`; };
const SEC = DATOS.secciones;
const POS = { hook: [1.0, 0, -20], intro: [0.78, 0, 170], registro: [0.42, -330, 330], caja: [0.42, -330, 330],
              asesor: [0.42, 330, 470], control: [0.55, 0, 330], cta: [0.82, 0, -170] };
function vexLugar(t) {
  let i = 0; while (i < SEC.length - 1 && t >= SEC[i + 1].start - 0.45) i++;
  const a = POS[SEC[Math.max(0, i - 1)].id], b = POS[SEC[i].id], k = i ? back((t - (SEC[i].start - 0.45)) / 0.6) : 1;
  const salto = i ? Math.sin(cl((t - (SEC[i].start - 0.45)) / 0.6) * Math.PI) * 70 : 0;
  const s = a[0] + (b[0] - a[0]) * k, x = a[1] + (b[1] - a[1]) * k, y = a[2] + (b[2] - a[2]) * k - salto;
  $('vex').setAttribute('transform', `translate(${540 + x} ${950 + y}) scale(${s}) translate(-540 -950)`);
}
const COP = n => '$ ' + Math.round(n).toLocaleString('es-CO');
let G = null;
function animar(t) {
  if (!G) G = { cortes: SEC.slice(1).map(s => s.start - 0.06), fuertes: [kw('intro', ['myfinance', 'my', 'presento']), kw('asesor', 'ahorrar'), kw('control', 'solo')] };
  vexLugar(t);
  let fl = 0, z = 0, sx = 0, sy = 0;
  G.cortes.forEach(h => { if (t >= h) { const e = Math.exp(-(t - h) * 13); fl = Math.max(fl, 0.55 * e); z += 0.035 * Math.exp(-(t - h) * 8); } });
  G.fuertes.forEach(h => { if (t >= h) { const e = Math.exp(-(t - h) * 9); z += 0.03 * e; sx += Math.sin((t - h) * 80) * 12 * e; sy += Math.cos((t - h) * 67) * 9 * e; } });
  $('flash').style.opacity = fl;
  document.body.style.transform = `translate(${sx}px, ${sy}px) scale(${1 + z})`;
  [...$('barra').children].forEach((el, i) => { const s = SEC[i]; el.firstChild.style.width = (s ? cl((t - s.start) / (s.end - s.start)) * 100 : 0) + '%'; });

  // 1. Gancho: ingresos y gastos sueltos flotando; con "mira" se los traga el centro
  const h0 = sec('hook').start, mira = kw('hook', 'mira');
  pop($('qq'), h0 + 0.05, t);
  const base = [[90, 640, -9], [600, 600, 7], [60, 930, 5], [640, 900, -6], [100, 1220, -4], [620, 1200, 8], [80, 1440, 6], [640, 1460, -7]];
  base.forEach(([bx, by, r], i) => {
    const el = $('f' + i), t0 = h0 + 0.25 + i * 0.13, g = cl((t - mira) / 0.45), gg = g * g;
    const x = bx + Math.sin(t * 1.7 + i) * 26, y = by + Math.cos(t * 1.3 + i * 2) * 22;
    el.style.left = (x + (420 - x) * gg) + 'px'; el.style.top = (y + (900 - y) * gg) + 'px';
    pop(el, t0, t, `rotate(${r + Math.sin(t * 2 + i) * 6 + gg * 180}deg)`);
    if (t > mira) el.style.opacity = 1 - gg;
  });
  if (t > mira) $('qq').style.opacity = 1 - cl((t - mira) / 0.3);

  // 2. Presentación
  const lg = sec('intro').start + 0.3; pop($('lg'), lg, t); pop($('lgs'), lg + 0.35, t);

  // 3. Registro: el celular con el formulario, dos toques; luego cae la alerta del banco y queda registrada sola
  const g0 = sec('registro').start, ph = cl((t - g0 + 0.2) / 0.55);
  $('ph1').style.transform = `translateX(${(1 - back(ph)) * 600}px) rotate(${(1 - ph) * 14}deg)`;
  const dos = kw('registro', 'toques'); pop($('r0'), kw('registro', 'gasto'), t, 'rotate(-3deg)');
  toque($('tq1'), dos - 0.35, t); toque($('tq2'), dos + 0.15, t);
  const ing = kw('registro', 'ingresos'), al = cl((t - ing) / 0.5);
  $('al').style.opacity = cl((t - ing) / 0.15); $('al').style.transform = `translateY(${(1 - back(al)) * -260}px)`;
  pop($('ok'), kw('registro', 'banco') + 0.2, t, 'rotate(-2deg)');

  // 4. Caja: resumen arriba (caja y pagos) y luego la cartera
  const c0 = sec('caja').start, p2 = cl((t - c0 + 0.2) / 0.55);
  $('ph2').style.transform = `translateX(${(1 - back(p2)) * 600}px) rotate(${(1 - p2) * 14}deg)`;
  const deb = kw('caja', 'debe'), sw = cl((t - deb + 0.15) / 0.3);
  $('i2').style.transform = `translateX(${-sw * 100}%)`; $('i3').style.transform = `translateX(${(1 - sw) * 100}%) translateY(${-cl((t - deb - 0.4) / 2.2) * 40}%)`;
  pop($('k0'), c0 + 0.25, t, 'rotate(-2deg)'); pop($('k1'), kw('caja', 'cuenta'), t, 'rotate(2deg)'); pop($('k2'), kw('caja', 'pagos'), t, 'rotate(-2deg)'); pop($('k3'), deb, t, 'rotate(2deg)');

  // 5. Asesor: el contador sube a $920.000 y se llena la barra; caen los pasos del plan
  const a0 = sec('asesor').start, ah = kw('asesor', 'ahorrar');
  pop($('ck'), a0 + 0.1, t);
  $('num').textContent = COP(920000 * ease((t - (a0 + 0.2)) / Math.max(0.6, ah - a0)));
  [a0 + 0.3, a0 + 0.6, ah].forEach((p, i) => { pop($('fa' + i), p, t, `translateX(${(1 - cl((t - p) / 0.3)) * -200}px)`, 0.3); $('fb' + i).style.width = (cl((t - p) / 0.5) * [44, 30, 26][i] / 44 * 100) + '%'; });
  pop($('s0'), kw('asesor', 'tarjeta'), t, `translateX(${(1 - cl((t - kw('asesor', 'tarjeta')) / 0.3)) * 300}px)`);
  pop($('s1'), kw('asesor', 'fondo'), t, `translateX(${(1 - cl((t - kw('asesor', 'fondo')) / 0.3)) * 300}px)`);
  pop($('ej'), a0 + 0.4, t);

  // 6. Privada
  const so = kw('control', 'solo'); pop($('td'), so, t); pop($('cd'), sec('control').start + 0.1, t, 'rotate(-4deg)'); pop($('ns'), kw('control', 'nadie'), t);

  // 7. Cierre
  const tc = kw('cta', 'escribenos'); $('cta').style.opacity = ease((t - tc) / 0.4); $('cta').style.transform = `scale(${0.8 + 0.2 * back((t - tc) / 0.45)})`;
  $('subs').style.visibility = t >= tc ? 'hidden' : 'visible';
}
'''

MODO = "{ hook: [1.0, -20], intro: [0.78, 170], registro: [0.42, 330], caja: [0.42, 330], asesor: [0.42, 470], control: [0.55, 330], cta: [0.82, -170] }"
armar(d, 'NUEVO · MYFINANCE', MODO, HTML, JS, CSS)
