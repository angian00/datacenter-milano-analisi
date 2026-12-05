#!/usr/bin/env python3
# Scopo: figure del capitolo 9 (Milano e Lombardia) nello stile V2 (blocco VIS-9): richieste di connessione
#        lombarde; stato delle righe lombarde della rassegna; richieste per provincia e righe della rassegna.
# Input: testo di §9.2-§9.3 e scenari/capitolo_9_calcoli.json. Nessun valore nuovo.
# Output: report/grafici/cap9_{richieste,stati,province}.png (300 dpi, 11,7 cm), dati/cap9_*.csv.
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
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 7.2, "hatch.linewidth": 0.6})
INK, GRID, D, S = "#1E2A38", "#E4DFD3", "#0F8A6A", "#B05E00"
L = 11.7

def scrivi(n, testa, righe):
    with open(D_ / n, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(testa); w.writerows(righe)

def it(v):
    return f"{v:g}".replace(".", ",")

def barre(nome, H, sx, dx, etichette, valori, stili, testi, xlabel, piede):
    fig = plt.figure(figsize=(L / 2.54, H / 2.54), dpi=300)
    base, alto = 1.55, 0.35
    ax = fig.add_axes([sx / L, base / H, (L - sx - dx) / L, (H - base - alto) / H])
    y = range(len(valori))
    for i, v, (colore, pieno, spess) in zip(y, valori, stili):
        ax.barh(i, v, height=spess, color=colore if pieno else "white", edgecolor=colore, lw=0.8,
                hatch=None if pieno else "////")
        ax.text(v + max(valori) * 0.015, i, testi[i], va="center", ha="left", fontsize=6.5, color=INK)
    ax.set_yticks(list(y), etichette, fontsize=6.5, color=INK)
    ax.set_ylim(len(valori) - 0.5, -0.5); ax.set_xlim(0, max(valori))
    ax.set_xlabel(xlabel, fontsize=6.5, color=INK)
    ax.tick_params(axis="x", labelsize=6.2, colors=INK, length=2); ax.tick_params(axis="y", length=0)
    for k in ("top", "right", "bottom"):
        ax.spines[k].set_visible(False)
    ax.spines["left"].set_color(INK)
    ax.xaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
    fig.text(0.1 / L, 0.12 / H, piede, fontsize=6.2, color=INK, ha="left", va="bottom")
    return fig, ax

def salva(fig, n):
    fig.savefig(G / n, dpi=300, facecolor="white"); plt.close(fig)

# 1. Richieste di connessione (GW in prelievo). Le due righe «di cui» non si sommano tra loro.
ric = [("Totale, mag 2025", 26.25, "188", "D", "F002"),
       ("Totale, nov 2026", 48.6, "316", "D via stampa", "F007"),
       ("di cui: corrispettivo di\nprogettazione accettato", 9, "", "D via stampa", "F007"),
       ("di cui: vicine alla\nconnessione finale", 1.6, "", "D via stampa", "F007")]
scrivi("cap9_richieste.csv", ["voce", "GW_prelievo", "pratiche", "etichetta", "fonte"], ric)
testi = [f"{it(v)} GW" + (f", {p} pratiche" if p else "") + f" [{e}]" for _, v, p, e, _ in ric]
fig, ax = barre("r", 5.3, 3.5, 4.4, [r[0] for r in ric], [r[1] for r in ric],
                [(D, True, 0.62), (D, False, 0.62), (D, False, 0.34), (D, False, 0.34)], testi,
                "GW in prelievo richiesti (Lombardia)",
                "Barra piena: documento di Terna; tratteggiata: Terna riferita dalla stampa.\n"
                "Nov 2026 / mag 2025: circa 1,85 volte [S].")
salva(fig, "cap9_richieste.png")

# 2. Stato delle righe lombarde della rassegna.
stati = [("annuncio", 8), ("istanza", 8), ("stato non verificato", 7), ("ipotesi", 3), ("cantiere", 1)]
assert sum(v for _, v in stati) == 27
_ds = [x for x in csv.DictReader(open(D_ / "progetti_data_center.csv", encoding="utf-8")) if x["regione"] == "Lombardia"]
_nomi = {"non verificato": "stato non verificato", "in costruzione": "cantiere"}
assert sorted(stati) == sorted((k, sum(_nomi.get(x["stato"], x["stato"]) == k for x in _ds)) for k, _ in stati)
assert len(_ds) == 27
scrivi("cap9_stati.csv", ["stato", "righe", "etichetta", "calcolo"], [(a, v, "S", "C9-conteggio-righe") for a, v in stati])
fig, ax = barre("s", 5.1, 2.8, 1.4, [a for a, _ in stati], [v for _, v in stati],
                [(S, True, 0.6)] * 5, [str(v) for _, v in stati], "righe della rassegna (27 lombarde) [S]",
                "Righe, non siti: programmi e siti si sovrappongono.")
salva(fig, "cap9_stati.png")

# 3. Richieste per provincia (maggio 2025) e righe della rassegna in colonna di testo.
prov = [("Milano", 12.93, "13"), ("Lodi", 2.94, "5"), ("Pavia", 2.93, "4"), ("Bergamo", 2.19, "nessuna"),
        ("Monza", 1.83, "nessuna"), ("Mantova", 1.3, "nessuna"), ("Brescia", 1.18, "3"),
        ("Cremona", 0.7, "nessuna"), ("Varese", 0.26, "nessuna")]
assert abs(sum(v for _, v, _ in prov) - 26.26) < 1e-9
scrivi("cap9_province.csv", ["provincia", "richieste_GW_D_F002", "righe_rassegna_S"], prov)
testi = [f"{it(v)}" + (" (circa 49% [S])" if p == "Milano" else "") for p, v, _ in prov]
fig, ax = barre("p", 7.3, 1.6, 2.3, [p for p, _, _ in prov], [v for _, v, _ in prov],
                [(D, True, 0.6)] * 9, testi, "GW in prelievo richiesti, maggio 2025 [D] (totale 26,25)",
                "A destra: righe della rassegna [S]; altre 2 righe sono programmi tra Milano e Lodi.")
ax.set_xlim(0, 15.5)
x = 1 + (2.3 - 0.9) / (L - 1.6 - 2.3)
tr = ax.get_yaxis_transform()
ax.text(x, -0.85, "Righe [S]", transform=tr, ha="center", va="center", fontsize=6.4, fontweight="bold", color=INK, clip_on=False)
for i, (_, _, n) in enumerate(prov):
    ax.text(x, i, n, transform=tr, ha="center", va="center", fontsize=6.5, color=INK, clip_on=False)
salva(fig, "cap9_province.png")
