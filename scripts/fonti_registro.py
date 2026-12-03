#!/usr/bin/env python3
"""Registro delle fonti (fonti/registro.csv).

Scopo: tenere un elenco unico e verificabile delle fonti; ogni cifra nei report rimanda a un ID (F001, F002, ...).
Input: sottocomandi add, list, check.
Output: fonti/registro.csv (aggiornato) e messaggi su stdout.

Uso:
  python3 scripts/fonti_registro.py add --titolo "..." --ente "..." --url "..." --tipo primaria \
      --data-pubblicazione 2025-06 --affidabilita alta --note "..."
  python3 scripts/fonti_registro.py list [--tipo primaria]
  python3 scripts/fonti_registro.py check
"""
import argparse
import csv
import datetime as dt
import sys
from pathlib import Path

REGISTRO = Path(__file__).resolve().parent.parent / "fonti" / "registro.csv"
CAMPI = ["id", "titolo", "ente", "url", "tipo", "data_pubblicazione", "data_accesso", "affidabilita", "note"]
TIPI = ["primaria", "accademica", "secondaria", "stampa", "advocacy_pro", "advocacy_contro", "altro"]
AFFIDABILITA = ["alta", "media", "bassa", "da_verificare"]


def leggi():
    if not REGISTRO.exists():
        return []
    with REGISTRO.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def scrivi(righe):
    REGISTRO.parent.mkdir(parents=True, exist_ok=True)
    tmp = REGISTRO.with_suffix(".tmp")  # scrittura atomica: un errore non tronca il registro
    with tmp.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CAMPI)
        w.writeheader()
        w.writerows(righe)
    tmp.replace(REGISTRO)


def prossimo_id(righe):
    numeri = [int(r["id"][1:]) for r in righe if r.get("id", "").startswith("F") and r["id"][1:].isdigit()]
    return f"F{(max(numeri) if numeri else 0) + 1:03d}"


def cmd_add(a):
    righe = leggi()
    if any(r["url"] == a.url for r in righe):
        esistente = next(r for r in righe if r["url"] == a.url)
        print(f"GIA' PRESENTE: {esistente['id']} ({a.url})")
        return 1
    nuovo = {
        "id": prossimo_id(righe),
        "titolo": a.titolo,
        "ente": a.ente,
        "url": a.url,
        "tipo": a.tipo,
        "data_pubblicazione": a.data_pubblicazione,
        "data_accesso": a.data_accesso or dt.date.today().isoformat(),
        "affidabilita": a.affidabilita,
        "note": a.note,
    }
    righe.append(nuovo)
    scrivi(righe)
    print(nuovo["id"])
    return 0


def cmd_list(a):
    for r in leggi():
        if a.tipo and r["tipo"] != a.tipo:
            continue
        print(f"{r['id']}\t{r['tipo']}\t{r['affidabilita']}\t{r['ente']}\t{r['titolo']}")
    return 0


def cmd_check(_):
    righe = leggi()
    errori = [f"{r['id']}: riga con campi in eccesso (virgola non protetta)" for r in righe if None in r]
    visti_url, visti_id = set(), set()
    for r in righe:
        for campo in ("id", "titolo", "url", "tipo", "data_accesso", "affidabilita"):
            if not r.get(campo):
                errori.append(f"{r.get('id') or '?'}: campo mancante '{campo}'")
        if r["tipo"] not in TIPI:
            errori.append(f"{r['id']}: tipo non valido '{r['tipo']}'")
        if r["affidabilita"] not in AFFIDABILITA:
            errori.append(f"{r['id']}: affidabilita non valida '{r['affidabilita']}'")
        if r["url"] in visti_url:
            errori.append(f"{r['id']}: URL duplicato")
        if r["id"] in visti_id:
            errori.append(f"{r['id']}: ID duplicato")
        visti_url.add(r["url"])
        visti_id.add(r["id"])
    schede = Path(REGISTRO.parent, "schede")
    for r in righe:
        if not (schede / f"{r['id']}.md").exists():
            errori.append(f"{r['id']}: manca la scheda fonti/schede/{r['id']}.md")
    if errori:
        print("\n".join(errori))
        return 1
    print(f"OK: {len(righe)} fonti, nessun problema")
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    pa = sub.add_parser("add")
    pa.add_argument("--titolo", required=True)
    pa.add_argument("--ente", default="")
    pa.add_argument("--url", required=True)
    pa.add_argument("--tipo", required=True, choices=TIPI)
    pa.add_argument("--data-pubblicazione", default="")
    pa.add_argument("--data-accesso", default="")
    pa.add_argument("--affidabilita", default="da_verificare", choices=AFFIDABILITA)
    pa.add_argument("--note", default="")
    pa.set_defaults(f=cmd_add)
    pl = sub.add_parser("list")
    pl.add_argument("--tipo", choices=TIPI)
    pl.set_defaults(f=cmd_list)
    pc = sub.add_parser("check")
    pc.set_defaults(f=cmd_check)
    a = p.parse_args()
    sys.exit(a.f(a))


if __name__ == "__main__":
    main()
