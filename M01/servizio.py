"""Laboratorio locale L1. Nessun dato di impianti reali."""
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path
import os
import sys

RADICE = Path(__file__).resolve().parent

class Richiesta(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            stato, corpo = 200, {"servizio": "attivo"}
        else:
            stato, corpo = 404, {"errore": "percorso non trovato"}
        dati = json.dumps(corpo).encode("utf-8")
        self.send_response(stato)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(dati)))
        self.end_headers()
        self.wfile.write(dati)

class ServerLocale(HTTPServer):
    allow_reuse_address = False


def crea(porta):
    return ServerLocale(("127.0.0.1", porta), Richiesta)


if __name__ == "__main__":
    try:
        cfg = json.loads((RADICE/"config.json").read_text(encoding="utf-8-sig"))
        porta = cfg["porta"]
        if type(porta) is not int or not 1024 <= porta <= 65535:
            raise ValueError("porta intera attesa fra 1024 e 65535")
        with crea(porta) as s:
            print(f"PID {os.getpid()} | http://127.0.0.1:{porta}/health | Ctrl+C per terminare",flush=True)
            s.serve_forever()
    except KeyboardInterrupt:
        print("Servizio arrestato.")
    except (OSError, ValueError, KeyError, TypeError) as e:
        print("Avvio non riuscito:",e,file=sys.stderr)
        sys.exit(2)
