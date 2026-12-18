"""Korekta zdjęć STN: jaśniej, cieplej, naturalnie. grade(img, s) – s: 1 = lekka, 2 = mocniejsza."""
import numpy as np
from PIL import Image

P = {4: dict(mid=0.54, mix=0.9, warm=(1.0, 1.0, 1.0), vib=0.22, shadow=0.10, sat=1.04),
     5: dict(mid=0.54, mix=0.9, warm=(1.012, 1.0, 0.988), vib=0.18, shadow=0.10, sat=1.0),
     3: dict(mid=0.54, mix=0.9, warm=(1.045, 1.01, 0.94), vib=0.30, shadow=0.10, sat=1.10),
     1: dict(mid=0.50, mix=0.65, warm=(1.025, 1.0, 0.965), vib=0.10, shadow=0.06),
     2: dict(mid=0.54, mix=0.9, warm=(1.045, 1.01, 0.94), vib=0.18, shadow=0.10)}

def grade(im, s=1):
    p = P[s]
    a = np.asarray(im.convert('RGB')).astype(np.float32) / 255
    lum = a @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    # rozciągnięcie zakresu (bez obcinania świateł)
    lo, hi = np.percentile(lum, 0.5), np.percentile(lum, 99.7)
    a = np.clip((a - lo) / max(hi - lo, 1e-3), 0, 1)
    lum = a @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    # rozjaśnienie półtonów: gamma tak, by mediana szła w stronę p['mid']
    med = float(np.median(lum))
    g = np.clip(np.log(p['mid']) / np.log(max(med, 1e-3)), 0.6, 1.0)
    g = 1 - (1 - g) * p['mix']
    a = a ** g
    # podniesienie cieni
    a = a + p['shadow'] * (1 - a) * (1 - a) ** 3
    # ocieplenie
    a = a * np.array(p['warm'], np.float32)
    # nasycenie (vibrance: mocniej dla mało nasyconych)
    m = a.mean(2, keepdims=True)
    sat = a.max(2, keepdims=True) - a.min(2, keepdims=True)
    a = m + (a - m) * (1 + p['vib'] * (1 - np.clip(sat * 2, 0, 1))) * p.get('sat', 1.0)
    return Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8))
