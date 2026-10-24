"""procesos_huerfanos.py — python/ffmpeg que siguen corriendo cuando su agente ya terminó (máquina lenta).

Medido 23-10: el agente «H62 cuerpo» terminó y dejó 2 `python ab4.py` (scratchpad de la sesión) corriendo 1 h,
8 GB de RAM y 73 % de CPU (RAM libre 1,2 GB → 8 GB al cerrarlos). 30-09: un `matte_pip.py` del agente muerto
seguía escribiendo el matte de ad3 (IMPREVISTOS). El subproceso sobrevive a su agente.

    python scripts/sistema/procesos_huerfanos.py                # lista los pesados (≥ 300 MB o ≥ 5 min de CPU)
    python scripts/sistema/procesos_huerfanos.py --matar 4764   # cierra esos PID (sólo los que la lista mostró)

«SOSPECHOSO» = lo lanzó una shell de Claude (bash con shell-snapshot) y lleva ≥ 20 min. Antes de matar uno que
no es sospechoso, mirar su comando: puede ser un `editar.py` de un agente vivo.
"""
import argparse
import sys
import time

import psutil

NOMBRES = {"python.exe", "ffmpeg.exe", "python", "ffmpeg"}
MB_MIN = 300
CPU_MIN_S = 300
VIEJO_S = 20 * 60


def _de_shell_claude(p):
    try:
        for a in p.parents():
            cmd = " ".join(a.cmdline())
            if "shell-snapshots" in cmd or (".claude" in cmd and a.name().lower().startswith("bash")):
                return True
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        pass
    return False


def listar():
    filas = []
    ahora = time.time()
    for p in psutil.process_iter(["pid", "name", "create_time", "memory_info", "cpu_times", "cmdline", "cwd"]):
        try:
            if (p.info["name"] or "").lower() not in NOMBRES:
                continue
            mb = p.info["memory_info"].rss / 2**20
            cpu = sum(p.info["cpu_times"][:2])
            if mb < MB_MIN and cpu < CPU_MIN_S:
                continue
            edad = ahora - p.info["create_time"]
            sosp = edad >= VIEJO_S and _de_shell_claude(p)
            cmd = " ".join(p.info["cmdline"] or [])[:160]
            filas.append((mb, p.info["pid"], edad, cpu, sosp, cmd, p.info["cwd"] or ""))
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    return sorted(filas, reverse=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--matar", type=int, nargs="*", default=None, help="PID a cerrar")
    a = ap.parse_args()
    vm = psutil.virtual_memory()
    print(f"RAM libre {vm.available / 2**30:.1f} de {vm.total / 2**30:.1f} GB · CPU {psutil.cpu_percent(1):.0f} %")
    filas = listar()
    if a.matar:
        vistos = {f[1] for f in filas}
        for pid in a.matar:
            if pid not in vistos:
                print(f"  {pid}: no está en la lista de pesados → no se toca")
                continue
            try:
                psutil.Process(pid).kill()
                print(f"  {pid}: cerrado")
            except psutil.NoSuchProcess:
                print(f"  {pid}: ya no existe")
        return 0
    if not filas:
        print("sin procesos pesados")
        return 0
    for mb, pid, edad, cpu, sosp, cmd, cwd in filas:
        marca = "SOSPECHOSO" if sosp else "          "
        print(f"{marca} pid {pid:>6} · {mb:>6.0f} MB · {edad / 60:>4.0f} min · CPU {cpu / 60:>4.0f} min · {cmd}")
        if cwd:
            print(f"{'':>11}cwd {cwd}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
