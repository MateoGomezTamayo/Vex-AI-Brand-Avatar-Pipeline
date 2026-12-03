# Música propia del video de MyFinance, hecha en código (sin samples ni derechos de terceros): funk a 100 BPM en Mi menor dórico.
# Arranque en frío: reloj (tic-tac) y un pulso grave; con la quincena, un acorde brillante; en "¿y la plata?" la música se frena
# como un disco que se detiene y queda un silencio; con "MyFinance" entra el groove (bombo sincopado, redoblante con notas
# fantasma, hi-hat en semicorcheas, bajo funky, guitarra rítmica "chucka" y vientos). Pausa de batería en la pregunta final.
# Uso: python musica.py (después de generar la voz: lee tmp/datos.json). Escribe tmp/musica.wav.
import json, re, unicodedata, pathlib, wave
import numpy as np

SR = 44100
D = json.load(open(pathlib.Path(__file__).parent / 'tmp' / 'datos.json', encoding='utf-8'))
DUR = D['dur']; N = int(SR * DUR)
SEC = {s['id']: s for s in D['secciones']}
PAL = [p for g in D['grupos'] for p in g]
norm = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
def kw(sec, w, n=0):
    s = SEC[sec]; ps = [p for p in PAL if s['start'] - 0.05 <= p[0] < s['end'] and norm(p[2]).startswith(w)]
    return ps[n][0] if len(ps) > n else s['start']

L = np.zeros(N); R = np.zeros(N); rng = np.random.default_rng(23)
def add(sig, t0, gain=1.0, pan=0.0):
    i = int(t0 * SR)
    if i < 0 or i >= N: return
    sig = sig[: N - i]; L[i:i + len(sig)] += sig * gain * (1 - max(0, pan)); R[i:i + len(sig)] += sig * gain * (1 + min(0, pan))
nota = lambda m: 440 * 2 ** ((m - 69) / 12)
def env(n, a=0.002, d=0.2): t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def ruido(n): return rng.standard_normal(n)
hp = lambda x: np.diff(x, prepend=0)
def lp(x, k=8): return np.convolve(x, np.ones(k) / k, 'same')

def bombo(p=1.0):
    n = int(0.4 * SR); t = np.arange(n) / SR; f = 48 + 120 * np.exp(-t * 32)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.13 * p) * 1.1
def redo(g=1.0):
    n = int(0.22 * SR); t = np.arange(n) / SR
    return (hp(ruido(n)) * env(n, 0.001, 0.07) * 0.55 + np.sin(2 * np.pi * 190 * t) * env(n, 0.001, 0.05) * 0.4) * g
def hat(abierto=False):
    n = int((0.16 if abierto else 0.04) * SR); return hp(hp(ruido(n))) * env(n, 0.0005, 0.05 if abierto else 0.012) * 0.16
def tic(f=2600): n = int(0.05 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * f * t) * env(n, 0.0005, 0.008) * 0.5
def bajo(m, dur):
    n = int(dur * SR); t = np.arange(n) / SR; f = nota(m)
    x = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 14) + 0.25 * np.sign(np.sin(2 * np.pi * f * t)) * np.exp(-t * 30)
    return x * env(n, 0.002, 0.16) * 0.32
def ep(acorde, dur, g=1.0):  # piano eléctrico suave
    n = int(dur * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for m in acorde:
        f = nota(m); x += np.sin(2 * np.pi * f * t + 0.8 * np.sin(2 * np.pi * f * t) * np.exp(-t * 3)) * np.exp(-t * 1.6)
    return x * np.minimum(1, t / 0.005) * 0.05 * g
def chucka(acorde):  # guitarra rítmica apagada
    n = int(0.09 * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for m in acorde: x += np.sign(np.sin(2 * np.pi * nota(m + 12) * t)) * 0.3 + np.sin(2 * np.pi * nota(m + 12) * t)
    return hp(x) * env(n, 0.001, 0.025) * 0.05 + hp(ruido(n)) * env(n, 0.001, 0.01) * 0.04
def vientos(acorde, dur=0.32):  # sección de vientos sintetizada: dientes de sierra con ataque rápido y algo de vibrato
    n = int(dur * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for m in acorde:
        f = nota(m) * (1 + 0.004 * np.sin(2 * np.pi * 5.5 * t))
        ph = 2 * np.pi * np.cumsum(f) / SR
        x += sum(np.sin(k * ph) / k for k in range(1, 9))
    return lp(x, 3) * env(n, 0.012, dur * 0.55) * 0.07
def colchon(acorde, dur):
    n = int(dur * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for m in acorde:
        for det in (-0.1, 0.1): x += np.sin(2 * np.pi * nota(m + det) * t)
    return x * np.minimum(1, t / 0.5) * np.minimum(1, np.maximum(0, (dur - t) / 0.6)) * 0.035
def frenazo(dur=0.9):  # disco que se detiene: tono que cae de golpe
    n = int(dur * SR); t = np.arange(n) / SR; f = 420 * np.exp(-t * 4)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.5 + lp(ruido(n), 20) * 0.3) * np.exp(-t * 2.2) * 0.6
def golpe():
    n = int(1.2 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (40 + 70 * np.exp(-t * 10)) * t) * np.exp(-t / 0.4) * 0.9 + hp(ruido(n)) * np.exp(-t / 0.35) * 0.2

EM9, A13, CMAJ7, B7 = [52, 55, 59, 62, 66], [57, 61, 66, 67], [48, 52, 55, 59], [47, 51, 54, 57]
PROG = [EM9, A13, EM9, A13, CMAJ7, B7, EM9, A13]
RAIZ = [40, 45, 40, 45, 36, 35, 40, 45]   # Mi, La, Mi, La, Do, Si
# figura del bajo por compás (semicorcheas): (posición, semitonos sobre la raíz, duración)
FIG = [(0, 0, .2), (3, 12, .08), (4, 0, .12), (6, 10, .1), (8, 0, .2), (10, 7, .1), (11, 10, .08), (13, 12, .08), (14, 10, .1)]

BPM = 100; B = 60 / BPM; S16 = B / 4; COMP = 4 * B
quin, cinco, plata = kw('frio', 'quincena'), kw('frio', '5'), kw('frio', 'plata')
DROP = SEC['giro']['start'] - 0.05
QUIERES = kw('cta', 'quieres'); ESC = kw('cta', 'escribenos'); AHORRAR = kw('asesor', 'ahorrar')

# 1. Arranque en frío: reloj, pulso grave; acorde brillante con la quincena; se acelera el tic-tac con los gastos
t = 0.0; i = 0
while t < plata + 0.1:
    add(tic(2600 if i % 2 == 0 else 1900), t, 0.8 if t < quin + 0.6 else 1.0, 0.2 if i % 2 else -0.2)
    if i % 2 == 0: add(bajo(28, 0.3) * 0.6, t, 0.8)
    t += 0.5 if t < quin + 0.6 else 0.25; i += 1
add(vientos([64, 67, 71, 74], 0.6), quin, 1.4); add(ep([64, 67, 71, 74, 78], 1.2), quin, 1.6)
add(frenazo(), plata + 0.15, 1.0)
add(colchon([40, 47, 52], DROP - plata - 0.3), plata + 0.4, 1.2)

# 2. Groove desde "MyFinance"
add(golpe(), DROP, 0.9); add(vientos([64, 67, 71, 74, 78], 0.7), DROP, 1.5)
k = 0
while DROP + k * S16 < DUR - 1.0:
    t0 = DROP + k * S16; pos = k % 16; comp = (k // 16) % 8; pausa = QUIERES - 0.1 <= t0 < ESC
    ac, rz = PROG[comp], RAIZ[comp]
    if not pausa:
        if pos in (0, 7, 10): add(bombo(), t0, 1.0)
        if pos in (4, 12): add(redo(), t0, 0.9)
        if pos in (2, 9, 14) and rng.random() < 0.7: add(redo(0.22), t0, 1.0, 0.1)
        add(hat(pos == 14), t0, 0.9 if pos % 2 == 0 else 0.55, 0.3)
        for p, st, d in FIG:
            if p == pos: add(bajo(rz + st, d * B * 2.2), t0, 1.0)
        if pos in (4, 12): add(chucka(ac), t0, 1.0, -0.35)
        if pos in (6, 14): add(chucka(ac), t0, 0.6, -0.35)
    if pos == 0: add(ep(ac, COMP * 0.95, 0.9), t0, 1.0, 0.25)
    if pos == 0 and comp % 2 == 1 and not pausa: add(vientos([m + 12 for m in ac[:3]], 0.25), t0 + 3 * S16 * 2 + S16, 0.7, 0.2)
    k += 1

# 3. Acentos: vientos en cada cambio de escena, en el ahorro y el cierre; arpegio que sube en el asesor
for s in D['secciones'][3:]: add(vientos([64, 67, 71], 0.22), s['start'] - 0.06, 0.9); add(hat(True), s['start'] - 0.06, 1.0)
add(golpe(), AHORRAR, 0.6); add(vientos([66, 69, 73, 76], 0.5), AHORRAR, 1.3)
for j, m in enumerate([64, 67, 71, 74, 76, 79, 83, 86]): add(ep([m + 12], 0.35, 2.2), AHORRAR + 0.1 + j * S16, 0.8, -0.3 + j * 0.08)
add(golpe(), ESC, 0.7); add(vientos([64, 67, 71, 74, 78], 1.1), ESC, 1.5); add(colchon([40, 52, 55, 59, 62, 66], DUR - ESC), ESC, 1.5)

mix = np.stack([L, R], axis=1)
mix = np.tanh(mix * 1.3) / np.tanh(1.3)
fade = np.ones(N); fs = int((DUR - 1.0) * SR); fade[fs:] = np.linspace(1, 0, N - fs); mix *= fade[:, None]
mix /= max(1e-9, np.abs(mix).max()) / 0.89
with wave.open(str(pathlib.Path(__file__).parent / 'tmp' / 'musica.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('musica ok', round(DUR, 1), 's')
