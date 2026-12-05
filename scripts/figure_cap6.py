#!/usr/bin/env python3
# Scopo: figure del capitolo 6 (emissioni) nello stile V2 (blocco VIS-6): matrice di ciò che le fonti permettono di
#        quantificare; fattori di emissione (media ISPRA e mix residuo AIB); quote sulle emissioni elettriche italiane.
# Input: testo di §6.2-§6.8 (F135, F142-F144, F151-F154) e scenari/capitolo_6_calcoli.json (C6-quote,
#        C6-Terna-2030). Nessun valore nuovo.
# Output: report/grafici/cap6_{conti,fattori,quote}.png (300 dpi, 11,7 cm), dati/cap6_{conti,fattori,quote}.csv.
import csv, json, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.markers import MarkerStyle

R = pathlib.Path(__file__).resolve().parent.parent
D_, G = R / "dati", R / "report" / "grafici"
for f in fm.findSystemFonts():
    if "Inter-" in f or "/Inter" in f:
        fm.fontManager.addfont(f)
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 7.2})
INK, GRID, D, S, O = "#1E2A38", "#E4DFD3", "#0F8A6A", "#B05E00", "#7B3F8C"
L = 11.7
J = {c["id"]: c["risultati"] for c in json.load(open(R / "scenari" / "capitolo_6_calcoli.json", encoding="utf-8"))["calcoli"]}

def scrivi(n, testa, righe):
    with open(D_ / n, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(testa); w.writerows(righe)

def salva(fig, n):
    fig.savefig(G / n, dpi=300, facecolor="white"); plt.close(fig)

def num(x, n):
    return f"{x:.{n}f}".replace(".", ",")

# 1. Matrice qualitativa: che cosa si può quantificare
righe = [
    ("Elettriche per localizzazione", "calcolato", "sito ipotetico,\nfattore medio", "t CO2", "[S] su [D]", "F135"),
    ("Elettriche di mercato", "parziale", "solo la quota\nnon coperta", "t CO2", "[S] su [D]", "F151 F021"),
    ("Gruppi elettrogeni: CO2", "non calcolato", "non calcolabile\ncon le fonti lette", "—", "—", "F152"),
    ("Gruppi: NOx e particolato", "parziale", "dichiarazioni per\ndue progetti", "t/anno o g/s", "[O]", "F142 F153"),
    ("Gas refrigeranti", "non calcolato", "nessuna quantità;\nsolo la regola UE", "—", "[D] regola", "F144"),
    ("Incorporate: edificio", "parziale", "ordine di grandezza\nda un caso USA", "t CO2eq", "[S] su [D]", "F154"),
    ("Incorporate: server", "parziale", "solo acceleratori\nTPU di Google", "kg CO2eq", "[O]", "F143")]
scrivi("cap6_conti.csv", ["voce", "stato", "descrizione", "unita", "etichetta", "fonti"],
       [(a, b, c.replace("\n", " "), d, e, f) for a, b, c, d, e, f in righe])
H = 7.0
fig = plt.figure(figsize=(L / 2.54, H / 2.54), dpi=300)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, L); ax.set_ylim(H, 0); ax.axis("off")
X = [0.1, 4.55, 5.0, 8.15, 10.05]
t = dict(ha="left", va="center", color=INK, linespacing=1.25)
for x, s in ((X[0], "Voce"), (X[2], "Che cosa c'è"), (X[3], "Unità"), (X[4], "Tipo")):
    ax.text(x, 0.3, s, fontweight="bold", fontsize=7, **t)
ax.plot([0.1, L - 0.1], [0.58, 0.58], color=INK, lw=0.7)
stile = {"calcolato": "full", "parziale": "left", "non calcolato": "none"}
def segno(x, y, stato):
    ax.plot([x], [y], marker=MarkerStyle("o", fillstyle=stile[stato]), ms=7, mfc=INK, mec=INK, mfcalt="white", mew=0.9, ls="none")
for j, (voce, stato, desc, un, et, _) in enumerate(righe):
    y = 0.98 + j * 0.75
    ax.text(X[0], y, voce, fontsize=6.7, **t)
    segno(X[1] + 0.1, y, stato)
    ax.text(X[2], y, desc, fontsize=6.4, **t); ax.text(X[3], y, un, fontsize=6.4, **t); ax.text(X[4], y, et, fontsize=6.4, **t)
    ax.plot([0.1, L - 0.1], [y + 0.375, y + 0.375], color=GRID, lw=0.6)
for x, stato, lab in ((0.25, "calcolato", "calcolato"), (2.6, "parziale", "parziale o solo dichiarato"), (7.4, "non calcolato", "nessuna quantità")):
    segno(x, 6.55, stato); ax.text(x + 0.28, 6.55, lab, fontsize=6.6, **t)
salva(fig, "cap6_conti.png")

def assi(H, sinistra, xmax, ticks, etichette, xlabel):
    fig = plt.figure(figsize=(L / 2.54, H / 2.54), dpi=300)
    ax = fig.add_axes([sinistra, 0.9 / H, 0.97 - sinistra, 1 - 1.05 / H])
    ax.set_xlim(0, xmax); ax.set_yticks(range(len(etichette)), etichette, color=INK, fontsize=6.7)
    ax.set_ylim(len(etichette) - 0.45, -0.55)
    ax.set_xticks(ticks); ax.set_xlabel(xlabel, color=INK, fontsize=6.9)
    ax.xaxis.grid(True, color=GRID, lw=0.6); ax.yaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GRID); ax.tick_params(length=0, colors=INK)
    return fig, ax

# 2. Fattori di emissione
fatt = [("ISPRA, consumato,\nItalia 2024", 192.6, "o", True, "F135"),
        ("ISPRA, consumato,\nItalia 2025 (preliminare)", 199.6, "o", False, "F135"),
        ("AIB, mix residuo,\nItalia 2025", 420.2, "s", True, "F151"),
        ("AIB, mix residuo,\nmedia europea 2025", 435.0, "s", False, "F151")]
scrivi("cap6_fattori.csv", ["voce", "gCO2_per_kWh", "etichetta", "fonte"], [(a.replace("\n", " "), v, "D", f) for a, v, _, _, f in fatt])
fig, ax = assi(4.4, 0.31, 520, range(0, 501, 100), [f[0] for f in fatt], "grammi di CO2 per kWh")
for i, (_, v, m, pieno, _) in enumerate(fatt):
    ax.plot([v], [i], m, ms=6, mfc=D if pieno else "white", mec=D, mew=1.2)
    ax.text(v + 12, i, (num(v, 1) if v != 435 else "435") + " [D]", va="center", color=INK, fontsize=6.7)
salva(fig, "cap6_fattori.png")

# 3. Quote sulle emissioni dell'elettricità italiana 2024
q = J["C6-quote"]["elettricita_Italia_2024"]
terna = J["C6-Terna-2030"]["percento_elettricita_Italia_2024"]
casi = [("Sito: minimo", q["min"], q["min_a"], "S"),
        ("Sito: 75 MW come prelievo", q["base_prelievo_da"], q["base_prelievo_a"], "S"),
        ("Sito: caso base", q["base_da"], q["base_a"], "S"),
        ("Sito: massimo", q["max_da"], q["max"], "S"),
        ("Tutti i data center 2030\n(previsione Terna)", terna[0], terna[1], "O")]
scrivi("cap6_quote.csv", ["caso", "percento_da", "percento_a", "etichetta", "calcolo", "fonti"],
       [(a.replace("\n", " "), lo, hi, "S" if e == "S" else "S su D (proiezione)", "C6-quote" if e == "S" else "C6-Terna-2030",
         "F135" if e == "S" else "F003 F135") for a, lo, hi, e in casi])
fig, ax = assi(5.0, 0.32, 4.4, range(0, 5), [c[0] for c in casi], "% delle emissioni dell'elettricità italiana 2024 (56,4 Mt CO2)")
for i, (_, lo, hi, e) in enumerate(casi):
    c = S
    ax.plot([lo, hi], [i, i], color=c, lw=2.2, marker="|", ms=7, mew=1.0)
    if e == "O":
        ax.plot([(lo + hi) / 2], [i], "D", ms=6, mfc="white", mec=S, mew=1.2)
        ax.text(lo - 0.12, i, f"{num(lo, 1)}-{num(hi, 1)}% [S su proiezione]", ha="right", va="center", color=INK, fontsize=6.7)
    else:
        n = 3 if hi < 0.1 else 2
        lab = f"circa {num(lo, n)}" if num(lo, n) == num(hi, n) else f"{num(lo, n)}-{num(hi, n)}"
        ax.text(hi + 0.08, i, lab + "% [S]", va="center", color=INK, fontsize=6.7)
salva(fig, "cap6_quote.png")
