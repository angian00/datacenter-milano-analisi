#!/usr/bin/env python3
# Scopo: figure del capitolo 3 (energia) nello stile V2 (blocco VIS-3). Sostituiscono nel capitolo le figure
#        energia_*.png del pilota, che scripts/scenario_energia.py continua a produrre come registro del pilota.
# Input: dati/scenari_energia.csv e dati/sensibilita_energia.csv (calcoli [S]); richieste per stadio a maggio 2025
#        dal testo del capitolo (§3.4, F002). Nessun valore nuovo.
# Output: report/grafici/cap3_{connessioni,scenari,sensibilita}.png (300 dpi, larghezza 11,7 cm)
#         e dati/cap3_{connessioni,scenari,sensibilita}.csv.
# Arrotondamento delle etichette: come nel testo (145 e 328 GWh).
import csv, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

R = pathlib.Path(__file__).resolve().parent.parent
D_, G = R / "dati", R / "report" / "grafici"
for f in fm.findSystemFonts():
    if "Inter-" in f or "/Inter" in f:
        fm.fontManager.addfont(f)
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 7.4})
INK, GRID, D, S = "#1E2A38", "#E4DFD3", "#0F8A6A", "#B05E00"

def leggi(n):
    with open(D_ / n, encoding="utf-8") as f:
        return list(csv.DictReader(f))

def scrivi(n, testa, righe):
    with open(D_ / n, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(testa); w.writerows(righe)

def figura(alto):
    return plt.subplots(figsize=(11.7 / 2.54, alto / 2.54), dpi=300)

def assi(ax, titolo_x):
    ax.xaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GRID); ax.tick_params(length=0, colors=INK)
    ax.set_xlabel(titolo_x, color=INK)

def salva(fig, n):
    fig.tight_layout(); fig.savefig(G / n, dpi=300, facecolor="white"); plt.close(fig)

def testo(ax, x, y, t, ha="left"):
    ax.text(x, y, t, va="center", ha=ha, color=INK, fontsize=7.2)

# 1. Richieste di connessione per stadio, maggio 2025 [D, F002]
CONN = [("Solo richiesta", 6.8, "6,8 GW"), ("Soluzione di connessione definita", 24.2, "24,2 GW"),
        ("Progetto approvato", 11.9, "11,9 GW"), ("Contratto firmato", 0.8, "circa 0,8 GW")]
scrivi("cap3_connessioni.csv", ["stadio", "GW", "data", "tipo", "fonte"],
       [(n, v, "maggio 2025", "D", "F002") for n, v, _ in CONN])
fig, ax = figura(4.6)
for i, (n, v, e) in enumerate(CONN):
    ax.barh(i, v, color=D, height=0.5); testo(ax, v + 0.4, i, e)
ax.set_yticks(range(len(CONN)), [c[0] for c in CONN]); ax.invert_yaxis(); ax.set_xlim(0, 30)
assi(ax, "GW richiesti, per stadio della pratica [D]")
salva(fig, "cap3_connessioni.png")

# 2. Tre scenari [S]
sc = leggi("scenari_energia.csv")
ETI = {"min": ("Minimo", "145 GWh"), "base": ("Base", "427 GWh"), "max": ("Massimo", "1.889 GWh")}
scrivi("cap3_scenari.csv", ["scenario", "carico_it_mw", "fattore_utilizzo", "pue", "energia_GWh", "tipo"],
       [(r["scenario"], r["carico_it_mw"], r["fattore_utilizzo"], r["pue"], r["energia_totale_GWh"], "S") for r in sc])
fig, ax = figura(4.6)
nomi = []
for i, r in enumerate(sc):
    n, e = ETI[r["scenario"]]; v = float(r["energia_totale_GWh"])
    ax.barh(i, v, color=S, height=0.5); testo(ax, v + 25, i, e)
    nomi.append(f"{n}: {r['carico_it_mw']} MW IT\nuso {round(100 * float(r['fattore_utilizzo']))}%, "
                f"PUE {float(r['pue']):.2f}".replace(".", ",", 1))
ax.set_yticks(range(len(sc)), nomi); ax.invert_yaxis(); ax.set_xlim(0, 2300)
ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, _: f"{x:,.0f}".replace(",", ".")))
assi(ax, "GWh per anno [S]")
salva(fig, "cap3_scenari.png")

# 3. Sensibilità: un parametro per volta [S]
se = {r["parametro"]: r for r in leggi("sensibilita_energia.csv")}
RIGHE = [("fattore_utilizzo", "Fattore di utilizzo\n30% – 100%", "256", "854"),
         ("carico_it_mw", "Carico IT\n50 – 140 MW", "285", "797"),
         ("pue", "PUE\n1,10 – 1,54", "361", "506")]
base = float(se["pue"]["valore_base_GWh"]); alt = float(se["lettura_potenza"]["valore_basso_GWh"])
scrivi("cap3_sensibilita.csv", ["parametro", "basso_GWh", "base_GWh", "alto_GWh", "tipo"],
       [(k, se[k]["valore_basso_GWh"], se[k]["valore_base_GWh"], se[k]["valore_alto_GWh"], "S")
        for k in ("fattore_utilizzo", "carico_it_mw", "pue", "lettura_potenza")])
fig, ax = figura(5.4)
for i, (k, _, lo, hi) in enumerate(RIGHE):
    a, b = float(se[k]["valore_basso_GWh"]), float(se[k]["valore_alto_GWh"])
    ax.plot([a, b], [i, i], color=S, lw=2)
    ax.plot([a, b], [i, i], "s", color="white", mec=S, mew=1.5, ms=5)
    testo(ax, a - 22, i, lo, "right"); testo(ax, b + 22, i, hi)
ax.plot([alt], [3], "D", color=S, ms=5.5); testo(ax, alt - 22, 3, "328", "right")
ax.axvline(base, color=INK, lw=0.8); testo(ax, base + 10, -0.65, "base 427")
ax.set_yticks(range(4), [r[1] for r in RIGHE] + ["75 MW letti\ncome prelievo"]); ax.set_ylim(3.5, -1)
ax.set_xlim(0, 1000)
ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, _: f"{x:,.0f}".replace(",", ".")))
assi(ax, "GWh per anno [S]")
salva(fig, "cap3_sensibilita.png")
print("ok")
