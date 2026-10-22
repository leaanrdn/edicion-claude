"""Sirve una carpeta local por HTTP en 127.0.0.1 con CORS abierto, para que una página de Drive
abierta en Chrome pueda hacer fetch() de los archivos y subirlos (el file_upload de Chrome tiene tope 10 MB).

Uso:  python scripts/drive/servir_cors.py "<carpeta>" [--puerto 8765]
Sólo escucha en 127.0.0.1. Cortar con Ctrl+C (o matando el proceso) al terminar la subida.
Incluye la cabecera de Private Network Access (Chrome la pide a una página https que llama a localhost).
"""
import argparse
import functools
import http.server


class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.send_header("Access-Control-Allow-Private-Network", "true")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(204)
        self.end_headers()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("carpeta")
    ap.add_argument("--puerto", type=int, default=8765)
    a = ap.parse_args()
    h = functools.partial(Handler, directory=a.carpeta)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", a.puerto), h)
    print(f"sirviendo {a.carpeta} en http://127.0.0.1:{a.puerto}", flush=True)
    srv.serve_forever()


if __name__ == "__main__":
    main()
