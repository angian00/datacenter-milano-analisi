#!/usr/bin/env python3
# Scopo: figure del capitolo 2 nello stile V2 (blocco VIS-2): potenza IT rilevata e prevista in Italia (Figura 2.1)
#        e stime del consumo elettrico dei data center in Italia (Figura 2.2). Un grafico per grandezza, un solo asse.
# Input: valori e fonti dal testo del capitolo 2 (§2.3 e §2.6) e quote [S] da scenari/capitolo_2_calcoli.json
#        (C2-quote-2030-su-Terna, C2-quote-consumo-attuale); qui riportati come dati con ID fonte. Nessun valore nuovo.
# Output: report/grafici/cap2_{potenza_it,stime_consumi}.png (300 dpi, 11,7 cm) e dati/cap2_{potenza_it,stime_consumi}.csv.
# Stile: palette V2; il tipo dell'informazione si legge da colore, forma del segno ed etichetta.
import csv, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

R = pathlib.Path(__file__).resolve().parent.parent
for f in fm.findSystemFonts():
    if "Inter-" in f or "/Inter" in f:
        fm.fontManager.addfont(f)
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 7.2})
INK, GRID, D, O = "#1E2A38", "#E4DFD3", "#0F8A6A", "#7B3F8C"

def figura(nome, unita, testa, righe, alto, xmax, passo, xlabel):
    """righe: (gruppo, soggetto, min, max, segno, fonte, etichetta). segno: D, P (proiezione della fonte), O."""
    with open(R / "dati" / f"{nome}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["gruppo", "soggetto", f"min_{unita}", f"max_{unita}", "tipo", "fonte", "etichetta"])
        w.writerows((g, s.replace("\n", " "), lo, hi, "D (proiezione)" if k == "P" else k, fo, e.replace("\n", " "))
                    for g, s, lo, hi, k, fo, e in righe)
    fig = plt.figure(figsize=(11.7 / 2.54, alto / 2.54), dpi=300)
    ax = fig.add_axes([0.33, 0.85 / alto, 0.65, 1 - 1.0 / alto])
    y, prev, yt, yl, teste = 0.0, None, [], [], []
    for g, s, lo, hi, k, fo, e in righe:
        if g != prev:
            y += 0 if prev is None else 0.3
            teste.append((y, g)); y += 0.85
        c = O if k == "O" else D
        mk = {"D": "o", "P": "s", "O": "D"}[k]
        if hi > lo:
            ax.plot([lo, hi], [y, y], color=c, lw=1.8, zorder=3)
        ax.plot(sorted({lo, hi}), [y] * len({lo, hi}), mk, color="white" if k == "P" or hi > lo else c,
                mec=c, mew=1.3, ms=5, zorder=4, ls="none")
        ax.text(hi + xmax * 0.025, y, e, va="center", ha="left", color=INK, fontsize=6.8, linespacing=1.25)
        yt.append(y); yl.append(s); prev = g; y += 1.05
    ax.set_yticks(yt); ax.set_yticklabels(yl, color=INK, fontsize=6.8)
    ax.set_ylim(y - 0.45, -0.45)
    ax.set_xlim(0, xmax); ax.set_xticks(passo); ax.set_xticklabels([f"{v:g}".replace(".", ",") for v in passo])
    ax.set_xlabel(xlabel, color=INK, fontsize=7)
    ax.xaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GRID); ax.tick_params(length=0, colors=INK)
    for yy, g in teste:
        fig.text(0.015, fig.transFigure.inverted().transform(ax.transData.transform((0, yy)))[1], g,
                 color=INK, fontsize=7.2, fontweight="bold", va="center", ha="left",
                 bbox=dict(fc="white", ec="none", pad=0.5))
    fig.savefig(R / "report" / "grafici" / f"{nome}.png", dpi=300, facecolor="white")
    plt.close(fig)

# Figura 2.1: potenza IT (GW IT)
figura("cap2_potenza_it", "GW_IT", None, [
    ("Rilevata o punto di partenza", "Politecnico, fine 2025", 0.609, 0.609, "D", "F091", "0,609 [D]"),
    ("Rilevata o punto di partenza", "BCG, anno non indicato", 0.6, 0.6, "O", "F079", "0,6 [O]"),
    ("Previsioni al 2028", "Politecnico, «best case»", 1.483, 1.483, "P", "F091", "1,483 [D, proiez.]"),
    ("Previsioni al 2030", "BCG, tendenziale", 1.2, 1.2, "O", "F079", "1,2 [O]"),
    ("Previsioni al 2030", "BCG, «pieno potenziale»", 1.7, 1.9, "O", "F079", "1,7–1,9 [O]"),
    ("Previsioni al 2030", "QualEnergia", 1.4, 2.0, "O", "F090", "1,4–2,0 [O]"),
], 5.4, 2.8, [0, 0.5, 1.0, 1.5, 2.0], "GW IT (potenza delle apparecchiature informatiche)")

# Figura 2.2: consumo (TWh/anno), con quota sul fabbisogno nazionale
figura("cap2_stime_consumi", "TWh", None, [
    ("Stime attuali (anno non indicato)", "IDA, associazione", 0.5, 3.0, "O", "F009",
     "da 0,5 a «2-3 max» [O]\nminimo: 0,2% di 312 [S]"),
    ("Stime attuali (anno non indicato)", "BCG", 4.0, 4.0, "O", "F079", "4 [O]\ncirca 1,3% della domanda [O]"),
    ("Previsioni al 2030", "Terna", 11.0, 11.0, "P", "F003", "11 [D, proiez.]\n3,0% di 362 [S]"),
    ("Previsioni al 2030", "BCG", 10.0, 20.0, "O", "F079", "10–20 [O]\n2,8–5,5% di 362 [S]"),
    ("Previsioni al 2030", "QualEnergia", 14.0, 14.0, "O", "F090", "circa 14 [O]\n3,9% di 362 [S]"),
], 6.2, 34, [0, 5, 10, 15, 20], "TWh per anno")
print("ok")
