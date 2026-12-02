# "Tu marca necesita una imagen": Vex presenta el servicio "Avatar de marca + 4 videos" de la carta.
# Un logo solo no habla → diseñamos un personaje con tus colores → voz, 4 videos verticales y plantilla → tú apruebas.
# La marca que aparece es inventada y lo dice ("MARCA DE EJEMPLO"); sin precios ni prueba social.
import sys, pathlib
d = pathlib.Path(__file__).parent; sys.path.insert(0, str(d.parent / 'comun'))
from base_html import armar

CSS = '''.esc { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; opacity: 0; pointer-events: none; }
#flash { position: absolute; inset: 0; background: #fff; opacity: 0; z-index: 50; pointer-events: none; }
#barra { position: absolute; top: 40px; left: 70px; right: 70px; display: flex; gap: 10px; z-index: 40; }
#barra i { flex: 1; height: 8px; border-radius: 8px; background: rgba(255,255,255,.18); overflow: hidden; }
#barra i b { display: block; height: 100%; width: 0; background: #3D9BFF; }
.slam { position: absolute; left: 0; right: 0; text-align: center; font-weight: 800; letter-spacing: -3px; line-height: 1; text-shadow: 0 16px 50px rgba(0,0,0,.55); opacity: 0; }
.slam b { color: #3D9BFF; }
.ej { position: absolute; font-size: 24px; font-weight: 700; letter-spacing: 3px; color: #8FB4DA; }
/* Logo plano del gancho */
.logo0 { position: absolute; left: 340px; top: 620px; width: 400px; height: 400px; border-radius: 40px; background: #E2E8F0; color: #64748B; display: grid; place-items: center; font-weight: 900; font-size: 64px; letter-spacing: 2px; box-shadow: 0 40px 90px -30px rgba(0,0,0,.8); opacity: 0; }
.qm { position: absolute; font-size: 90px; font-weight: 900; color: #8FB4DA; opacity: 0; }
/* Problema: el logo mudo */
.mudo { position: absolute; left: 70px; top: 470px; width: 380px; height: 380px; border-radius: 36px; background: #fff; color: #0B1B2E; display: grid; place-items: center; text-align: center; font-weight: 900; font-size: 52px; line-height: 1.05; box-shadow: 0 40px 90px -30px rgba(0,0,0,.8); opacity: 0; }
.mudo small { display: block; font-size: 24px; color: #64748B; letter-spacing: 3px; margin-top: 10px; }
.zz { position: absolute; left: 380px; top: 410px; font-size: 70px; font-weight: 900; color: #8FB4DA; opacity: 0; }
.chip { position: absolute; background: rgba(0,123,255,.22); border: 3px solid rgba(61,155,255,.75); color: #fff; font-weight: 800; font-size: 38px; border-radius: 999px; padding: 16px 30px; white-space: nowrap; opacity: 0; }
.chip.no { background: rgba(220,38,38,.18); border-color: rgba(252,165,165,.8); }
.chip.si { background: rgba(52,211,153,.18); border-color: rgba(110,231,183,.85); }
.titular { position: absolute; left: 70px; right: 70px; top: 250px; text-align: center; font-weight: 800; font-size: 60px; line-height: 1.1; opacity: 0; }
.titular b { color: #3D9BFF; }
/* Solución: el estudio de personaje */
.estudio { position: absolute; left: 70px; right: 70px; top: 250px; height: 760px; background: #fff; color: #0B1B2E; border-radius: 34px; box-shadow: 0 50px 100px -30px rgba(0,0,0,.75); overflow: hidden; opacity: 0; }
.estudio .hd { display: flex; align-items: center; justify-content: space-between; padding: 24px 34px; font-weight: 800; font-size: 32px; border-bottom: 2px solid #E3E9F1; }
.estudio .hd span { font-size: 22px; letter-spacing: 3px; color: #64748B; }
.lienzo { position: absolute; left: 34px; top: 100px; width: 520px; height: 620px; border-radius: 26px; background: repeating-linear-gradient(45deg, #F8FAFC 0 18px, #F1F5F9 18px 36px); }
.lienzo svg { position: absolute; left: 0; top: 0; }
.panel { position: absolute; left: 590px; top: 110px; right: 30px; }
.panel .k { font-size: 22px; font-weight: 800; letter-spacing: 3px; color: #64748B; margin: 6px 0 14px; }
.sw { display: inline-block; width: 74px; height: 74px; border-radius: 50%; margin: 0 10px 10px 0; border: 5px solid #fff; box-shadow: 0 0 0 3px #E3E9F1; opacity: 0; }
.estilos { display: flex; flex-direction: column; gap: 12px; }
.estilos div { border: 3px solid #E3E9F1; border-radius: 18px; padding: 14px 18px; font-weight: 800; font-size: 28px; opacity: 0; }
.nombre { position: absolute; left: 590px; right: 30px; bottom: 40px; white-space: normal; line-height: 1.2; font-weight: 800; font-size: 30px; color: #0B1B2E; opacity: 0; }
/* Incluye: voz, 4 videos, plantilla */
.voz { position: absolute; left: 70px; right: 70px; top: 250px; height: 190px; background: #fff; color: #0B1B2E; border-radius: 30px; padding: 22px 30px; box-shadow: 0 40px 90px -30px rgba(0,0,0,.75); opacity: 0; }
.voz .k { font-weight: 800; font-size: 32px; }
.onda { display: flex; align-items: center; gap: 9px; height: 100px; margin-top: 8px; }
.onda i { width: 16px; border-radius: 8px; background: #3D9BFF; height: 10px; }
.lic { position: absolute; right: 30px; top: 22px; font-size: 24px; font-weight: 800; color: #047857; background: #DCFCE7; border-radius: 999px; padding: 8px 18px; opacity: 0; }
.cel { position: absolute; left: 70px; top: 480px; width: 380px; height: 560px; border-radius: 50px; background: #0B1B2E; padding: 14px; box-shadow: 0 50px 100px -30px rgba(0,0,0,.85), 0 0 0 3px #1C3D63; opacity: 0; }
.cel .scr { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; width: 100%; height: 100%; border-radius: 38px; overflow: hidden; background: #13263D; padding: 10px; box-sizing: border-box; }
.vid { position: relative; border-radius: 18px; overflow: hidden; opacity: 0; }
.vid b { position: absolute; left: 12px; top: 8px; font-size: 44px; font-weight: 900; color: #fff; text-shadow: 0 4px 12px rgba(0,0,0,.5); }
.vid i { position: absolute; left: 50%; top: 52%; width: 70px; height: 70px; margin: -35px 0 0 -35px; border-radius: 50%; background: rgba(255,255,255,.9); }
.vid i::after { content: ''; position: absolute; left: 27px; top: 20px; border-left: 26px solid #0B1B2E; border-top: 15px solid transparent; border-bottom: 15px solid transparent; }
.vid s { position: absolute; left: 12px; right: 12px; bottom: 14px; height: 12px; border-radius: 6px; background: rgba(255,255,255,.85); text-decoration: none; }
.cuenta { position: absolute; left: 490px; top: 470px; font-weight: 900; font-size: 150px; letter-spacing: -4px; opacity: 0; }
.cuenta small { font-size: 36px; letter-spacing: 0; font-weight: 800; color: #BFE3FF; margin-left: 10px; }
.plant { position: absolute; left: 490px; top: 840px; width: 520px; height: 210px; opacity: 0; }
.plant div { position: absolute; left: 0; top: 0; width: 470px; height: 160px; border-radius: 24px; background: #fff; color: #0B1B2E; box-shadow: 0 30px 60px -20px rgba(0,0,0,.7); padding: 22px 26px; box-sizing: border-box; font-weight: 800; font-size: 30px; }
.plant div small { display: block; font-size: 24px; color: #64748B; font-weight: 600; margin-top: 6px; }
/* Control */
.sello { position: absolute; left: 140px; top: 640px; border: 12px solid #34D399; color: #34D399; border-radius: 24px; padding: 14px 40px; font-weight: 900; font-size: 96px; letter-spacing: 6px; opacity: 0; }
.guion { position: absolute; left: 70px; right: 70px; top: 520px; height: 300px; border-radius: 28px; background: #fff; padding: 30px; box-sizing: border-box; opacity: 0; }
.guion i { display: block; height: 20px; border-radius: 10px; background: #E3E9F1; margin-bottom: 22px; }
.guion .k { font-weight: 800; font-size: 28px; color: #64748B; letter-spacing: 3px; margin-bottom: 24px; }'''

VIDEOS = [('#3D9BFF', '#7C3AED'), ('#F97316', '#DB2777'), ('#10B981', '#0EA5E9'), ('#FBBF24', '#F97316')]
VID = ''.join(f'<div class="vid" id="v{i}" style="background:linear-gradient(160deg,{a},{b})"><b>{i + 1}</b><i></i><s></s></div>'
              for i, (a, b) in enumerate(VIDEOS))
SWATCH = ['#F97316', '#0F766E', '#FDE68A']

# El personaje: cabeza, ojos, sonrisa, cuerpo y gorra (aparece con "estilo"), dibujado en SVG.
PERSONAJE = '''<svg width="520" height="620" viewBox="0 0 520 620">
  <g id="pj">
    <path id="cu" d="M110 620 Q110 430 260 430 Q410 430 410 620 Z" fill="#CBD5E1"/>
    <circle id="ca" cx="260" cy="270" r="135" fill="#E2E8F0"/>
    <g id="ojos"><ellipse cx="212" cy="268" rx="17" ry="22" fill="#0B1B2E"/><ellipse cx="308" cy="268" rx="17" ry="22" fill="#0B1B2E"/></g>
    <path id="bo" d="M215 330 Q260 368 305 330" stroke="#0B1B2E" stroke-width="12" fill="none" stroke-linecap="round"/>
    <g id="go"><path d="M128 210 Q140 105 260 100 Q380 105 392 210 Z" fill="#0B1B2E"/><rect x="250" y="190" width="190" height="34" rx="17" fill="#0B1B2E"/><circle cx="260" cy="150" r="20" fill="#FDE68A"/></g>
  </g>
</svg>'''

HTML = f'''
<div id="barra">{''.join('<i><b></b></i>' for _ in range(7))}</div>
<div class="esc" id="c-hook">
  <div class="slam" id="qq" style="top:280px;font-size:118px">¿TU MARCA<br>TIENE <b>CARA</b>?</div>
  <div class="logo0" id="l0">TU LOGO</div>
  <div class="qm" id="q0" style="left:250px;top:560px">?</div>
  <div class="qm" id="q1" style="left:780px;top:640px">?</div>
  <div class="qm" id="q2" style="left:760px;top:960px">?</div>
</div>
<div class="esc" id="c-intro">
  <div class="slam" id="lg" style="top:330px;font-size:120px">Yo soy<br>la <b>cara</b><br>de esta marca</div>
</div>
<div class="esc" id="c-problema">
  <div class="titular" id="tt">La gente le compra a<br>quien <b>reconoce</b></div>
  <div class="mudo" id="md"><div>LOGO<small>SOLO</small></div></div>
  <div class="zz" id="zz">…</div>
  <div class="chip no" id="k0" style="left:500px;top:500px">✕ No habla</div>
  <div class="chip no" id="k1" style="left:500px;top:620px">✕ No explica</div>
  <div class="chip no" id="k2" style="left:500px;top:740px">✕ No saluda</div>
</div>
<div class="esc" id="c-solucion">
  <div class="estudio" id="es"><div class="hd">Estudio de personaje<span>MARCA DE EJEMPLO</span></div>
    <div class="lienzo">{PERSONAJE}</div>
    <div class="panel"><div class="k">TUS COLORES</div>{''.join(f'<span class="sw" id="s{i}" style="background:{c}"></span>' for i, c in enumerate(SWATCH))}
      <div class="k" style="margin-top:24px">TU ESTILO</div>
      <div class="estilos"><div id="y0">Cercano</div><div id="y1">Gorra de la marca</div><div id="y2">Sonrisa amable</div></div></div>
    <div class="nombre" id="nm">“Aurora”, de Café Aurora</div>
  </div>
</div>
<div class="esc" id="c-incluye">
  <div class="voz" id="vz"><div class="k">🎙 Voz del personaje</div><span class="lic" id="lc">Tu equipo o con licencia</span>
    <div class="onda" id="on">{''.join('<i></i>' for _ in range(40))}</div></div>
  <div class="cel" id="cl"><div class="scr">{VID}</div></div>
  <div class="cuenta" id="cn">0<small>videos</small></div>
  <div class="chip si" id="a0" style="left:490px;top:630px;font-size:32px">✓ Animaciones</div>
  <div class="chip si" id="a1" style="left:490px;top:720px;font-size:32px">✓ Subtítulos</div>
  <div class="plant" id="pl"><div style="transform:translate(30px,40px) rotate(3deg);opacity:.5"></div><div style="transform:translate(15px,20px) rotate(1.5deg);opacity:.75"></div>
    <div>Plantilla de videos<small>＋ Nuevo video con tu personaje</small></div></div>
</div>
<div class="esc" id="c-control">
  <div class="chip si" id="cc" style="left:70px;top:290px">🤖 Siempre dice que es un avatar de IA</div>
  <div class="guion" id="gu"><div class="k">GUION · VIDEO 1</div><i style="width:90%"></i><i style="width:75%"></i><i style="width:84%"></i><i style="width:52%"></i></div>
  <div class="sello" id="se">APROBADO</div>
</div>
<div class="cta" id="cta"><div class="btn">Ponle cara a tu marca</div><p>vextrumlabs.com</p></div>
<div id="flash"></div>
'''

JS = '''
const cl = x => Math.max(0, Math.min(1, x));
const back = x => { x = cl(x); const c1 = 1.9, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
const pop = (el, t0, t, extra = '', d = 0.42) => { el.style.opacity = cl((t - t0) / 0.12); el.style.transform = `${extra} scale(${t < t0 ? 0.3 : 0.3 + 0.7 * back((t - t0) / d)})`; };
const mezcla = (a, b, k) => { const p = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)); const x = p(a), y = p(b);
  return '#' + x.map((v, i) => Math.round(v + (y[i] - v) * cl(k)).toString(16).padStart(2, '0')).join(''); };
const SEC = DATOS.secciones;
const POS = { hook: [1.0, 0, -20], intro: [0.8, 0, 220], problema: [0.42, 330, 360], solucion: [0.42, 330, 380],
              incluye: [0.4, -340, 400], control: [0.5, 260, 300], cta: [0.82, 0, -170] };
function vexLugar(t) {
  let i = 0; while (i < SEC.length - 1 && t >= SEC[i + 1].start - 0.45) i++;
  const a = POS[SEC[Math.max(0, i - 1)].id], b = POS[SEC[i].id], k = i ? back((t - (SEC[i].start - 0.45)) / 0.6) : 1;
  let salto = i ? Math.sin(cl((t - (SEC[i].start - 0.45)) / 0.6) * Math.PI) * 70 : 0;
  (window.BRINCOS || []).forEach(h => { if (t >= h && t < h + 0.45) salto += Math.sin((t - h) / 0.45 * Math.PI) * 55; });
  const s = a[0] + (b[0] - a[0]) * k, x = a[1] + (b[1] - a[1]) * k, y = a[2] + (b[2] - a[2]) * k - salto;
  $('vex').setAttribute('transform', `translate(${540 + x} ${950 + y}) scale(${s}) translate(-540 -950)`);
}
let GOLPES = null;
function animar(t) {
  if (!GOLPES) GOLPES = { cortes: SEC.slice(1).map(s => s.start - 0.06), fuertes: [kw('intro', 'cara'), kw('problema', 'saluda'), kw('control', 'apruebas')] };
  if (!window.BRINCOS) window.BRINCOS = [kw('intro', 'cara'), kw('solucion', 'colores'), kw('incluye', 'cuatro'), kw('control', 'apruebas'), kw('cta', 'escribenos')];
  vexLugar(t);
  let fl = 0, z = 0, sx = 0, sy = 0;
  GOLPES.cortes.forEach(h => { if (t >= h) { const e = Math.exp(-(t - h) * 13); fl = Math.max(fl, 0.55 * e); z += 0.035 * Math.exp(-(t - h) * 8); } });
  GOLPES.fuertes.forEach(h => { if (t >= h) { const e = Math.exp(-(t - h) * 9); z += 0.03 * e; sx += Math.sin((t - h) * 80) * 12 * e; sy += Math.cos((t - h) * 67) * 9 * e; } });
  $('flash').style.opacity = fl;
  document.body.style.transform = `translate(${sx}px, ${sy}px) scale(${1 + z})`;
  [...$('barra').children].forEach((el, i) => { const s = SEC[i]; el.firstChild.style.width = (s ? cl((t - s.start) / (s.end - s.start)) * 100 : 0) + '%'; });

  // 1. Gancho: un logo gris sin vida, signos de pregunta alrededor; con "mira" el logo se voltea y se va
  const h0 = sec('hook').start, mira = kw('hook', 'mira');
  pop($('qq'), h0 + 0.05, t);
  const gira = cl((t - mira) / 0.45);
  pop($('l0'), h0 + 0.35, t, `rotateY(${gira * 90}deg) rotate(${Math.sin(t * 3) * 2}deg)`);
  [0, 1, 2].forEach(i => pop($('q' + i), h0 + 0.6 + i * 0.18, t, `rotate(${(i - 1) * 14 + Math.sin(t * 2.5 + i) * 8}deg) translateY(${Math.sin(t * 2 + i * 2) * 14}px)`));
  if (t > mira) { $('l0').style.opacity = 1 - gira; [0, 1, 2].forEach(i => $('q' + i).style.opacity = 1 - gira); }

  // 2. Presentación
  pop($('lg'), kw('intro', 'cara') - 0.25, t);

  // 3. Problema: el titular cae; el logo "solo" se queda callado y cada carencia aparece al nombrarla
  pop($('tt'), kw('problema', 'gente'), t);
  pop($('md'), kw('problema', 'logo'), t, `rotate(${Math.sin(t * 1.5) * 2}deg)`);
  $('zz').style.opacity = t > kw('problema', 'logo') + 0.4 ? 0.5 + 0.5 * Math.sin(t * 4) : 0;
  pop($('k0'), kw('problema', 'habla'), t, 'rotate(-2deg)'); pop($('k1'), kw('problema', 'explica'), t, 'rotate(2deg)');
  pop($('k2'), kw('problema', 'saluda'), t, 'rotate(-1deg)');

  // 4. Solución: el estudio entra; el personaje gris toma los colores de la marca, luego su estilo, y saluda
  const s0 = sec('solucion').start, es = cl((t - s0 + 0.2) / 0.5);
  $('es').style.opacity = es; $('es').style.transform = `translateY(${(1 - back(es)) * 300}px)`;
  const pj = kw('solucion', 'personaje'), co = kw('solucion', 'colores'), st = kw('solucion', 'estilo');
  const nace = cl((t - pj) / 0.5);
  $('pj').setAttribute('transform', `translate(260 620) scale(${0.6 + 0.4 * back(nace)}) translate(-260 -620)`);
  $('pj').style.opacity = 0.35 + 0.65 * cl((t - pj) / 0.2);
  [0, 1, 2].forEach(i => pop($('s' + i), co - 0.35 + i * 0.12, t, '', 0.35));
  const pinta = cl((t - co) / 0.6);
  $('ca').setAttribute('fill', mezcla('#E2E8F0', '#FDBA74', pinta)); $('cu').setAttribute('fill', mezcla('#CBD5E1', '#0F766E', pinta));
  [0, 1, 2].forEach(i => pop($('y' + i), st + i * 0.2, t, '', 0.35));
  const gorra = cl((t - st) / 0.45); $('go').style.opacity = gorra;
  $('go').setAttribute('transform', `translate(0 ${(1 - back(gorra)) * -160})`);
  const pest = (t % 3.2) > 3.05 ? 0.15 : 1; $('ojos').setAttribute('transform', `translate(0 ${268 * (1 - pest)}) scale(1 ${pest})`);
  pop($('nm'), st + 0.7, t, '', 0.35);

  // 5. Incluye: la onda de voz se mueve, los cuatro videos se encienden uno a uno, chips y plantilla
  const v0 = sec('incluye').start, vz = kw('incluye', 'voz');
  pop($('vz'), vz - 0.2, t, '', 0.4);
  const habla = t > vz && t < kw('incluye', 'cuatro') - 0.3;
  [...$('on').children].forEach((el, i) => { const a = habla ? 0.25 + 0.75 * Math.abs(Math.sin(t * 9 + i * 0.7) * Math.sin(t * 3.3 + i * 0.31)) : 0.1; el.style.height = (10 + a * 90) + 'px'; });
  pop($('lc'), kw('incluye', 'licencia'), t, '', 0.35);
  const c4 = kw('incluye', 'cuatro'), ce = cl((t - c4 + 0.35) / 0.45);
  $('cl').style.opacity = ce; $('cl').style.transform = `translateY(${(1 - back(ce)) * 400}px)`;
  let n = 0; [0, 1, 2, 3].forEach(i => { const k = c4 + i * 0.22; pop($('v' + i), k, t, '', 0.35); if (t >= k) n = i + 1; });
  pop($('cn'), c4, t, '', 0.35); $('cn').firstChild.textContent = n;
  pop($('a0'), kw('incluye', 'animaciones'), t, 'rotate(-2deg)'); pop($('a1'), kw('incluye', 'subtitulos'), t, 'rotate(2deg)');
  const pl = kw('incluye', 'plantilla'); pop($('pl'), pl, t, `rotate(${(1 - cl((t - pl) / 0.5)) * -8}deg)`);

  // 6. Control: la etiqueta de IA, el guion y el sello de "aprobado" que cae de golpe
  pop($('cc'), kw('control', 'siempre'), t);
  pop($('gu'), kw('control', 'guion') - 0.6, t, '', 0.4);
  const ap = kw('control', 'apruebas'), se = cl((t - ap) / 0.3);
  $('se').style.opacity = se; $('se').style.transform = `rotate(-9deg) scale(${2.2 - 1.2 * se})`;

  // 7. Cierre
  const tc = kw('cta', 'escribenos'); $('cta').style.opacity = ease((t - tc) / 0.4); $('cta').style.transform = `scale(${0.8 + 0.2 * back((t - tc) / 0.45)})`;
  $('subs').style.visibility = t >= tc ? 'hidden' : 'visible';
}
'''

MODO = "{ hook: [1.0, -20], intro: [0.8, 220], problema: [0.42, 360], solucion: [0.42, 380], incluye: [0.4, 400], control: [0.5, 300], cta: [0.82, -170] }"
armar(d, 'IDEA · TU MARCA CON CARA', MODO, HTML, JS, CSS)
