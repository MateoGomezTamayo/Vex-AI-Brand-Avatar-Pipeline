# Efectos de sonido del video de MyFinance, sincronizados con las mismas palabras clave que armar_html.py, y mezcla final.
# Uso: sfx.py <video_sin_efectos.mp4> <salida.mp4>. Sonidos sintetizados aquí (sin archivos ni licencias).
import sys, json, re, unicodedata, subprocess, wave, pathlib, numpy as np
d = pathlib.Path(__file__).parent; sys.path.insert(0, str(d.parent / 'comun'))
from rutas import FF
SR = 48000
D = json.load(open(d / 'tmp' / 'datos.json', encoding='utf-8'))
PAL = [p for g in D['grupos'] for p in g]
SEC = {s['id']: s for s in D['secciones']}
norm = lambda x: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', x.lower()).encode('ascii', 'ignore').decode())
def kw(sid, w, n=0):
    s = SEC[sid]; ps = [p for p in PAL if s['start'] - 0.05 <= p[0] < s['end'] and norm(p[2]).startswith(w)]
    return ps[n][0] if len(ps) > n else s['start']

t = np.arange(int(SR * 1.5)) / SR
env = lambda dur, k: np.exp(-t[:int(SR * dur)] * k)
def tono(f, dur, k, f2=None):
    tt = t[:int(SR * dur)]; ff = f if f2 is None else np.linspace(f, f2, len(tt))
    return np.sin(2 * np.pi * np.cumsum(ff) / SR) * env(dur, k)
rng = np.random.default_rng(5)
ruido = lambda dur: rng.normal(0, 1, int(SR * dur))
SONIDO = {
    'pop': 0.45 * tono(520, 0.09, 45, 1150),
    'tic': 0.35 * tono(2200, 0.03, 160),
    'ding': 0.35 * (tono(1318, 0.9, 5) + 0.6 * tono(1976, 0.9, 6)),
    'caja': 0.34 * np.concatenate([tono(2637, 0.1, 25), tono(3520, 0.55, 7) + 0.5 * tono(4186, 0.55, 8)]),
    'papel': 0.22 * np.convolve(ruido(0.22), np.ones(6) / 6, 'same') * np.sin(np.linspace(0, np.pi, int(SR * 0.22))),
    'whoosh': 0.3 * np.convolve(ruido(0.4), np.ones(30) / 30, 'same') * np.sin(np.linspace(0, np.pi, int(SR * 0.4))) * 3,
    'boing': 0.3 * tono(180, 0.5, 6, 520),
    'giro': 0.25 * tono(300, 0.7, 2, 1500),
    'moneda': 0.25 * (tono(2093, 0.35, 12) + 0.7 * tono(3136, 0.35, 14)),
    'alarma': 0.18 * np.concatenate([tono(1760, 0.08, 4), np.zeros(int(SR * 0.04)), tono(1760, 0.08, 4), np.zeros(int(SR * 0.04)), tono(1760, 0.08, 4)]),
}

quin, cinco, plata = kw('frio', 'quincena'), kw('frio', '5'), kw('frio', 'plata')
ev = [('caja', quin + 0.05)]
r0, r1 = quin + 0.75, cinco - 0.05
ev += [('papel', r0 + (r1 - r0) * i / 8) for i in range(8)]
ev += [('whoosh', cinco - 0.1), ('boing', plata + 0.3)]
ev += [('giro', SEC['giro']['start'] - 0.45), ('pop', kw('giro', 'myfinance'))]
ev += [('pop', kw('vex', 'soy')), ('pop', kw('vex', 'avatar')), ('whoosh', kw('vex', 'rapidito'))]
for s in list(SEC)[3:]: ev.append(('whoosh', SEC[s]['start'] - 0.25))
toq = kw('registro', 'toques'); ev += [('tic', toq - 0.35), ('tic', toq + 0.15), ('pop', kw('registro', 'gasto'))]
ev += [('ding', kw('registro', 'consignan')), ('pop', kw('registro', 'solo') + 0.1)]
ev += [('pop', kw('caja', 'mover')), ('pop', kw('caja', 'pagos')), ('alarma', kw('caja', 'pasen') - 0.25), ('pop', kw('caja', 'debe'))]
ah = kw('asesor', 'ahorrar'); ev += [('caja', ah), ('pop', kw('asesor', 'tarjeta')), ('pop', kw('asesor', 'fondo'))]
ev += [('moneda', ah + i * 0.4 + 0.6) for i in range(12) if ah + i * 0.4 + 0.6 < SEC['cta']['start'] - 0.3]
ev.append(('ding', kw('cta', 'escribenos')))

dur = D['dur']; pista = np.zeros(int(SR * (dur + 1.5)))
for nombre, at in ev:
    s = SONIDO[nombre]; a = int(max(0, at) * SR); pista[a:a + len(s)] += s[:len(pista) - a]
pista = np.clip(pista, -1, 1)
wav = d / 'tmp' / 'sfx.wav'
with wave.open(str(wav), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((pista * 32767).astype(np.int16).tobytes())
subprocess.run([FF, '-v', 'error', '-y', '-i', sys.argv[1], '-i', str(wav), '-filter_complex',
                '[1:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=0.55[s];[0:a][s]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]',
                '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', sys.argv[2]], check=True)
print(len(ev), 'efectos ·', sys.argv[2])
