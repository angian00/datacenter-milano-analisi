#!/usr/bin/env python3
"""Calcoli derivati [S] citati nel testo del capitolo 3.

Scopo: rendere ripetibili i rapporti e le conversioni che non escono da scenario_energia.py.
Input: valori dalle schede (ID fonte in colonna) e dati/scenari_energia.csv.
Output: dati/calcoli_capitolo3.csv (codice, descrizione, formula, valore, unita, fonti).
Uso: python3 scripts/calcoli_capitolo.py
"""
import csv
from pathlib import Path

R = Path(__file__).resolve().parent.parent
base = {r["scenario"]: r for r in csv.DictReader(open(R / "dati/scenari_energia.csv"))}["base"]
e = float(base["energia_totale_GWh"])

CALCOLI = [
    ("C01", "Potenza media continua equivalente a 11 TWh/anno", "11000/8760", "GW", "F003"),
    ("C02", "Energia di 44 GW prelevati senza interruzione per un anno (limite teorico)", "44*8760/1000", "TWh/anno", "F002"),
    ("C03", "Quota Lombardia sulle richieste, maggio 2025", "100*26.25/44", "%", "F002"),
    ("C04", "Quota area di Milano sulle richieste, maggio 2025", "100*12.93/44", "%", "F002"),
    ("C05", "Quota provincia di Milano sulle richieste, fine 2024", "100*9.2/30", "%", "F012"),
    ("C06", "Quota delle richieste con contratto firmato, maggio 2025", "100*0.8/44", "%", "F002"),
    ("C07", "Potenza nominale italiana implicita", "414/0.68", "MW", "F018"),
    ("C08", "Sito base rispetto ai data center italiani previsti al 2030", f"100*{e}/11000", "%", "F003"),
    ("C09", "Numero di siti base equivalenti a 11 TWh", f"11000/{e}", "siti", "F003"),
    ("C10", "10% del fabbisogno 2024", "0.10*311.9", "TWh/anno", "F003 F009 F016"),
    ("C11", "Rapporto tra 10% del fabbisogno e previsione Terna 2030", "0.10*311.9/11", "volte", "F003 F016"),
    ("C12", "Consumo medio per sito se 30 siti facessero il 10% del fabbisogno", "0.10*311.9/30*1000", "GWh/anno", "F003 F016"),
    ("C13", "Potenza media continua per sito nello stesso caso", "0.10*311.9/30*1000000/8760", "MW", "F003 F016"),
    ("C14", "Crescita del fabbisogno nazionale 2024-2030 prevista", "362-312", "TWh", "F003"),
    ("C15", "10 GW rispetto al picco nazionale", "100*10/57.94", "%", "F002 F023"),
    ("C16", "10 GW rispetto al carico medio 2024", "100*10/(311.9*1000/8760)", "%", "F002 F003"),
    ("C17", "Energia di 2 GW prelevati in continuo", "2*8760/1000", "TWh/anno", "F007"),
    ("C18", "Potenza media equivalente a 12 TWh/anno", "12000/8760", "GW", "F009"),
    ("C19", "Potenza media equivalente a 15 TWh/anno", "15000/8760", "GW", "F009"),
    ("C20", "Richieste lombarde rispetto ai 15 GW citati dalla stampa", "48.6/15", "volte", "F007"),
    ("C21", "Consumo medio per sito (C12) rispetto al sito base", f"0.10*311.9/30*1000/{e}", "volte", "F003 F016"),
]

with open(R / "dati/calcoli_capitolo3.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["codice", "descrizione", "formula", "valore", "unita", "fonti"])
    for codice, descr, formula, unita, fonti in CALCOLI:
        riga = [codice, descr, formula, round(eval(formula), 2), unita, fonti]
        w.writerow(riga)
        print(codice, riga[3], unita)
