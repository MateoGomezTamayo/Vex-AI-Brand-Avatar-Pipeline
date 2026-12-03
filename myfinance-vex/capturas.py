# Uso: python capturas.py <ruta a finanzas-personales/public> <carpeta de salida>  (luego convertir a webp en img/)
"""Capturas de MyFinance con DATOS DE EJEMPLO (nada real) para el video de Vex.
Sirve public/ y responde /api/* con un perfil inventado; guarda PNG de 390 px a 2x en la carpeta de salida."""
import json, sys, threading, functools, http.server, random
from playwright.sync_api import sync_playwright

pub, out = sys.argv[1], sys.argv[2]
random.seed(4)
movs, n = [], 0
def mov(fecha, tipo, monto, cat, desc='', medio='Ahorros', ref=None):
    global n; n += 1
    movs.append({'id': f'm{n}', 'fecha': fecha, 'tipo': tipo, 'monto': monto, 'moneda': 'COP', 'categoria': cat, 'descripcion': desc, 'medio': medio, 'fuente': 'manual', 'ref': ref})
PAGOS = [('p1', 'Arriendo', 1100000, 5, 'Vivienda'), ('p2', 'Internet', 90000, 8, 'Servicios'), ('p3', 'Celular', 55000, 12, 'Servicios'), ('p4', 'Cuota tarjeta', 250000, 20, 'Deudas')]
for mes in ['2026-09', '2026-10', '2026-11', '2026-12']:
    ultimo = mes == '2026-12'
    mov(f'{mes}-01', 'ingreso', 3200000, 'Trabajo', 'Sueldo')
    if mes in ('2026-10', '2026-11'): mov(f'{mes}-15', 'ingreso', 450000, 'Freelance', 'Diseño de logo', 'Nequi')
    for pid, nom, monto, dia, cat in PAGOS:
        if not ultimo or dia <= 3: mov(f'{mes}-{dia:02d}', 'gasto', monto, cat, nom, ref=f'pago:{pid}:{mes}')
    dias = [2, 3] if ultimo else [3, 10, 17, 24]
    for d in dias: mov(f'{mes}-{d:02d}', 'gasto', random.choice([142000, 168000, 155000, 181000]), 'Mercado', 'Mercado de la semana')
    for d in ([1, 2, 3] if ultimo else range(2, 28, 3)): mov(f'{mes}-{d:02d}', 'gasto', random.choice([11500, 14000, 23000]), 'Transporte', 'Bus / taxi', 'Nequi')
    if not ultimo:
        for d in (6, 14, 22): mov(f'{mes}-{d:02d}', 'gasto', random.choice([38000, 52000, 46000]), 'Comida fuera', 'Almuerzo', 'Tarjeta')
        mov(f'{mes}-19', 'gasto', 70000, 'Entretenimiento', 'Cine y salida', 'Tarjeta')
        mov(f'{mes}-11', 'gasto', 45000, 'Suscripciones', 'Streaming y música', 'Tarjeta')
mov('2026-12-02', 'gasto', 32000, 'Comida fuera', 'Almuerzo', 'Nequi')
mov('2026-12-03', 'ingreso', 800000, 'Freelance', 'Recibiste una transferencia', 'Ahorros')
movs.sort(key=lambda m: m['fecha'], reverse=True)

DATA = {
    'movimientos': {'movimientos': movs},
    'ajustes': {
        'presupuestos': {'Vivienda': 1100000, 'Mercado': 650000, 'Transporte': 250000, 'Comida fuera': 180000, 'Servicios': 150000, 'Entretenimiento': 100000},
        'trm': 4000,
        'categorias': {'gasto': ['Vivienda', 'Servicios', 'Mercado', 'Comida fuera', 'Transporte', 'Salud', 'Suscripciones', 'Educación', 'Ropa y cuidado', 'Entretenimiento', 'Regalos', 'Deudas', 'Otros'],
                       'ingreso': ['Trabajo', 'Freelance', 'Ventas', 'Cobros', 'Reembolsos', 'Otros ingresos']},
        'perfil': {'fecha': '2026-12-01', 'ingresoMes': 3200000, 'ingresoFijo': True, 'fijos': {'Vivienda': 1100000, 'Servicios': 145000, 'Suscripciones': 45000},
                   'ahorros': 1800000, 'inversiones': 0, 'otrosActivos': 0, 'tarjetas': 1500000, 'prestamos': 0, 'otrasDeudas': 0,
                   'seguroSalud': True, 'pension': True, 'metaAhorroPct': 15, 'metaNombre': 'Fondo de emergencia', 'metaMonto': 4500000}},
    'planes': {
        'cuentas': [{'id': 'c1', 'tipo': 'banco', 'fecha': '2026-12-01', 'nombre': 'Ahorros', 'saldoInicial': 420000},
                    {'id': 'c2', 'tipo': 'billetera', 'fecha': '2026-12-01', 'nombre': 'Nequi', 'saldoInicial': 185000},
                    {'id': 'c3', 'tipo': 'efectivo', 'fecha': '2026-12-01', 'nombre': 'Efectivo', 'saldoInicial': 60000}],
        'pagos': [{'id': pid, 'nombre': nom, 'monto': monto, 'dia': dia, 'categoria': cat, 'cuenta': 'Ahorros', 'frecuencia': 'mensual', 'activo': True, 'desde': '2026-09-01'} for pid, nom, monto, dia, cat in PAGOS],
        'cartera': [{'id': 'k1', 'tipo': 'cobrar', 'persona': 'Andrés', 'concepto': 'Préstamo para el viaje', 'monto': 300000, 'fecha': '2026-10-10', 'vence': '2026-11-30', 'abonos': [{'id': 'a1', 'fecha': '2026-11-05', 'monto': 100000}]},
                    {'id': 'k2', 'tipo': 'cobrar', 'persona': 'Laura', 'concepto': 'Diseño de tarjetas', 'monto': 350000, 'fecha': '2026-11-20', 'vence': '2026-12-15', 'abonos': []},
                    {'id': 'k3', 'tipo': 'pagar', 'persona': 'Camila', 'concepto': 'Regalo de mamá (mitad)', 'monto': 120000, 'fecha': '2026-11-28', 'vence': '2026-12-10', 'abonos': []}],
        'traslados': []}
}

H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=pub)
H.log_message = lambda *a: None
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8795), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
def api(route):
    path = route.request.url.split('/api/')[1].split('?')[0]
    body = {'signedIn': True, 'configured': True} if path == 'sesion' else DATA.get(path, {})
    route.fulfill(status=200, content_type='application/json', body=json.dumps(body))

with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome')
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, color_scheme='light', service_workers='block')
    pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.route('**/api/**', api)
    pg.add_init_script("try{sessionStorage.setItem('fin-vista','resumen');localStorage.setItem('fin-asesor', JSON.stringify({diario: 1040000}))}catch(e){}")
    pg.goto('http://127.0.0.1:8795/'); pg.wait_for_timeout(600)
    pg.add_style_tag(content='#fab{visibility:hidden}')
    pg.screenshot(path=f'{out}/resumen.png', full_page=True)
    for v in ('pagos', 'caja', 'asesor'):
        pg.click(f'.tabs [data-v="{v}"]'); pg.wait_for_timeout(300)
        pg.screenshot(path=f'{out}/{v}.png', full_page=True)
    pg.click('.tabs [data-v="resumen"]'); pg.wait_for_timeout(200)
    pg.evaluate("document.getElementById('fab').click()"); pg.wait_for_timeout(300)
    pg.fill('#f-monto', '85.000')
    pg.click('#f-cats button:has-text("Mercado")')
    pg.fill('#f-desc', 'Mercado de la semana')
    pg.wait_for_timeout(200)
    pg.screenshot(path=f'{out}/nuevo.png')
    print('asesor:', pg.evaluate("document.querySelector('.as-hero__v') && document.querySelector('.as-hero__v').innerText"))
    print('errores:', errs)
    b.close()
srv.shutdown()
