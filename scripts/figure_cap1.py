#!/usr/bin/env python3
# Scopo: figure del capitolo 1 nello stile V2 (blocco VIS-1): due schemi qualitativi e un grafico a barre.
# Input: componenti e grandezze dal testo del capitolo (§1.4-1.6, fonti F008, F057, F061, F062, F064, F065, F067,
#        F068, F069); quote USA 2006 dalla tabella del §1.4 (F065). Nessun valore nuovo.
# Output: report/grafici/cap1_{componenti,quote2006,potenze}.png (300 dpi, larghezza 11,7 cm)
#         e dati/cap1_{componenti,quote2006,potenze}.csv.
import csv, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch, Rectangle

R = pathlib.Path(__file__).resolve().parent.parent
D_, G = R / "dati", R / "report" / "grafici"
for f in fm.findSystemFonts():
    if "Inter-" in f or "/Inter" in f:
        fm.fontManager.addfont(f)
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 7.2, "hatch.linewidth": 0.7})
INK, GRID, D, S, ACC = "#1E2A38", "#E4DFD3", "#0F8A6A", "#B05E00", "#C0561B"
L = 11.7  # larghezza in cm

def scrivi(n, testa, righe):
    with open(D_ / n, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(testa); w.writerows(righe)

def tela(alto):
    """Foglio con coordinate in centimetri, origine in alto a sinistra."""
    fig = plt.figure(figsize=(L / 2.54, alto / 2.54), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, L); ax.set_ylim(alto, 0); ax.axis("off")
    return fig, ax

def box(ax, x, y, w, h, t="", ec=INK, lw=0.8, ls="-", size=7.0, weight="normal", fc="white"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.12",
                                fc=fc, ec=ec, lw=lw, ls=ls))
    if t:
        ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", color=INK, fontsize=size,
                fontweight=weight, linespacing=1.35)

def freccia(ax, a, b, ls="-"):
    ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.8, ls=ls,
                                                    mutation_scale=7, shrinkA=0, shrinkB=0))

def t(ax, x, y, s, size=6.6, ha="left", weight="normal", color=INK):
    ax.text(x, y, s, ha=ha, va="center", color=color, fontsize=size, fontweight=weight, linespacing=1.35)

def salva(fig, n):
    fig.savefig(G / n, dpi=300, facecolor="white"); plt.close(fig)

# 1. Componenti e confini di EDC ed EIT (schema qualitativo, [S])
scrivi("cap1_componenti.csv", ["elemento", "dove", "tipo", "fonti"], [
    ("rete elettrica", "fuori dal sito", "S", ""),
    ("alimentazione e continuita (UPS)", "infrastruttura", "S", "F064 F065"),
    ("raffreddamento", "infrastruttura", "S", "F064"),
    ("illuminazione e sicurezza", "infrastruttura", "S", "F064"),
    ("server, reti, archiviazione", "sala computer", "S", "F008"),
    ("gruppi elettrogeni", "riserva nel sito", "S", "F061 F043"),
    ("calore in uscita", "fuori dal sito", "S", "F057"),
    ("EDC: energia totale del centro", "confine del sito", "S", "F008"),
    ("EIT: energia delle apparecchiature IT", "confine delle apparecchiature IT", "S", "F008")])
fig, ax = tela(6.6)
box(ax, 0.1, 2.5, 1.7, 1.0, "Rete\nelettrica")
box(ax, 2.4, 0.15, 9.2, 5.5, ec=INK, lw=1.1)
t(ax, 2.65, 0.5, "Data center (confine di EDC, energia totale)", 7.0, weight="bold")
t(ax, 2.75, 1.05, "Infrastruttura")
box(ax, 2.75, 1.35, 3.4, 1.0, "Alimentazione\ne continuità (UPS)")
box(ax, 2.75, 2.55, 3.4, 0.9, "Raffreddamento")
box(ax, 2.75, 3.65, 3.4, 0.9, "Illuminazione, sicurezza")
box(ax, 7.0, 1.35, 4.3, 3.2, ec=ACC, lw=1.5)
t(ax, 9.15, 1.75, "Sala computer", 7.0, "center", "bold")
t(ax, 9.15, 2.75, "Server\nReti\nArchiviazione", 7.0, "center")
t(ax, 9.15, 3.95, "confine di EIT,\nenergia IT", 6.6, "center", color=ACC)
freccia(ax, (1.8, 3.0), (2.4, 3.0))
freccia(ax, (6.15, 1.85), (7.0, 1.85))
box(ax, 2.75, 4.8, 3.4, 0.7, "Gruppi elettrogeni (riserva)", ls=(0, (4, 2)))
t(ax, 7.0, 5.15, "PUE = EDC / EIT", 7.4, weight="bold")
freccia(ax, (9.15, 5.65), (9.15, 6.2))
t(ax, 9.4, 6.1, "calore in uscita")
salva(fig, "cap1_componenti.png")

# 2. Quote del consumo, USA 2006 [F065]: infrastruttura [D], altre quote [S]
Q = [("Infrastruttura di sito\n(alimentazione e raffreddamento)", 50, "D"), ("Server, fascia volume", 34, "S"),
     ("Server, fascia media", 4, "S"), ("Server, fascia alta", 2, "S"), ("Archiviazione", 5, "S"), ("Rete", 5, "S")]
assert sum(q[1] for q in Q) == 100
scrivi("cap1_quote2006.csv", ["componente", "quota_pct", "base", "paese", "anno", "tipo", "fonte"],
       [(n.replace("\n", " "), v, "61,4 miliardi di kWh", "USA", 2006, k, "F065") for n, v, k in Q])
fig, ax = plt.subplots(figsize=(L / 2.54, 5.4 / 2.54), dpi=300)
for i, (n, v, k) in enumerate(Q):
    if k == "D":
        ax.barh(i, v, color=D, height=0.55)
    else:
        ax.barh(i, v, color="white", edgecolor=S, hatch="////", lw=0.9, height=0.55)
    ax.text(v + 0.8, i, f"{v}% [{k}]", va="center", color=INK, fontsize=7.2)
ax.set_yticks(range(len(Q)), [q[0] for q in Q]); ax.invert_yaxis(); ax.set_xlim(0, 60)
ax.xaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(GRID); ax.tick_params(length=0, colors=INK)
ax.set_xlabel("% di 61,4 miliardi di kWh, Stati Uniti, 2006", color=INK)
fig.tight_layout(); salva(fig, "cap1_quote2006.png")

# 3. Dove si applicano le grandezze di potenza (schema, nessun valore)
scrivi("cap1_potenze.csv", ["grandezza", "punto", "unita", "adottata_dal_libro", "fonte"], [
    ("potenza di connessione", "accesso alla rete di trasmissione", "MW", "si (P_rete)", "F069"),
    ("potenza disponibile", "punto di prelievo (distribuzione)", "kW", "no", "F067"),
    ("potenza impegnata", "punto di prelievo (distribuzione)", "non indicata", "no", "F067"),
    ("potenza prelevata", "punto di prelievo (distribuzione)", "non indicata", "no", "F067"),
    ("potenza totale della struttura", "intero sito", "non definita", "no", ""),
    ("domanda di potenza IT installata", "sala computer", "kW", "si (P_IT)", "F008"),
    ("carico nominale IT", "sala computer", "kW", "no", "F008"),
    ("potenza termica nominale", "impianto di combustione (gruppi)", "MWt", "solo gruppi e soglie ambientali", "F068"),
    ("potenza media standard (Terna)", "non dichiarato", "MW", "no", "F062")])
fig, ax = tela(8.4)
t(ax, 0.1, 0.25, "Accesso alla rete (due casi alternativi)", 7.0, weight="bold")
box(ax, 0.1, 0.55, 5.6, 1.75, ec=ACC, lw=1.5)
t(ax, 2.9, 0.9, "Rete di trasmissione", 7.0, "center", "bold")
t(ax, 2.9, 1.65, "potenza di connessione (MW)\n→ P_rete del libro", ha="center")
box(ax, 6.0, 0.55, 5.6, 1.75)
t(ax, 8.8, 0.9, "Punto di prelievo (distribuzione)", 7.0, "center", "bold")
t(ax, 8.8, 1.65, "potenza disponibile (kW)\npotenza impegnata\npotenza prelevata (quarto d'ora)", ha="center")
freccia(ax, (2.9, 2.3), (2.9, 2.95)); freccia(ax, (8.8, 2.3), (8.8, 2.95))
box(ax, 0.1, 2.95, 11.5, 3.55, lw=1.1)
t(ax, 0.35, 3.3, "Sito", 7.0, weight="bold")
box(ax, 0.35, 3.6, 5.1, 0.95, "potenza totale della struttura:\nnon definita nelle fonti lette", ls=(0, (1, 2)), size=6.6)
box(ax, 0.35, 5.0, 5.1, 1.25, "Gruppi elettrogeni\npotenza termica nominale (MWt)\nnon sommabile ai MW elettrici",
    ls=(0, (4, 2)), size=6.6)
box(ax, 6.0, 3.6, 5.35, 2.65, ec=ACC, lw=1.5)
t(ax, 8.67, 3.95, "Sala computer", 7.0, "center", "bold")
t(ax, 8.67, 4.75, "domanda di potenza IT installata (kW)\n→ P_IT del libro", ha="center")
t(ax, 8.67, 5.7, "carico nominale IT (kW)", ha="center")
box(ax, 0.1, 6.9, 11.5, 1.1, "«Potenza media standard» di Terna (oltre 100 MW):\ngrandezza non dichiarata, non collocabile nello schema",
    ls=(0, (1, 2)), size=6.6)
salva(fig, "cap1_potenze.png")
print("ok")
