#!/usr/bin/env python3
# Scopo: figura di prova per il capitolo 2: stime del consumo elettrico dei data center in Italia, oggi e al 2030.
# Input: valori e fonti da scenari/capitolo_2_calcoli.json (calcoli C2-quote-2030-su-Terna, C2-quote-consumo-attuale)
#        e dal testo del capitolo; qui riportati come dati con ID fonte. Nessun valore nuovo.
# Output: report/grafici/cap2_stime_consumi.png (300 dpi) e dati/cap2_stime_consumi.csv.
# Stile: palette V2 (vedi scripts/prova_impaginazione.py); etichetta di tipo con colore e forma del segno.
import csv, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

R = pathlib.Path(__file__).resolve().parent.parent
for f in fm.findSystemFonts():
    if "Inter-" in f or "/Inter" in f:
        fm.fontManager.addfont(f)
plt.rcParams.update({"font.family": "Inter", "font.size": 8})
INK, GRID, D, O = "#1E2A38", "#E4DFD3", "#0F8A6A", "#7B3F8C"

# (gruppo, soggetto, min, max, tipo, fonte, etichetta a destra)
RIGHE = [
    ("Oggi (2024)", "IDA, associazione di settore", 0.5, 3.0, "O", "F009", "0,5 – 3 TWh (senza fonte)"),
    ("Oggi (2024)", "BCG", 4.0, 4.0, "O", "F079", "4 TWh · circa 1,3% della domanda"),
    ("Previsioni al 2030", "Terna, Piano di sviluppo", 11.0, 11.0, "D", "F003", "11 TWh · 3,0% di 362 TWh"),
    ("Previsioni al 2030", "BCG", 10.0, 20.0, "O", "F079", "10 – 20 TWh · 2,8 – 5,5%"),
    ("Previsioni al 2030", "QualEnergia", 14.0, 14.0, "O", "F090", "14 TWh · 3,9%"),
]
out = R / "dati" / "cap2_stime_consumi.csv"
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["gruppo", "soggetto", "min_TWh", "max_TWh", "tipo", "fonte", "etichetta"])
    w.writerows(RIGHE)

fig, ax = plt.subplots(figsize=(11.7 / 2.54, 6.2 / 2.54), dpi=300)
y = 0; yt = []; yl = []; heads = []
prev = None
for g, s, lo, hi, t, fnt, lab in RIGHE:
    if g != prev:
        y += 0.2 if prev is None else 0.9
        heads.append((y, g)); y += 0.9
    c = D if t == "D" else O
    if hi > lo:
        ax.plot([lo, hi], [y, y], color=c, lw=2, solid_capstyle="round", zorder=3)
        ax.plot([lo, hi], [y, y], "o", color="white", mec=c, mew=1.6, ms=5.5, zorder=4)
    else:
        ax.plot([lo], [y], "o" if t == "D" else "D", color=c, ms=6, zorder=4, mec="white", mew=1)
    ax.text(hi + 0.7, y, lab, va="center", ha="left", color=INK, fontsize=7.2)
    yt.append(y); yl.append(f"{s}  [{t}]"); prev = g; y += 1
ax.set_yticks(yt); ax.set_yticklabels(yl, color=INK, fontsize=7.4)
ax.invert_yaxis()
ax.set_xlim(0, 38); ax.set_xticks(range(0, 31, 5)); ax.set_xlabel("TWh per anno", color=INK, fontsize=7.4)
ax.xaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(GRID); ax.tick_params(axis="both", length=0, colors=INK)
for yy, g in heads:
    ax.text(-0.02, yy, g, color=INK, fontsize=7.6, fontweight="bold", va="center", ha="left", transform=ax.get_yaxis_transform())
    ax.axhline(yy + 0.45, color=GRID, lw=0.8, xmin=0, xmax=1)
fig.tight_layout()
fig.savefig(R / "report" / "grafici" / "cap2_stime_consumi.png", dpi=300, facecolor="white")
print("ok")
