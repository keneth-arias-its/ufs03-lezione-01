"""Apertura della lezione 1. Mostra prima il display, poi l'ora di misura."""
import json, sys
from pathlib import Path
from datetime import datetime

righe = (Path(__file__).parent / "dati" / "eventi.jsonl").read_text(encoding="utf-8").splitlines()
# Per il primo display usiamo un campione prestabilito. La scelta dello stato spetta alla classe.
campioni = (json.loads(riga) for riga in righe[:5])
e = next(evento for evento in campioni if evento["event_id"] == "E02")
print(f"Ore 10:00 UTC | Motore {e['asset_id']} | Lotto {e['lot_id']} | Display {e['temp_c']} C")
print("Mancano 5 minuti alla fine del lotto. Quale dato vorresti prima di decidere?")
if "--ora" in sys.argv:
    adesso = datetime.fromisoformat("2026-01-12T10:00:00Z")
    print("Campione di esempio:",e["ts"],"| Tempo trascorso (s):",int((adesso-datetime.fromisoformat(e['ts'])).total_seconds()))
if "--eventi" in sys.argv:
    print(*righe, sep="\n")
