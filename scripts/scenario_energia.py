#!/usr/bin/env python3
"""Calcolo di scenario per energia, acqua e calore di un data center (capitolo 3 e 4).

Scopo: trasformare parametri con fonte in grandezze annuali confrontabili, in tre scenari (min, base, max).
Input: JSON dei parametri (default scenari/pilota_energia.json). Ogni parametro ha min, base, max, unita, fonte.
Output: tabella Markdown su stdout, CSV con --csv, grafico PNG con --grafico (se matplotlib è installato).

Formule (identità di contabilità, nessuna ipotesi nascosta):
  energia_it_GWh      = carico_it_MW * fattore_utilizzo * 8760 / 1000
  energia_totale_GWh  = energia_it_GWh * PUE
  quota_riferimento   = energia_totale_GWh / consumo_riferimento_GWh_anno
  acqua_m3_anno       = energia_it_GWh * 1e6 (kWh) * WUE (L/kWh) / 1000
  calore_totale_GWh   ~ energia_totale_GWh   (quasi tutta l'energia elettrica diventa calore)
  calore_recuperabile = calore_totale_GWh * frazione_calore_recuperabile
Gli scenari min e max combinano tutti i valori estremi (caso limite, non caso probabile). Il consumo di riferimento
usa sempre il valore base in tutte le colonne.

Uso:
  python3 scripts/scenario_energia.py [--parametri scenari/pilota_energia.json] [--csv out.csv] [--grafico out.png]
  python3 scripts/scenario_energia.py --demo      # valori ILLUSTRATIVI solo per provare lo script, mai nel testo
Se un parametro necessario non ha valore, lo script si ferma: non inventa dati.
"""
import argparse
import csv
import json
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
NECESSARI = ["carico_it_mw", "fattore_utilizzo", "pue", "wue_l_per_kwh_it",
             "consumo_riferimento_gwh_anno", "frazione_calore_recuperabile"]
DEMO = {
    "carico_it_mw": (10, 20, 40), "fattore_utilizzo": (0.5, 0.7, 0.9), "pue": (1.2, 1.4, 1.6),
    "wue_l_per_kwh_it": (0.0, 0.5, 1.8), "consumo_riferimento_gwh_anno": (1000, 1000, 1000),
    "frazione_calore_recuperabile": (0.0, 0.3, 0.6),
}


def carica(percorso: Path, demo: bool):
    dati = json.loads(percorso.read_text(encoding="utf-8")) if percorso.exists() else {"parametri": {}}
    par = dati.get("parametri", {})
    valori = {}
    if demo:
        print("*** DEMO: valori ILLUSTRATIVI, non usare nel testo ***", file=sys.stderr)
        for k, (lo, ba, hi) in DEMO.items():
            valori[k] = {"min": lo, "base": ba, "max": hi, "fonte": "ILLUSTRATIVO"}
        return valori
    mancanti = []
    for k in NECESSARI:
        p = par.get(k, {})
        if any(p.get(x) is None for x in ("min", "base", "max")):
            mancanti.append(k)
        elif not p.get("fonte"):
            mancanti.append(f"{k} (manca la fonte)")
        else:
            valori[k] = p
    if mancanti:
        sys.exit("Parametri mancanti o senza fonte: " + ", ".join(mancanti))
    return valori


def calcola(v, caso):
    g = lambda k: v[k][caso]
    e_it = g("carico_it_mw") * g("fattore_utilizzo") * 8760 / 1000
    e_tot = e_it * g("pue")
    rif = v["consumo_riferimento_gwh_anno"]["base"]
    return {
        "carico_it_MW": g("carico_it_mw"),
        "energia_it_GWh": e_it,
        "energia_totale_GWh": e_tot,
        "quota_del_riferimento_%": 100 * e_tot / rif,
        "acqua_m3_anno": e_it * 1e6 * g("wue_l_per_kwh_it") / 1000,
        "calore_recuperabile_GWh": e_tot * g("frazione_calore_recuperabile"),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--parametri", default=str(RADICE / "scenari" / "pilota_energia.json"))
    ap.add_argument("--csv")
    ap.add_argument("--grafico")
    ap.add_argument("--demo", action="store_true")
    a = ap.parse_args()
    v = carica(Path(a.parametri), a.demo)
    risultati = {caso: calcola(v, caso) for caso in ("min", "base", "max")}
    chiavi = list(risultati["base"].keys())
    print("| Grandezza | min | base | max |\n|---|---|---|---|")
    for k in chiavi:
        print(f"| {k} | " + " | ".join(f"{risultati[c][k]:,.1f}" for c in ("min", "base", "max")) + " |")
    if a.csv:
        with open(a.csv, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["grandezza", "min", "base", "max"])
            for k in chiavi:
                w.writerow([k] + [round(risultati[c][k], 3) for c in ("min", "base", "max")])
    if a.grafico:
        try:
            import matplotlib
            matplotlib.use("Agg")
            import matplotlib.pyplot as plt
        except ImportError:
            sys.exit("matplotlib non installato")
        fig, ax = plt.subplots(figsize=(6, 3.5))
        casi = ["min", "base", "max"]
        ax.bar(casi, [risultati[c]["energia_totale_GWh"] for c in casi], color="#4c6a92")
        ax.set_ylabel("Energia totale (GWh/anno)")
        ax.set_title("Scenari di consumo annuo" + (" (DEMO)" if a.demo else ""))
        fig.tight_layout()
        fig.savefig(a.grafico, dpi=150)
        print(f"Grafico: {a.grafico}", file=sys.stderr)


if __name__ == "__main__":
    main()
