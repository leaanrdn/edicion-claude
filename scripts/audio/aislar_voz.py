"""Aislar la voz de un video/audio — SÓLO los 3 motores aprobados por Leandro (30-09, muestras LEJO F1).

Corre en el venv `.venv-voz` (NO en el Python 3.12 del proyecto: audio-separator trae su onnxruntime):
    .venv-voz/Scripts/python scripts/audio/aislar_voz.py <entrada> [--motor voz|voz-llena|ruido ...] [--out DIR]

Motores (todos Mel-Band RoFormer, open-source, locales en la GPU, ~10 s por 20 s de audio):
    voz        vocals_mel_band_roformer (Kim)   saca música/ruido/todo lo que no es voz — DEFAULT
    voz-llena  mel_band_roformer_vocals_fv4_gabox   igual, voz con más cuerpo
    ruido      denoise_mel_band_roformer_aufr33   saca sólo el ruido (deja música si la hay)
Descartados en la escucha (no volver a proponer): BS-RoFormer viperx, MDX Kim Vocal 2, Demucs htdemucs_ft,
Dereverb anvuew, la cadena voz+ruido+eco, ffmpeg afftdn/anlmdn.

Sale `<nombre>_voz_<motor>.wav` (y con --resto, lo que sacó). Modelos en `.venv-voz/modelos/`.
Esta PC inspecciona HTTPS: `truststore` hace que la descarga de modelos use el almacén de Windows.
"""
import argparse
import shutil
import subprocess
import tempfile
from pathlib import Path

import truststore

truststore.inject_into_ssl()

from audio_separator.separator import Separator  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
MODELOS = RAIZ / ".venv-voz" / "modelos"
MOTORES = {
    "voz": ("vocals_mel_band_roformer.ckpt", "vocals"),
    "voz-llena": ("mel_band_roformer_vocals_fv4_gabox.ckpt", "vocals"),
    "ruido": ("denoise_mel_band_roformer_aufr33_sdr_27.9959.ckpt", "dry"),
}


def separador(motor="voz", tmp=None):
    """Separator cargado con el motor (reusar para varias entradas: cargar cuesta). GPU: llamar dentro de `with gpu(...)`."""
    modelo, _ = MOTORES[motor]
    sep = Separator(model_file_dir=str(MODELOS), output_dir=str(tmp or tempfile.gettempdir()), log_level=40)
    sep.load_model(model_filename=modelo)
    return sep


def aislar(entrada, destino, motor="voz", sep=None, resto=None):
    """API (03-10, la usa la etapa T de `analizar_referencias.py`): voz aislada de `entrada` -> `destino` (wav). Mismo motor y
    mismos pasos que el CLI (wav ASCII 44,1 kHz estéreo -> Mel-RoFormer). `resto`: ruta donde guardar lo que sacó (o None)."""
    ent, destino = Path(entrada), Path(destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    _, stem = MOTORES[motor]
    with tempfile.TemporaryDirectory() as tmp:
        wav = Path(tmp) / "entrada.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ent), "-vn", "-ac", "2", "-ar", "44100", str(wav)], check=True)
        s = sep or separador(motor, tmp)
        s.output_dir = tmp
        if getattr(s, "model_instance", None) is not None:
            s.model_instance.output_dir = tmp
        for f in s.separate(str(wav)):
            f = Path(tmp) / Path(f).name
            if f"({stem})" in f.name.lower():
                shutil.move(str(f), destino)
            elif resto:
                shutil.move(str(f), resto)
    if not destino.exists():
        raise RuntimeError(f"aislar_voz: el motor {motor} no devolvió la pista de voz para {ent.name}")
    return destino


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("entrada")
    ap.add_argument("--motor", action="append", choices=MOTORES)
    ap.add_argument("--out")
    ap.add_argument("--resto", action="store_true", help="guardar también lo que sacó")
    a = ap.parse_args()

    ent = Path(a.entrada)
    out = Path(a.out) if a.out else ent.parent
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        wav = Path(tmp) / "entrada.wav"  # ASCII: rutas unicode rompen en Windows
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ent), "-vn", "-ac", "2", "-ar", "44100", str(wav)],
                       check=True)
        for motor in a.motor or ["voz"]:
            modelo, stem = MOTORES[motor]
            sep = Separator(model_file_dir=str(MODELOS), output_dir=tmp, log_level=40)
            sep.load_model(model_filename=modelo)
            for f in sep.separate(str(wav)):
                f = Path(tmp) / Path(f).name
                es_voz = f"({stem})" in f.name.lower()
                if not (es_voz or a.resto):
                    continue
                dest = out / f"{ent.stem}_{'voz' if es_voz else 'resto'}_{motor}.wav"
                shutil.move(str(f), dest)
                print("OK", motor, "->", dest)


if __name__ == "__main__":
    main()
