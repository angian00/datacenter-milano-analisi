#!/usr/bin/env python3
# Scopo: figure del capitolo 4 (acqua e calore) nello stile V2 (blocco VIS-4): schema prelievo/ingresso/consumo,
#        WUE diretto per classe, portata media del prelievo stimato contro la soglia, temperature del calore.
# Input: scenari/capitolo_4_calcoli.json (C4-portata-media, classi di WUE, controllo F117, soglia) e valori del
#        testo del capitolo (§4.2 e §4.7; F115, F117, F008, F057, F123). Nessun valore nuovo.
# Output: report/grafici/cap4_{grandezze,wue,portata,temperature}.png (300 dpi, 11,7 cm) e i dati/cap4_*.csv.
import csv, json, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch

R = pathlib.Path(__file__).resolve().parent.parent
D_, G = R / "dati", R / "report" / "grafici"
for f in fm.findSystemFonts():
    if "Inter-" in f or "/Inter" in f:
        fm.fontManager.addfont(f)
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 7.2, "hatch.linewidth": 0.7})
INK, GRID, D, S, ACC = "#1E2A38", "#E4DFD3", "#0F8A6A", "#B05E00", "#C0561B"
L = 11.7  # larghezza in cm
J = json.load(open(R / "scenari" / "capitolo_4_calcoli.json", encoding="utf-8"))
P = J["parametri"]

def scrivi(n, testa, righe):
    with open(D_ / n, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(testa); w.writerows(righe)

def it(v):
    return f"{v:.2f}".replace(".", ",")

def salva(fig, n):
    fig.savefig(G / n, dpi=300, facecolor="white"); plt.close(fig)

def grafico(alto, sinistra, basso, xmax, xlabel):
    fig = plt.figure(figsize=(L / 2.54, alto / 2.54), dpi=300)
    ax = fig.add_axes([sinistra, basso / alto, 0.97 - sinistra, 1 - (basso + 0.1) / alto])
    ax.set_xlim(0, xmax); ax.set_xlabel(xlabel, color=INK, fontsize=7)
    ax.xaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GRID); ax.tick_params(length=0, colors=INK)
    return fig, ax

def etichetta(ax, x, y, s, ha="left", size=6.7):
    ax.text(x, y, s, ha=ha, va="center", color=INK, fontsize=size, linespacing=1.3)

# 1. Schema: prelievo, ingresso, consumo e i due WUE (nessun valore)
scrivi("cap4_grandezze.csv", ["grandezza", "definizione", "tipo", "fonte"], [
    ("prelievo", "acqua estratta da fonti naturali", "D", "F117"),
    ("ingresso", "acqua immessa dal sistema di approvvigionamento; differisce dal prelievo per le perdite di rete", "D", "F117"),
    ("consumo", "ingresso meno scarichi", "D", "F117"),
    ("WUE EN 50600-4-9", "consumo / energia IT", "D", "F115"),
    ("WUE Reg. (UE) 2024/1364", "WIN (acqua in ingresso) / EIT", "D", "F008")])
fig = plt.figure(figsize=(L / 2.54, 6.4 / 2.54), dpi=300)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, L); ax.set_ylim(6.4, 0); ax.axis("off")

def box(x, y, w, h, s, ec=INK, lw=0.8):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.12", fc="white", ec=ec, lw=lw))
    etichetta(ax, x + w / 2, y + h / 2, s, "center", 6.8)

def freccia(a, b):
    ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.8, mutation_scale=7,
                                                    shrinkA=0, shrinkB=0))

box(0.1, 0.3, 2.8, 1.3, "Fonti naturali\n(falda, fiumi, laghi)")
box(4.4, 0.3, 2.8, 1.3, "Sistema di\napprovvigionamento")
box(8.8, 0.3, 2.8, 1.3, "Data center")
freccia((2.9, 0.95), (4.4, 0.95)); etichetta(ax, 3.65, 0.65, "prelievo", "center")
freccia((7.2, 0.95), (8.8, 0.95)); etichetta(ax, 8.0, 0.65, "ingresso", "center")
freccia((5.8, 1.6), (5.8, 2.4)); etichetta(ax, 5.95, 2.05, "perdite di rete")
box(6.7, 2.7, 2.3, 1.2, "Scarichi\n(acqua che torna)")
box(9.3, 2.7, 2.3, 1.2, "Consumo\n(per lo più\nevaporazione)", ec=ACC, lw=1.5)
freccia((9.4, 1.6), (7.85, 2.7)); freccia((10.45, 1.6), (10.45, 2.7))
etichetta(ax, 0.1, 3.2, "consumo = ingresso − scarichi")
box(0.1, 4.3, 5.6, 1.6, "WUE «europeo»\nReg. (UE) 2024/1364\nacqua in ingresso (WIN) / energia IT")
box(6.0, 4.3, 5.6, 1.6, "WUE «di consumo»\nnorma EN 50600-4-9\nconsumo / energia IT", ec=ACC, lw=1.5)
etichetta(ax, L / 2, 6.18, "I due indicatori hanno lo stesso nome e non si confrontano.", "center")
salva(fig, "cap4_grandezze.png")

# 2. WUE diretto per classe: intervalli [D]; la forma distingue il perimetro
W = P["WUE_classi_L_per_kWh_IT"]; C = P["WUE_controllo_F117"]
righe = [("A secco", W["secco"]["min"], W["secco"]["max"], "zero", "F128 F129"),
         ("Ibrido", W["ibrido"]["min"], W["ibrido"]["max"], "sintesi", "F129"),
         ("Liquido, torre a\ncircuito chiuso", W["liquido_torre_circuito_chiuso"]["min"],
          W["liquido_torre_circuito_chiuso"]["max"], "simulazione", "F128"),
         ("Torre evaporativa", W["evaporativo_torre"]["min"], W["evaporativo_torre"]["max"], "sintesi", "F129"),
         ("Esempio basso\n(rack a liquido)", C["basso"], C["basso"], "esempio", "F117"),
         ("Esempio alto (aria,\nrigetto evaporativo)", C["alto"], C["alto"], "esempio", "F117")]
scrivi("cap4_wue.csv", ["voce", "min_L_per_kWh_IT", "max_L_per_kWh_IT", "perimetro", "tipo", "fonte"],
       [(n.replace("\n", " "), lo, hi, k, "D", f) for n, lo, hi, k, f in righe])
fig, ax = grafico(6.2, 0.25, 0.9, 5.4, "WUE diretto (consumo), litri per kWh di energia IT [D]")
ys = [0, 1, 2, 3, 4.5, 5.5]
for y, (n, lo, hi, k, f) in zip(ys, righe):
    if k == "zero":
        ax.plot([0], [y], "|", color=D, ms=11, mew=2.5, clip_on=False)
        etichetta(ax, 0.12, y, "circa 0 (F128, F129)")
    elif k == "sintesi":
        ax.barh(y, hi - lo, left=lo, height=0.45, color=D)
        etichetta(ax, hi + 0.1, y, f"{it(lo)}-{it(hi)}\nsintesi USA")
    elif k == "simulazione":
        ax.barh(y, hi - lo, left=lo, height=0.45, color="white", edgecolor=D, lw=1.3)
        etichetta(ax, hi + 0.1, y, f"{it(lo)}-{it(hi)}\nsimulazione")
    else:
        ax.plot([lo], [y], "D", color="white", mec=D, mew=1.3, ms=5)
        etichetta(ax, lo + 0.12, y, f"{it(lo)}  esempio USA 2030")
ax.set_yticks(ys, [r[0] for r in righe], color=INK, fontsize=6.8); ax.set_ylim(6.0, -0.55)
ax.set_xticks([0, 1, 2, 3, 4], ["0", "1", "2", "3", "4"])
salva(fig, "cap4_wue.png")

# 3. Portata media annua del prelievo stimato, 100 MW IT [S], e soglia di grande derivazione [D]
calc = next(c for c in J["calcoli"] if c["id"] == "C4-portata-media")["risultati"]
soglia = P["soglia_grande_derivazione_altri_usi_l_s"]["valore"]
# Valori come nel testo del §4.9 e in C4-portata-media.
PORT = [("Torre evaporativa", 30.71, 79.37, 158.73, "31-79", "circa 159"),
        ("Ibrido", 5.95, 52.08, 104.17, "6-52", "circa 104")]
testo_json = json.dumps(calc)
assert all(str(v) in testo_json for r in PORT for v in r[1:4]), "valori diversi dal JSON"
scrivi("cap4_portata.csv", ["classe", "potenza_MW_IT", "min_l_s", "max_l_s", "estremo_l_s", "tipo", "fonte"],
       [(r[0], 100, r[1], r[2], r[3], "S", "F129 F019") for r in PORT]
       + [("soglia di grande derivazione", "", soglia, soglia, "", "D", "F121")])
fig, ax = grafico(4.4, 0.22, 0.9, 200, "litri al secondo, media annua; modulo ipotetico da 100 MW IT")
for y, (n, lo, hi, est, e1, e2) in enumerate(PORT):
    ax.barh(y, hi - lo, left=lo, height=0.42, color="white", edgecolor=S, hatch="////", lw=0.9)
    ax.plot([est], [y], "o", color="white", mec=S, mew=1.3, ms=5.5, zorder=4)
    etichetta(ax, lo, y - 0.38, f"{e1} [S], utilizzo 50%")
    etichetta(ax, est + 4, y, f"{e2} [S]\nestremo")
ax.axvline(soglia, color=INK, lw=1.0, ls=(0, (4, 2)))
etichetta(ax, soglia + 2, -0.75, "soglia 100 l/s [D]")
ax.set_yticks([0, 1], [r[0] for r in PORT], color=INK, fontsize=6.8); ax.set_ylim(1.45, -0.95)
salva(fig, "cap4_portata.png")

# 4. Temperature del calore dei data center e della mandata di rete [D]
T = [("Sistemi a liquido,\nritorno", 50, 60, "50-60 °C", "F123"),
     ("Aria di ritorno", 25, 47, "25-47 °C", "F123"),
     ("Un sito USA a liquido,\nacqua restituita", 38, 38, "circa 38 °C", "F057")]
scrivi("cap4_temperature.csv", ["voce", "min_C", "max_C", "tipo", "fonte"],
       [(r[0].replace("\n", " "), r[1], r[2], "D", r[4]) for r in T]
       + [("mandata delle reti di teleriscaldamento", 45, 55, "D", "F123")])
fig, ax = grafico(4.6, 0.26, 0.9, 80, "gradi Celsius [D]")
ax.set_xlim(20, 75)
ax.axvspan(45, 55, color=GRID, zorder=0)
etichetta(ax, 50, -0.7, "mandata di rete 45-55 °C", "center")
for y, (n, lo, hi, e, f) in enumerate(T):
    if hi > lo:
        ax.barh(y, hi - lo, left=lo, height=0.42, color=D)
    else:
        ax.plot([lo], [y], "o", color=D, ms=6)
    etichetta(ax, hi + 1, y, e)
ax.set_yticks(range(len(T)), [r[0] for r in T], color=INK, fontsize=6.8); ax.set_ylim(2.45, -0.95)
salva(fig, "cap4_temperature.png")
