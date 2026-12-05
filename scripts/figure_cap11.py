#!/usr/bin/env python3
# Scopo: figure del capitolo 11 (scenari) nello stile V2 (blocco VIS-11): siti equivalenti alle previsioni 2030;
#        portata media di prelievo del sito ipotetico e soglia di 100 l/s; sensibilità a un parametro alla volta.
# Input: dati/cap11_{siti_equivalenti,tecnologie,sensibilita}.csv (generati da scenari_capitolo_11.py). Nessun valore nuovo.
# Output: report/grafici/cap11_{siti,portata,sensibilita}.png (300 dpi, 11,7 cm).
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
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 7.2})
INK, GRID, S = "#1E2A38", "#E4DFD3", "#B05E00"
L = 11.7

def leggi(n):
    return list(csv.DictReader(open(D_ / n, encoding="utf-8")))

def it(v, d=1):
    return f"{v:.{d}f}".replace(".", ",").replace("-", "−")

def telaio(H, sx, dx, base, alto, piede):
    fig = plt.figure(figsize=(L / 2.54, H / 2.54), dpi=300)
    ax = fig.add_axes([sx / L, base / H, (L - sx - dx) / L, (H - base - alto) / H])
    for k in ("top", "right", "bottom"):
        ax.spines[k].set_visible(False)
    ax.spines["left"].set_color(INK)
    ax.xaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
    ax.tick_params(axis="x", labelsize=6.2, colors=INK, length=2); ax.tick_params(axis="y", length=0)
    fig.text(0.1 / L, 0.1 / H, piede, fontsize=6.2, color=INK, ha="left", va="bottom")
    return fig, ax

def salva(fig, n):
    fig.savefig(G / n, dpi=300, facecolor="white"); plt.close(fig)

def punto(ax, x, y, forma, pieno):
    ax.plot(x, y, forma, ms=4.2, mfc=S if pieno else "white", mec=S, mew=0.9, ls="none", zorder=3)

# 1. Siti equivalenti alle previsioni di consumo al 2030 (scala logaritmica).
attori = {"10": "BCG, 10 TWh [O]", "11": "Terna, 11 TWh [D, proiezione]", "14": "QualEnergia, 14 TWh [O]", "20": "BCG, 20 TWh [O]"}
righe = leggi("cap11_siti_equivalenti.csv")
fig, ax = telaio(4.9, 3.1, 0.35, 1.7, 0.15,
                 "Cerchio pieno: caso base. Triangolo a destra: se ogni sito fosse come\n"
                 "il minimo; a sinistra: come il massimo. Scala logaritmica.")
for i, r in enumerate(righe):
    lo, base, hi = (float(r[k]) for k in ("siti_equivalenti_caso_max", "siti_equivalenti_caso_base", "siti_equivalenti_caso_min"))
    ax.plot([lo, hi], [i, i], color=S, lw=1)
    for x, forma, pieno in ((lo, "<", False), (base, "o", True), (hi, ">", False)):
        punto(ax, x, i, forma, pieno)
        ax.text(x, i - 0.22, it(x), ha="center", va="bottom", fontsize=6.2, color=INK)
ax.set_yticks(range(len(righe)), [attori[r["previsione_2030_TWh"]] for r in righe], fontsize=6.5, color=INK)
ax.set_xscale("log"); ax.set_xlim(4, 200); ax.set_ylim(len(righe) - 0.6, -0.7)
ax.set_xticks([5, 10, 20, 50, 100, 200], ["5", "10", "20", "50", "100", "200"]); ax.minorticks_off()
ax.set_xlabel("numero di siti ipotetici (consumo annuo) [S]", fontsize=6.5, color=INK)
salva(fig, "cap11_siti.png")

# 2. Portata media annua di prelievo del sito ipotetico, per tecnologia e caso, contro la soglia di 100 l/s.
tec = leggi("cap11_tecnologie.csv")
nomi = {"min": "50 MW, util. 0,3", "base": "75 MW, util. 0,5", "max": "140 MW, util. 1,0"}
voci = [(t, c) for t in ("evaporativo a torre", "ibrido") for c in ("min", "base", "max")]
pos = [0, 1, 2, 3.8, 4.8, 5.8]
fig, ax = telaio(6.2, 2.9, 0.35, 1.7, 0.45,
                 "Estremi: WUE e rapporto consumo/prelievo che danno il prelievo più\n"
                 "basso e più alto. Linea: soglia di grande derivazione, altri usi [D].")
for y, (t, c) in zip(pos, voci):
    r = next(x for x in tec if x["tecnologia"] == t and x["caso"] == c)
    a, b = float(r["portata_media_l_s_da"]), float(r["portata_media_l_s_a"])
    ax.plot([a, b], [y, y], color=S, lw=2.2, solid_capstyle="butt")
    ax.plot([a, b], [y, y], "|", color=S, ms=6, mew=1)
    ax.text(b + 3 if not 88 < b < 112 else 104, y, f"{it(a)}–{it(b)}", va="center", ha="left", fontsize=6.3, color=INK,
            bbox=dict(fc="white", ec="none", pad=0.6), zorder=3)
ax.axvline(100, color=INK, lw=0.9, ls=(0, (4, 2)))
ax.text(100, -1.25, "100 l/s", ha="center", va="center", fontsize=6.4, color=INK, clip_on=False)
for y, t in ((-0.75, "Evaporativo a torre"), (3.05, "Ibrido")):
    ax.text(3, y, t, fontsize=6.5, fontweight="bold", color=INK, va="center")
ax.set_yticks(pos, [nomi[c] for _, c in voci], fontsize=6.5, color=INK)
ax.set_xlim(0, 265); ax.set_ylim(6.35, -1.05)
ax.set_xlabel("portata media annua di prelievo, l/s [S]", fontsize=6.5, color=INK)
salva(fig, "cap11_portata.png")

# 3. Sensibilità dell'energia (identica per CO2 per localizzazione) a un parametro alla volta.
sens = {r["parametro"]: r for r in leggi("cap11_sensibilita.csv") if r["variabile"] == "energia"}
voci = [("utilizzo", "Utilizzo (0,3–1,0)"), ("carico IT", "Carico IT (50–140 MW)"), ("PUE", "PUE (1,10–1,54)"),
        ("potenza letta come prelievo", "Taglia letta come\nprelievo (non intervallo)")]
fig, ax = telaio(4.8, 3.2, 0.35, 1.6, 0.15,
                 "Zero: caso base (75 MW IT, utilizzo 0,5). L'ordine riflette l'ampiezza\n"
                 "degli intervalli scelti. Barra tratteggiata: cambio di definizione.")
for i, (k, _) in enumerate(voci):
    a, b = float(sens[k]["basso_pct_su_base"]), float(sens[k]["alto_pct_su_base"])
    pieno = k != "potenza letta come prelievo"
    for v in (a, b):
        if v:
            ax.barh(i, v, height=0.5, color=S if pieno else "white", edgecolor=S, lw=0.8, hatch=None if pieno else "////")
            ax.text(v + (2 if v > 0 else -2), i, ("+" if v > 0 else "") + it(v) + "%", va="center",
                    ha="left" if v > 0 else "right", fontsize=6.3, color=INK)
ax.axvline(0, color=INK, lw=0.9); ax.spines["left"].set_visible(False)
ax.set_yticks(range(len(voci)), [e for _, e in voci], fontsize=6.5, color=INK)
ax.set_xlim(-68, 128); ax.set_ylim(len(voci) - 0.5, -0.5)
ax.set_xlabel("variazione dell'energia annua sul caso base, % [S]", fontsize=6.5, color=INK)
salva(fig, "cap11_sensibilita.png")
