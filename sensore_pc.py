"""UFS 03 | Sensore locale Windows. Solo CPU, RAM e un identificativo didattico.
Esempio: python sensore_pc.py --id PC07
Nessun servizio di rete. Una riga JSON per campione, un file nuovo per prova.
"""
import argparse
import ctypes as ct
from ctypes import wintypes as wt
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys
import time
from uuid import uuid4


class Memoria(ct.Structure):
    _fields_ = [
        ("length", wt.DWORD), ("load", wt.DWORD),
        ("total_physical", ct.c_uint64), ("avail_physical", ct.c_uint64),
        ("total_page", ct.c_uint64), ("avail_page", ct.c_uint64),
        ("total_virtual", ct.c_uint64), ("avail_virtual", ct.c_uint64),
        ("extended", ct.c_uint64),
    ]


def apri_contatori():
    if sys.platform != "win32":
        raise RuntimeError("Il sensore richiede Windows. Per la simulazione apri Aula.html.")
    dll = ct.WinDLL("kernel32", use_last_error=True)
    dll.GetSystemTimes.argtypes = [ct.POINTER(wt.FILETIME)] * 3
    dll.GetSystemTimes.restype = wt.BOOL
    dll.GlobalMemoryStatusEx.argtypes = [ct.POINTER(Memoria)]
    dll.GlobalMemoryStatusEx.restype = wt.BOOL
    return dll


def tempi(dll):
    # Il tempo kernel include quello inattivo. Linux e macOS usano altre API.
    valori = [wt.FILETIME() for _ in range(3)]
    if not dll.GetSystemTimes(*(ct.byref(x) for x in valori)):
        raise ct.WinError(ct.get_last_error())
    return tuple((x.dwHighDateTime << 32) + x.dwLowDateTime for x in valori)


def carico_cpu(prima, dopo):
    idle, kernel, utente = (b-a for a, b in zip(prima, dopo))
    totale = kernel + utente
    if totale <= 0 or not 0 <= idle <= totale:
        raise ValueError("Intervallo dei contatori non valido. Riprova.")
    return round(100 * (totale-idle) / totale, 1)


def carico_ram(dll):
    m = Memoria()
    m.length = ct.sizeof(m)
    if not dll.GlobalMemoryStatusEx(ct.byref(m)):
        raise ct.WinError(ct.get_last_error())
    return int(m.load)


def acquisisci(asset, quanti, intervallo):
    dll = apri_contatori()
    turno = uuid4().hex[:12]
    prima = tempi(dll)
    for n in range(1, quanti + 1):
        time.sleep(intervallo)
        dopo = tempi(dll)
        yield {
            "asset_id": asset,
            "event_id": f"{turno}-{n:03}",
            "ts": datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z"),
            "cpu_pct": carico_cpu(prima, dopo),
            "ram_pct": carico_ram(dll),
        }
        prima = dopo


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--id", default="PC01", help="Numero nel registro di classe GEOP (PC01-PC29), senza nomi.")
    parser.add_argument("--campioni", type=int, default=15)
    parser.add_argument("--intervallo", type=float, default=1.0, help="Secondi fra letture, da 0.5 a 10.")
    parser.add_argument("--verifica", action="store_true", help="Controlla i contatori senza creare file.")
    args = parser.parse_args()
    if not re.fullmatch(r"PC(0[1-9]|[12][0-9])", args.id):
        parser.error("Usa PC seguito dal tuo numero nel registro di classe GEOP (PC01-PC29), ad esempio PC07.")
    if not 1 <= args.campioni <= 360 or not 0.5 <= args.intervallo <= 10:
        parser.error("Usa 1-360 campioni e un intervallo da 0.5 a 10 s.")
    if args.verifica:
        evento = next(acquisisci(args.id, 1, 0.5))
        if not all(0 <= evento[k] <= 100 for k in ("cpu_pct", "ram_pct")):
            raise ValueError("Contatori fuori scala.")
        print("OK | Lettura CPU e RAM sul computer locale.")
        return
    cartella = Path(__file__).resolve().parent / "misure"
    cartella.mkdir(exist_ok=True)
    nome = f"{args.id}-{datetime.now(timezone.utc):%Y%m%d-%H%M%S}-{uuid4().hex[:5]}.jsonl"
    print(f"Registro locale: misure/{nome}", flush=True)
    with (cartella / nome).open("x", encoding="utf-8", newline="\n") as f:
        for evento in acquisisci(args.id, args.campioni, args.intervallo):
            f.write(json.dumps(evento, separators=(",", ":"))+"\n")
            f.flush()
            print(f"{evento['ts']}   CPU {evento['cpu_pct']:5.1f}%   RAM {evento['ram_pct']:3}%", flush=True)
    print("Apri Aula.html, scegli Portatile e carica il file dalla cartella misure.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Acquisizione interrotta. Le righe gia scritte restano sul PC.")
        sys.exit(130)
    except (OSError, RuntimeError, ValueError) as err:
        print("Sensore non disponibile:", err, file=sys.stderr)
        sys.exit(1)
