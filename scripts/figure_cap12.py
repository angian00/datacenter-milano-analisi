#!/usr/bin/env python3
# Scopo: figure del capitolo 12 (sintesi) nello stile V2 (blocco VIS-12): matrice dei tipi di prova per tema;
#        mappa delle condizioni sotto cui reggono due letture opposte. Nessuna grandezza è rappresentata.
# Input: dati/cap12_{prove,condizioni}.csv (trascritti dai §12.3 e dalla Tabella 12.2). Nessun valore nuovo.
# Output: report/grafici/cap12_{prove,condizioni}.png (300 dpi, 11,7 cm).
import csv, pathlib, textwrap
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
INK, GRID, ACC = "#1E2A38", "#E4DFD3", "#C0561B"
CD, CS, CO = "#0F8A6A", "#B05E00", "#7B3F8C"
L = 11.7

def leggi(n):
    return list(csv.DictReader(open(D_ / n, encoding="utf-8")))

def tela(H):
    fig = plt.figure(figsize=(L / 2.54, H / 2.54), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, L); ax.set_ylim(H, 0); ax.axis("off")
    return fig, ax

def salva(fig, n):
    fig.savefig(G / n, dpi=300, facecolor="white"); plt.close(fig)

def linea(ax, y, c=GRID, lw=0.6):
    ax.plot([0.1, L - 0.1], [y, y], color=c, lw=lw)

# 1. Matrice dei tipi di prova (forma e colore per tipo; pieno/vuoto/croce per presenza).
righe = leggi("cap12_prove.csv")
passo, y0 = 0.5, 1.05
H = y0 + passo * len(righe) + 1.15
fig, ax = tela(H)
xs = {"dato": 3.35, "stima": 4.7, "opinione": 6.2}
for k, t in (("dato", "Dato [D]"), ("stima", "Stima [S]"), ("opinione", "Opinione [O]")):
    ax.text(xs[k], 0.45, t, ha="center", va="center", fontsize=6.6, fontweight="bold", color=INK)
ax.text(0.1, 0.45, "Tema (§12.3)", va="center", fontsize=6.6, fontweight="bold", color=INK)
ax.text(7.35, 0.45, "Non si sa: punti aperti", va="center", fontsize=6.6, fontweight="bold", color=INK)
linea(ax, 0.75, INK, 0.8)
for i, r in enumerate(righe):
    y = y0 + passo * i
    ax.text(0.1, y, r["etichetta_breve"], va="center", fontsize=6.6, color=INK)
    for k, forma, c in (("dato", "o", CD), ("stima", "s", CS), ("opinione", "D", CO)):
        v = r[k]
        if v == "assente":
            ax.plot(xs[k], y, "x", ms=4.5, mec=INK, mew=0.9)
        else:
            ax.plot(xs[k], y, forma, ms=5, mec=c, mew=1, mfc="white" if v == "parziale" else c)
    a = r["punti_aperti"].split()
    ax.text(7.35, y, ", ".join(a) if a else "nessun codice nel §12.3", va="center", fontsize=6.3, color=INK)
    linea(ax, y + passo / 2)
y = y0 + passo * len(righe) + 0.15
for j, t in enumerate(("Segno pieno: presente nel §12.3 (per il dato: almeno una fonte primaria).",
                       "Segno vuoto: dato solo parziale (indagine di settore, ipotesi di terzi).",
                       "Croce: nessuna voce di quel tipo nel §12.3. Il numero di codici non misura",
                       "la gravità delle lacune.")):
    ax.text(0.1, y + 0.27 * j, t, va="center", fontsize=6.2, color=INK)
salva(fig, "cap12_prove.png")

# 2. Mappa delle condizioni: lettura A | dato che deciderebbe | lettura B (ordine della Tabella 12.2).
righe = leggi("cap12_condizioni.csv")
W = 3.65
X = (0.1, 4.025, 7.95)
INTER = 0.255

def righe_testo(s, n):
    return textwrap.wrap(s, n)

blocchi = []
for r in righe:
    a = (righe_testo(r["lettura_a"], 31), righe_testo("Regge se: " + r["regge_a"], 34))
    b = (righe_testo(r["lettura_b"], 31), righe_testo("Regge se: " + r["regge_b"], 34))
    c = righe_testo(r["dato_che_deciderebbe"], 34)
    n = max(len(a[0]) + len(a[1]), len(b[0]) + len(b[1]), len(c))
    blocchi.append((r["tema"], a, b, c, 0.5 + INTER * n + 0.2))
H = 0.75 + sum(x[-1] for x in blocchi) + 0.1
fig, ax = tela(H)
for x, t in zip(X, ("Lettura A", "Dato che deciderebbe", "Lettura B")):
    ax.text(x, 0.3, t, va="center", fontsize=6.8, fontweight="bold", color=INK)
y = 0.55
for tema, a, b, c, h in blocchi:
    linea(ax, y, INK, 0.8)
    ax.text(0.1, y + 0.26, tema.upper(), va="center", fontsize=6.4, fontweight="bold", color=ACC)
    for x, (tit, corpo) in ((X[0], a), (X[2], b)):
        for j, s in enumerate(tit):
            ax.text(x, y + 0.6 + INTER * j, s, va="center", fontsize=6.4, fontweight="bold", color=INK)
        for j, s in enumerate(corpo):
            ax.text(x, y + 0.6 + INTER * (len(tit) + j), s, va="center", fontsize=6.2, color=INK)
    ax.add_patch(plt.Rectangle((X[1] - 0.09, y + 0.43), W + 0.05, INTER * len(c) + 0.1, fc="white", ec=INK, lw=0.6, ls=(0, (3, 2))))
    for j, s in enumerate(c):
        ax.text(X[1], y + 0.6 + INTER * j, s, va="center", fontsize=6.2, color=INK)
    y += h
linea(ax, y, INK, 0.8)
salva(fig, "cap12_condizioni.png")
