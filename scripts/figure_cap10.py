#!/usr/bin/env python3
# Scopo: figure del capitolo 10 (rassegna dei progetti) nello stile V2 (blocco VIS-10): righe per tipo di
#        prova; righe per grandezza di potenza; righe con un valore per campo. Conta righe, non somma MW.
# Input: scenari/capitolo_10_calcoli.json (chiavi C10-prova, C10-grandezze-potenza, C10-completezza).
# Output: report/grafici/cap10_{prova,potenza,completezza}.png (300 dpi, 11,7 cm), dati/cap10_*.csv.
import csv, json, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib import font_manager as fm

R = pathlib.Path(__file__).resolve().parent.parent
D_, G = R / "dati", R / "report" / "grafici"
for f in fm.findSystemFonts():
    if "Inter-" in f or "/Inter" in f:
        fm.fontManager.addfont(f)
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 7.2, "hatch.linewidth": 0.6})
INK, GRID, S = "#1E2A38", "#E4DFD3", "#B05E00"
L = 11.7
C = {c["id"]: c["risultati"] for c in json.load(open(R / "scenari/capitolo_10_calcoli.json", encoding="utf-8"))["calcoli"]}


def scrivi(n, testa, righe):
    with open(D_ / n, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(testa); w.writerows(righe)


def salva(fig, n):
    fig.savefig(G / n, dpi=300, facecolor="white"); plt.close(fig)


def barre(n, H, sx, righe, xlabel, piede, fondo=None):
    """righe: (etichetta, valore, piena)."""
    fig = plt.figure(figsize=(L / 2.54, H / 2.54), dpi=300)
    base, alto, dx = 1.55, 0.2, 0.9
    ax = fig.add_axes([sx / L, base / H, (L - sx - dx) / L, (H - base - alto) / H])
    massimo = fondo or max(v for _, v, _ in righe)
    for i, (_, v, piena) in enumerate(righe):
        if fondo:
            ax.barh(i, fondo, height=0.6, color=GRID, lw=0)
        ax.barh(i, v, height=0.6, color=S if piena else "white", edgecolor=S, lw=0.8,
                hatch=None if piena else "////")
        ax.text((fondo or v) + massimo * 0.015, i, str(v), va="center", fontsize=6.5, color=INK)
    ax.set_yticks(range(len(righe)), [r[0] for r in righe], fontsize=6.5, color=INK)
    ax.set_ylim(len(righe) - 0.5, -0.5); ax.set_xlim(0, massimo)
    ax.set_xlabel(xlabel, fontsize=6.5, color=INK)
    ax.tick_params(axis="x", labelsize=6.2, colors=INK, length=2); ax.tick_params(axis="y", length=0)
    for k in ("top", "right", "bottom"):
        ax.spines[k].set_visible(False)
    ax.spines["left"].set_color(INK)
    fig.text(0.1 / L, 0.12 / H, piede, fontsize=6.2, color=INK, ha="left", va="bottom")
    salva(fig, n)


# 1. Tipo di prova dello stato.
p = C["C10-prova"]["per_prova"]
assert sum(p.values()) == 33
prova = sorted(p.items(), key=lambda x: (x[0].startswith("non"), -x[1]))
scrivi("cap10_prova.csv", ["prova", "righe", "etichetta", "calcolo"], [(k, v, "S", "C10-prova") for k, v in prova])
barre("cap10_prova.png", 5.3, 4.2, [(k, v, not k.startswith("non")) for k, v in prova],
      "righe della rassegna (su 33) [S]", "Tratteggio: stato non verificato. Righe, non siti.")

# 2. Grandezza di potenza registrata: un quadratino per riga, senza MW.
g = C["C10-grandezze-potenza"]
gruppi = [("Potenza IT\n(dichiarata)", g["potenza_IT"], True), ("MWt gruppi\ndi emergenza", g["MWt_gruppi_emergenza"], True),
          ("MW di altro tipo\no non definiti", g["MW_altra_o_non_definita"], True), ("Nessuna cifra\ndi potenza", g["nessuna_potenza"], False),
          ("Potenza in\nprelievo", [], False)]
doppie = set(g["potenza_IT"]) & set(g["MW_altra_o_non_definita"])
assert doppie == {"P023"} and len({x for _, ids, _ in gruppi for x in ids}) == 33
scrivi("cap10_potenza.csv", ["grandezza", "righe", "id_progetto", "etichetta", "calcolo"],
       [(a.replace("\n", " "), len(ids), ";".join(ids), "S", "C10-grandezze-potenza") for a, ids, _ in gruppi])
PER, LATO, SX = 8, 0.86, 2.9  # quadratini per riga, passo orizzontale (cm), margine sinistro
passo, stacco = 0.52, 0.3
H = sum(max(1, -(-len(ids) // PER)) * passo + stacco for _, ids, _ in gruppi) + 0.7
fig = plt.figure(figsize=(L / 2.54, H / 2.54), dpi=300)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, L); ax.set_ylim(H, 0); ax.axis("off")
y = 0.15
for nome, ids, pieno in gruppi:
    nr = max(1, -(-len(ids) // PER))
    ax.text(0.1, y + nr * passo / 2, nome, va="center", fontsize=6.5, color=INK)
    ax.text(SX - 0.2, y + nr * passo / 2, str(len(ids)), va="center", ha="right", fontsize=8, fontweight="bold", color=INK)
    for i, x in enumerate(ids):
        px, py = SX + (i % PER) * LATO, y + (i // PER) * passo
        ax.add_patch(Rectangle((px, py + 0.05), LATO - 0.1, passo - 0.1, facecolor=S if pieno else "white",
                               edgecolor=S, lw=0.8))
        ax.text(px + (LATO - 0.1) / 2, py + passo / 2, x + ("*" if x in doppie else ""), ha="center", va="center",
                fontsize=5.8, color="white" if pieno else INK)
    y += nr * passo + stacco
    ax.plot([0.1, L - 0.1], [y - stacco / 2] * 2, color=GRID, lw=0.6)
ax.text(0.1, H - 0.12, "* P023 compare in due gruppi. Un quadratino è una riga, non una quantità di MW. [S]",
        va="bottom", fontsize=6.2, color=INK)
salva(fig, "cap10_potenza.png")

# 3. Righe con un valore, per campo.
c = C["C10-completezza"]
assert all(v["su"] == 33 for v in c.values())
comp = sorted(((k, v["righe_con_valore"]) for k, v in c.items()), key=lambda x: -x[1])
scrivi("cap10_completezza.csv", ["campo", "righe_con_valore", "su", "etichetta", "calcolo"],
       [(k, v, 33, "S", "C10-completezza") for k, v in comp])
barre("cap10_completezza.png", 6.6, 4.2, [(k, v, True) for k, v in comp],
      "righe con un valore registrato (su 33) [S]",
      "Fondo chiaro: le 33 righe. Un valore presente può non\nessere verificato su atti.", fondo=33)
