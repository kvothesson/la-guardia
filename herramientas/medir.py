"""Mide donde cambia cada anomalia respecto de la base y arma una hoja para revisar.
Uso: python herramientas/medir.py sala2   -> imprime las cajas y guarda _taller/hoja_<sala>.jpg"""
import sys, json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
RAIZ = Path(__file__).resolve().parent.parent
sala = sys.argv[1]
carpeta = RAIZ / "assets" / sala
base = np.asarray(Image.open(carpeta / "base.jpg").convert("RGB"), dtype=np.int16)
B = 12  # bloque en pixeles
nombres = sorted(p.stem for p in carpeta.glob("*.jpg") if p.stem != "base")
hoja = Image.new("RGB", (672 * 3, 378 * ((len(nombres) + 2) // 3)))
for k, n in enumerate(nombres):
    im = Image.open(carpeta / f"{n}.jpg").convert("RGB")
    d = np.abs(np.asarray(im, dtype=np.int16) - base).sum(axis=2)
    h, w = d.shape
    bl = d[: h // B * B, : w // B * B].reshape(h // B, B, w // B, B).mean(axis=(1, 3))
    m = bl > 22
    # un bloque cuenta solo si tiene un vecino tambien cambiado
    v = np.zeros_like(m)
    v[1:] |= m[:-1]; v[:-1] |= m[1:]; v[:, 1:] |= m[:, :-1]; v[:, :-1] |= m[:, 1:]
    m &= v
    ys, xs = np.nonzero(m)
    caja = [int(xs.min() * B), int(ys.min() * B), int((xs.max() + 1) * B), int((ys.max() + 1) * B)] if len(xs) else None
    print(json.dumps({"id": n, "caja": caja, "pct": round(100 * m.mean(), 2)}))
    mini = im.resize((672, 378), Image.LANCZOS)
    if caja:
        ImageDraw.Draw(mini).rectangle([c // 2 for c in caja], outline=(255, 60, 40), width=2)
    hoja.paste(mini, ((k % 3) * 672, (k // 3) * 378))
(RAIZ / "_taller").mkdir(exist_ok=True)
hoja.save(RAIZ / "_taller" / f"hoja_{sala}.jpg", quality=88)
