# -*- coding: utf-8 -*-
"""test_reuso_sublingual.py — §33 (24-10): el sublingual 3D queda exento de broll_reuso_founder, igual que pitido/.
Fixture sintético (banco falso en tmp). Uso: python scripts/verificar/test_reuso_sublingual.py (exit 0 = pasa)."""
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "banco"))
import broll_reuso_founder as b  # noqa: E402

tmp = Path(tempfile.mkdtemp(prefix="test_sublingual_"))
for rel in ("sublingual/3d/gota_a.mp4", "sublingual/gota_b.mp4", "pitido/p1.mp4", "oido/o1.mp4"):
    f = tmp / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_bytes(b"x")
b.BANCO = tmp
fallas = []


def chk(n, ok):
    print(("PASA " if ok else "FALLA"), n)
    if not ok:
        fallas.append(n)


sub = b.sublinguales()
chk("sublingual (incl. subcarpeta 3d) exento", sub == {"gota_a", "gota_b"})
pit = b.pitidos()
chk("pitidos() = pitido + sublingual", pit == {"p1", "gota_a", "gota_b"})
chk("clip de oido NO exento", "o1" not in pit)
sys.exit(1 if fallas else 0)
