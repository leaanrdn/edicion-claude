"""Botón SEGUIR de Flow (Leandro 11-11).

Cuando salta «actividad inusual», las pestañas frenan. Leandro destraba Flow A MANO, como siempre, y después
hace doble clic en Escritorio\\SEGUIR-FLOW.bat. Este script:
  1. mueve el FRENO (`_FRENO-FLOW.txt` de `scripts/flow/`, donde lo deja `portapapeles.py frenar`, o de un
     scratchpad viejo de sesión) a `_viejos/` al lado; nunca se borra;
  2. deja la señal `scripts/flow/_SIGUE-FLOW.txt`, que Claude vigila para relanzar las pestañas;
  3. anota en la bitácora de la tanda en curso (la `_flow/bitacora.csv` tocada más recientemente).
No toca Flow ni el navegador: el destrabe lo hace Leandro, esto sólo avisa que ya lo hizo.

  python -P scripts/flow/seguir_flow.py            (lo corre el .bat)
  python -P scripts/flow/seguir_flow.py --probar   (muestra qué haría, sin mover ni escribir nada)
"""
import glob
import pathlib
import shutil
import subprocess
import sys
import time

AQUI = pathlib.Path(__file__).resolve().parent
SIGUE = AQUI / "_SIGUE-FLOW.txt"
FRENOS = [str(AQUI / "_FRENO-FLOW.txt"),   # 12-11: portapapeles.py vive en el repo y deja el freno acá
          "C:/Users/user/AppData/Local/Temp/claude/*/*/scratchpad/_FRENO-FLOW.txt"]   # copias viejas de sesión
BITACORAS = "C:/Users/user/Downloads/*/_flow/bitacora.csv"


def main(probar):
    hora = time.strftime("%H:%M:%S")
    sello = time.strftime("%H%M%S")
    frenos = [pathlib.Path(p) for pat in FRENOS for p in glob.glob(pat)]
    movidos = []
    for f in frenos:
        texto = f.read_text(encoding="utf-8", errors="replace").strip()
        destino = f.parent / "_viejos" / f"_FRENO-FLOW-{sello}.txt"
        if probar:
            print(f"(probar) movería el FRENO «{texto}» → {destino}")
        else:
            destino.parent.mkdir(exist_ok=True)
            shutil.move(str(f), str(destino))
            print(f"FRENO levantado: «{texto}»")
        movidos.append(texto)
    if not frenos:
        print("No había FRENO puesto (igual aviso a Claude que seguís).")

    bitacoras = sorted(glob.glob(BITACORAS), key=lambda p: pathlib.Path(p).stat().st_mtime)
    tanda = pathlib.Path(bitacoras[-1]).parent.parent.name.split("-")[0] if bitacoras else None

    linea = f"{hora} Leandro destrabó y apretó SEGUIR · tanda {tanda or '?'} · frenos levantados: {len(movidos)}"
    if probar:
        print(f"(probar) escribiría {SIGUE}: {linea}")
        print(f"(probar) bitácora {tanda}: NOTA «Leandro: SEGUIR (botón) {hora}»")
        return 0
    SIGUE.write_text(linea + "\n" + "\n".join(movidos) + "\n", encoding="utf-8")
    if tanda:
        subprocess.run([sys.executable, "-P", str(AQUI / "bitacora_flow.py"), tanda, "NOTA",
                        f"Leandro: SEGUIR (boton) {hora}; frenos levantados {len(movidos)}"],
                       cwd=str(AQUI.parent.parent), check=False)
    print("\nListo. Claude relanza las pestañas de Flow desde donde quedaron.")
    return 0


if __name__ == "__main__":
    sys.exit(main("--probar" in sys.argv))
