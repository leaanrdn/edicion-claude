"""Bot de Telegram que maneja Claude Code en esta PC (Leandro 23-10).

Le escribís al bot desde el celular → corre `claude -p` en la carpeta del
proyecto → te devuelve la respuesta. La conversación sigue (--resume) hasta
que mandes /nuevo.

Seguridad: SÓLO le contesta al dueño (el 1.er chat que le escribe queda
guardado como dueño; el resto se ignora en silencio). Corre con
bypassPermissions porque nadie aprueba nada desde el celular.

Config (FUERA del repo, no va a GitHub): ~/.claude/telegram_bot.json
    {"token": "123:ABC...", "chat_id": null}

Uso:
    python scripts/telegram/bot_claude.py --token 123:ABC   # 1.ª vez: guarda el token
    pythonw scripts/telegram/bot_claude.py                  # normal, sin ventana

Comandos en el chat: /nuevo · /estado · /cancelar
"""
import argparse
import json
import queue
import shutil
import subprocess
import sys
import threading
import time
import urllib.parse
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts"))
from sistema.sin_ventana import kwargs_sin_ventana  # noqa: E402

CONFIG = Path.home() / ".claude" / "telegram_bot.json"
LOG = Path.home() / ".claude" / "telegram_bot.log"
MAX_TG = 4000  # Telegram corta a 4096 caracteres
TIMEOUT_CLAUDE = 60 * 60

SISTEMA_TELEGRAM = (
    "Estás respondiendo por TELEGRAM desde el celular de Leandro. "
    "Respuestas CORTAS y en texto plano: sin tablas, sin bloques de código largos, "
    "sin links markdown (no son clickeables ahí); nombrá los archivos por su ruta. "
    "Nadie puede aprobar permisos ni contestar preguntas con opciones: decidí con "
    "las reglas del proyecto y, si algo es irreversible o choca con lo vigente, "
    "preguntá en texto y esperá la respuesta."
)


def log(msg):
    linea = f"{time.strftime('%F %T')} {msg}"
    with LOG.open("a", encoding="utf-8") as f:
        f.write(linea + "\n")


def leer_config():
    if CONFIG.exists():
        return json.loads(CONFIG.read_text(encoding="utf-8"))
    return {}


def guardar_config(cfg):
    CONFIG.write_text(json.dumps(cfg, indent=2), encoding="utf-8")


class Telegram:
    def __init__(self, token):
        self.base = f"https://api.telegram.org/bot{token}/"

    def llamar(self, metodo, timeout=70, **params):
        datos = urllib.parse.urlencode(params).encode()
        with urllib.request.urlopen(self.base + metodo, datos, timeout=timeout) as r:
            res = json.loads(r.read())
        if not res.get("ok"):
            raise RuntimeError(f"{metodo}: {res}")
        return res["result"]

    def enviar(self, chat_id, texto):
        texto = texto.strip() or "(respuesta vacía)"
        for i in range(0, len(texto), MAX_TG):
            self.llamar("sendMessage", chat_id=chat_id, text=texto[i:i + MAX_TG])

    def escribiendo(self, chat_id):
        try:
            self.llamar("sendChatAction", timeout=10, chat_id=chat_id, action="typing")
        except Exception:
            pass


class Trabajador(threading.Thread):
    """Corre los pedidos de a uno; el bucle principal sigue leyendo /cancelar."""

    def __init__(self, tg, cfg):
        super().__init__(daemon=True)
        self.tg, self.cfg = tg, cfg
        self.cola = queue.Queue()
        self.proc = None

    def cancelar(self):
        if self.proc and self.proc.poll() is None:
            # /T mata también los hijos (python, ffmpeg) que haya lanzado claude
            subprocess.run(["taskkill", "/T", "/F", "/PID", str(self.proc.pid)],
                           capture_output=True, **kwargs_sin_ventana())
            return True
        return False

    def run(self):
        while True:
            chat_id, texto = self.cola.get()
            try:
                self.atender(chat_id, texto)
            except Exception as e:
                log(f"ERROR {e!r}")
                self.tg.enviar(chat_id, f"Error: {e}")

    def atender(self, chat_id, texto):
        cmd = [shutil.which("claude") or "claude", "-p", "--output-format", "json",
               "--permission-mode", "bypassPermissions",
               "--append-system-prompt", SISTEMA_TELEGRAM]
        if self.cfg.get("session_id"):
            cmd += ["--resume", self.cfg["session_id"]]
        log(f"PEDIDO {texto[:200]!r}")
        t0 = time.time()
        # el pedido va por stdin: evita problemas de comillas y saltos de línea en Windows
        self.proc = subprocess.Popen(cmd, cwd=RAIZ, stdin=subprocess.PIPE,
                                     stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                     encoding="utf-8", errors="replace",
                                     # bajo pythonw no hay consola: CREATE_NO_WINDOW le da una
                                     # oculta que heredan los hijos (salida va por pipe, no se pierde)
                                     creationflags=0x08000000, **kwargs_sin_ventana())
        hecho = threading.Event()

        def avisar_escribiendo():
            while not hecho.wait(5):
                self.tg.escribiendo(chat_id)

        threading.Thread(target=avisar_escribiendo, daemon=True).start()
        try:
            out, err = self.proc.communicate(texto, timeout=TIMEOUT_CLAUDE)
        except subprocess.TimeoutExpired:
            self.cancelar()
            out, err = "", "se pasó de 60 min"
        finally:
            hecho.set()
        codigo = self.proc.returncode
        self.proc = None

        try:
            res = json.loads(out)
        except json.JSONDecodeError:
            if codigo in (1, None) and not out:
                self.tg.enviar(chat_id, f"Cortado o falló. {err.strip()[-1500:]}")
            else:
                self.tg.enviar(chat_id, (out or err).strip()[-MAX_TG:])
            return
        if res.get("session_id"):
            self.cfg["session_id"] = res["session_id"]
            guardar_config(self.cfg)
        minutos = (time.time() - t0) / 60
        log(f"LISTO {minutos:.1f} min · error={res.get('is_error')}")
        self.tg.enviar(chat_id, f"{res.get('result', '')}\n\n⏱ {minutos:.1f} min")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--token", help="guarda el token del bot (de @BotFather) y arranca")
    args = ap.parse_args()

    cfg = leer_config()
    if args.token:
        cfg["token"] = args.token.strip()
        guardar_config(cfg)
    if not cfg.get("token"):
        sys.exit(f"Falta el token: python {Path(__file__).name} --token <TOKEN>")

    tg = Telegram(cfg["token"])
    trabajador = Trabajador(tg, cfg)
    trabajador.start()
    log("bot arrancado")
    offset = None
    while True:
        try:
            params = {"timeout": 50, "allowed_updates": '["message"]'}
            if offset:
                params["offset"] = offset
            updates = tg.llamar("getUpdates", **params)
        except Exception as e:
            log(f"getUpdates {e!r}")
            time.sleep(10)
            continue
        for u in updates:
            offset = u["update_id"] + 1
            msg = u.get("message") or {}
            chat_id = msg.get("chat", {}).get("id")
            texto = (msg.get("text") or "").strip()
            if not chat_id:
                continue
            if cfg.get("chat_id") is None:
                cfg["chat_id"] = chat_id
                guardar_config(cfg)
                log(f"dueño = {chat_id}")
                tg.enviar(chat_id, "Listo, quedaste como dueño. Sólo te contesto a vos.\n"
                                   "Escribime un pedido. Comandos: /nuevo · /estado · /cancelar")
                continue
            if chat_id != cfg["chat_id"]:
                log(f"ignorado chat {chat_id}")
                continue
            if not texto:
                tg.enviar(chat_id, "Por ahora sólo leo texto (podés dictar con el teclado).")
            elif texto == "/nuevo":
                cfg.pop("session_id", None)
                guardar_config(cfg)
                tg.enviar(chat_id, "Conversación nueva.")
            elif texto == "/estado":
                ocupado = "trabajando" if trabajador.proc else "libre"
                tg.enviar(chat_id, f"{ocupado} · en cola: {trabajador.cola.qsize()} · "
                                   f"sesión: {cfg.get('session_id') or 'nueva'}")
            elif texto == "/cancelar":
                tg.enviar(chat_id, "Cortado." if trabajador.cancelar() else "No había nada corriendo.")
            elif texto == "/start":
                tg.enviar(chat_id, "Escribime un pedido. Comandos: /nuevo · /estado · /cancelar")
            else:
                if trabajador.proc or not trabajador.cola.empty():
                    tg.enviar(chat_id, "Anotado, va después del pedido actual.")
                trabajador.cola.put((chat_id, texto))


if __name__ == "__main__":
    main()
