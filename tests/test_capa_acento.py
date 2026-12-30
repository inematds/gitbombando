"""a capa aproximada não pode mostrar o acento da manchete duas vezes (til do "NÃO", 29/12/2026)"""
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from nucleo import pecas  # noqa: E402

with tempfile.TemporaryDirectory() as t:
    im = Image.new("RGB", (pecas.W, pecas.H), (12, 12, 16)); d = ImageDraw.Draw(im)
    for y in (271, 401, 531):
        d.rectangle((96, y, 983, y + 110), fill="white")      # três linhas largas de manchete
    d.rectangle((190, 245, 250, 262), fill=(250, 204, 21))     # o til, fora da caixa de manchete()
    p = Path(t) / "abertura-desce.png"; im.save(p)
    for q in pecas.batidas(p):
        a = np.asarray(Image.open(q).convert("RGB")).astype(int)
        col = a[:330, 220, 0] > 60
        blocos = int((np.diff(col.astype(int)) == 1).sum())
        assert blocos == 2, f"{q.name}: esperava o til e a letra, achei {blocos} pedaços"
print("ok: acento uma vez só")
