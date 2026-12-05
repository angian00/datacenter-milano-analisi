#!/usr/bin/env python3
"""Tabella di sintesi della rassegna dei progetti (capitolo 10, A012).

Scopo: riassumere il dataset senza sommare potenze o investimenti (definizioni diverse, righe sovrapposte).
Input: dati/progetti_data_center.csv
Output: report/capitolo_10/sintesi_progetti.md
"""
import csv
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
righe = list(csv.DictReader((BASE / "dati/progetti_data_center.csv").open(encoding="utf-8", newline="")))
NV = "non verificato"
PROGRAMMI = {"P013", "P014", "P015", "P016"}


def pieno(r, campo):
    return r[campo] not in ("", NV)


out = ["# Rassegna dei progetti: sintesi", "",
       "Generata da `scripts/sintesi_progetti.py`. Conta le righe del dataset, non i siti: programmi e siti si sovrappongono.",
       "Potenze e investimenti non si sommano.", "",
       f"Righe totali: {len(righe)}, di cui {sum(r['id_progetto'] in PROGRAMMI for r in righe)} programmi multi-sito.", "",
       "## Righe per stato e regione", ""]
regioni = sorted({r["regione"] for r in righe})
out += ["| Stato | " + " | ".join(regioni) + " | Totale |", "|---|" + "---|" * (len(regioni) + 1)]
conta = Counter((r["stato"], r["regione"]) for r in righe)
for s in sorted({r["stato"] for r in righe}):
    v = [conta[s, g] for g in regioni]
    out.append(f"| {s} | " + " | ".join(map(str, v)) + f" | {sum(v)} |")
out += ["", "## Completezza dei campi", "", "| Campo | Righe con un valore |", "|---|---|"]
for campo, nome in [("potenza_it_mw", "Potenza IT"), ("potenza_prelievo_mw", "Potenza di prelievo"),
                    ("potenza_altra_valore", "Altra grandezza di potenza"), ("investimento_mld_eur", "Investimento dichiarato"),
                    ("data_stato", "Data dello stato")]:
    out.append(f"| {nome} | {sum(pieno(r, campo) for r in righe)} su {len(righe)} |")
out += ["", "## Elenco", "", "| ID | Progetto | Comune | Stato | Data | Prova | Fonti |", "|---|---|---|---|---|---|---|"]
for r in righe:
    fonti = " ".join(f"[{x}]" for x in r["fonti"].split(";"))
    out.append(f"| {r['id_progetto']} | {r['nome']} | {r['comune']} | {r['stato']} | {r['data_stato']} | {r['prova']} | {fonti} |")
out += ["", "## Note di completezza", "",
        "- La rassegna non è completa: ricerca web del 2026-12-03, integrata il 2026-12-05 da schede esistenti, con tetto di 10 fonti per esecuzione (criteri in `dati/LEGGIMI_progetti.md`).",
        "- Nessun progetto trovato per l'area di Como né per Campania, Sicilia, Abruzzo; Veneto, Emilia-Romagna, Lazio e Toscana non coperte da letture. L'assenza di righe non indica assenza di progetti.",
        "- Tracce non aperte o non lette: Adriatic DC nel 2026, Trino dopo luglio 2026, atti EdgeConneX ed Equinix.",
        "- Non verificati: stato e contenuto di P003-P005 (solo titoli), dati di P002 oltre il titolo (solo stampa, C10.1), dati di P026 (fonte non rileggibile). P001 e P002 sono distinti secondo la stampa [F191].",
        "- Non verificati: data del decreto di nomina per Vantage, base dell'inclusione di Tavazzano nel programma, date delle delibere per Amazon, EdgeConneX ed Equinix.",
        "- Documenti diretti dei comitati assenti: le loro posizioni vengono dalla stampa (A011).", ""]
dest = BASE / "report/capitolo_10"
dest.mkdir(exist_ok=True)
(dest / "sintesi_progetti.md").write_text("\n".join(out), encoding="utf-8")
print("\n".join(out[:25]))
