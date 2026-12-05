#!/usr/bin/env python3
# Scopo: figure del capitolo 5 (territorio e suolo) nello stile V2 (blocco VIS-5): consumo di suolo 2024 e
#        superficie minima dei data center; matrice qualitativa delle definizioni dichiarate per sette siti.
# Input: valori del testo di §5.2 (F175, F176, F177), scenari/capitolo_5_calcoli.json (quote [S]) e tabella
#        di §5.3 (F177, F182, F188-F191). Nessun valore nuovo.
# Output: report/grafici/cap5_{suolo,definizioni}.png (300 dpi, 11,7 cm), dati/cap5_{suolo,definizioni}.csv.
import csv, json, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

R = pathlib.Path(__file__).resolve().parent.parent
D_, G = R / "dati", R / "report" / "grafici"
for f in fm.findSystemFonts():
    if "Inter-" in f or "/Inter" in f:
        fm.fontManager.addfont(f)
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 7.2})
INK, GRID, D, O = "#1E2A38", "#E4DFD3", "#0F8A6A", "#7B3F8C"
L = 11.7
J = {c["id"]: c["risultati"] for c in json.load(open(R / "scenari" / "capitolo_5_calcoli.json", encoding="utf-8"))["calcoli"]}
assert J["C5-dc-su-consumo-nazionale"]["valore"] == 0.44 and J["C5-lombardia-su-nazionale"]["quota_lombardia_pct"] == 10.0

def scrivi(n, testa, righe):
    with open(D_ / n, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(testa); w.writerows(righe)

def salva(fig, n):
    fig.savefig(G / n, dpi=300, facecolor="white"); plt.close(fig)

# 1. Suolo consumato 2024, ettari lordi
scrivi("cap5_suolo.csv", ["voce", "ettari", "limite", "quota_su_nazionale_pct", "tipo_valore", "tipo_quota", "fonte"], [
    ("Italia, consumo lordo 2024", 8370, "", "", "D", "", "F175"),
    ("Lombardia, consumo lordo 2024", 834, "", 10, "D", "S", "F175 F177"),
    ("Data center, interventi più significativi", 37, "minimo", 0.44, "D", "S", "F175 F176")])
fig = plt.figure(figsize=(L / 2.54, 4.2 / 2.54), dpi=300)
ax = fig.add_axes([0.25, 0.9 / 4.2, 0.72, 1 - 1.0 / 4.2])
ax.set_xlim(0, 9000); ax.set_ylim(2.55, -0.55)
ax.barh(0, 8370, height=0.42, color=D); ax.barh(1, 834, height=0.42, color=D)
ax.barh(2, 37, height=0.42, color="white", edgecolor=D, lw=1.0)
ax.annotate("", xy=(520, 2), xytext=(37, 2), arrowprops=dict(arrowstyle="-|>", color=D, lw=1.0, mutation_scale=8, shrinkA=0, shrinkB=0))
t = dict(va="center", color=INK, fontsize=6.7, linespacing=1.3)
ax.text(8200, 0, "8.370 ha [D]", ha="right", va="center", color="white", fontsize=6.7)
ax.text(1000, 1, "834 ha [D] · circa 10% del nazionale [S]", **t)
ax.text(680, 2, "almeno 37 ha [D] · circa 0,44%\ndel nazionale, limite inferiore [S]", **t)
ax.set_yticks([0, 1, 2], ["Italia", "Lombardia", "Data center, Italia\n(interventi più\nsignificativi)"], color=INK, fontsize=6.8)
ax.set_xticks([0, 2000, 4000, 6000, 8000], ["0", "2.000", "4.000", "6.000", "8.000"])
ax.set_xlabel("ettari di consumo di suolo lordo, 2024", color=INK, fontsize=7)
ax.xaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(GRID); ax.tick_params(length=0, colors=INK)
salva(fig, "cap5_suolo.png")

# 2. Matrice qualitativa: che cosa dichiarano le fonti
col = ["lotto o\nterreno", "cantiere", "SLP o sup.\nlorda", "non\nspecificata", "MWe", "MWt", "MW senza\ndefinizione", "non\nindicata"]
chiavi = ["sup_lotto_terreno", "sup_cantiere", "sup_SLP_lorda", "sup_non_specificata", "pot_MWe", "pot_MWt", "pot_MW_senza_definizione", "pot_non_indicata"]
siti = [("Settimo Milanese", (0, 1, 4, 5), "proponente", "O", "F182"),
        ("Segrate", (0, 2, 5), "blog di parte", "O", "F189"),
        ("Bornasco", (0, 7), "stampa", "D via stampa", "F188"),
        ("Arcene", (0, 2, 7), "stampa", "D via stampa", "F188"),
        ("Rozzano", (3, 7), "proponente", "O", "F190"),
        ("Lacchiarella", (3, 6), "stampa", "D via stampa", "F191"),
        ("Noviglio", (1, 7), "ente pubblico", "D", "F177")]
forme = {"proponente": ("s", O, O), "blog di parte": ("^", O, O), "stampa": ("o", "white", D), "ente pubblico": ("o", D, D)}
scrivi("cap5_definizioni.csv", ["sito", *chiavi, "tipo_fonte", "etichetta", "fonte"],
       [(n, *("si" if i in c else "" for i in range(8)), k, e, f) for n, c, k, e, f in siti])
H = 6.4
fig = plt.figure(figsize=(L / 2.54, H / 2.54), dpi=300)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, L); ax.set_ylim(H, 0); ax.axis("off")
xs = [2.9, 4.0, 5.05, 6.15, 7.45, 8.4, 9.65, 10.95]
c = dict(ha="center", va="center", color=INK, linespacing=1.25)
ax.text((xs[0] + xs[3]) / 2, 0.25, "Superficie dichiarata", fontsize=7.2, fontweight="bold", **c)
ax.text((xs[4] + xs[7]) / 2, 0.25, "Potenza dichiarata", fontsize=7.2, fontweight="bold", **c)
for x, s in zip(xs, col):
    ax.text(x, 0.85, s, fontsize=6.2, **c)
ax.plot([0.1, L - 0.1], [1.3, 1.3], color=INK, lw=0.7)
ax.plot([6.8, 6.8], [0.1, 4.95], color=INK, lw=0.7)
for j, (n, celle, k, e, f) in enumerate(siti):
    y = 1.6 + j * 0.52
    ax.text(0.1, y, n, ha="left", va="center", color=INK, fontsize=6.8)
    ax.plot([0.1, L - 0.1], [y + 0.26, y + 0.26], color=GRID, lw=0.6)
    m, fc, ec = forme[k]
    for i in celle:
        ax.plot([xs[i]], [y], m, mfc=fc, mec=ec, mew=1.2, ms=5.5)
for (k, lab), x, y in zip([("proponente", "proponente [O]"), ("blog di parte", "blog di parte [O]"),
                           ("stampa", "stampa [D via stampa]"), ("ente pubblico", "ente pubblico [D]")],
                          [0.3, 5.8, 0.3, 5.8], [5.45, 5.45, 5.95, 5.95]):
    m, fc, ec = forme[k]
    ax.plot([x], [y], m, mfc=fc, mec=ec, mew=1.2, ms=5.5)
    ax.text(x + 0.25, y, lab, ha="left", va="center", color=INK, fontsize=6.7)
salva(fig, "cap5_definizioni.png")
