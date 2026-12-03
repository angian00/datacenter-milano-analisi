#!/usr/bin/env python3
"""Controlla i marcatori ⟦DA CONFERMARE: Axxx⟧ e li confronta con APERTI.md.

Scopo: impedire che PDF e Artifacts vengano generati con affermazioni non confermate.
Input: file di testo (.md .txt .html .json .csv .tex) sotto i percorsi indicati (default: report/ e libro/ se esistono)
       e APERTI.md. Si escludono APERTI.md, STATO.md e le cartelle "avanzamento" (possono citare i marcatori).
Output: elenco dei marcatori con file e riga, riepilogo delle voci di APERTI.md, codice di uscita.

Uso:
  python3 scripts/controlla_aperti.py                 # elenca soltanto (uscita 0)
  python3 scripts/controlla_aperti.py --blocca        # uscita 1 se restano marcatori
  python3 scripts/controlla_aperti.py report/capitolo_3 --blocca
Uscite: 0 ok; 1 marcatori residui con --blocca; 2 incoerenza (ID sconosciuto o voce già risolta ancora marcata).
"""
import argparse
import re
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
ESTENSIONI = {".md", ".txt", ".html", ".json", ".csv", ".tex"}
MARCATORE = re.compile(r"⟦DA CONFERMARE:\s*(A\d{3})[^⟧]*⟧")
TESTATA = re.compile(r"^###\s+(A\d{3})\b(.*)$")


def leggi_aperti(percorso: Path):
    voci, corrente = {}, None
    if not percorso.exists():
        sys.exit(f"File non trovato: {percorso}")
    for riga in percorso.read_text(encoding="utf-8").splitlines():
        m = TESTATA.match(riga)
        if m:
            corrente = m.group(1)
            voci[corrente] = {"titolo": m.group(2).strip(" ·"), "tipo": "", "chi": "", "stato": ""}
            continue
        if corrente and riga.startswith("## "):
            corrente = None
        if corrente:
            for campo in ("Tipo", "Chi", "Stato"):
                if riga.startswith(f"- {campo}:"):
                    voci[corrente][campo.lower()] = riga.split(":", 1)[1].strip()
    return voci


def file_da_scandire(percorsi):
    for p in percorsi:
        p = p if p.is_absolute() else RADICE / p
        if not p.exists():
            continue
        candidati = [p] if p.is_file() else sorted(p.rglob("*"))
        for f in candidati:
            if (f.is_file() and f.suffix.lower() in ESTENSIONI and f.name not in ("APERTI.md", "STATO.md")
                    and "avanzamento" not in f.parts):
                yield f


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("percorsi", nargs="*", type=Path)
    ap.add_argument("--aperti", type=Path, default=RADICE / "APERTI.md")
    ap.add_argument("--blocca", action="store_true")
    a = ap.parse_args()
    percorsi = a.percorsi or [Path("report"), Path("libro")]
    voci = leggi_aperti(a.aperti)
    trovati, incoerenze = [], []
    for f in file_da_scandire(percorsi):
        for n, riga in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            for m in MARCATORE.finditer(riga):
                id_ = m.group(1)
                try:
                    nome = f.relative_to(RADICE)
                except ValueError:
                    nome = f
                trovati.append((id_, nome, n))
                if id_ not in voci:
                    incoerenze.append(f"{nome}:{n}: marcatore {id_} senza voce in APERTI.md")
                elif voci[id_]["stato"] == "risolto":
                    incoerenze.append(f"{nome}:{n}: {id_} è risolto ma il marcatore è ancora nel testo")
    for id_, nome, n in trovati:
        titolo = voci.get(id_, {}).get("titolo", "?")
        print(f"MARCATORE {id_}  {nome}:{n}  ({titolo})")
    aperte = [i for i, v in voci.items() if v["stato"] != "risolto"]
    bloccanti = [i for i in aperte if voci[i]["tipo"].startswith("bloccante")]
    print(f"Voci in APERTI.md: {len(voci)}; non risolte: {len(aperte)}; bloccanti non risolte: {len(bloccanti)}; "
          f"marcatori nel testo: {len(trovati)}")
    if incoerenze:
        print("INCOERENZE:\n" + "\n".join(incoerenze))
        sys.exit(2)
    if a.blocca and trovati:
        print("BLOCCATO: restano marcatori da risolvere, non generare PDF né Artifacts.")
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
