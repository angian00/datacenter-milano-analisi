#!/usr/bin/env python3
# Scopo: figure del capitolo 7 (economia e lavoro) nello stile V2 (blocco VIS-7): periodi e natura delle cifre
#        sugli investimenti; matrice dei costi per MW; matrice delle cifre sull'occupazione.
# Input: testo di §7.2-§7.4 (F025, F041, F079, F091, F155-F157, F159, F161, F164-F166, F169) e
#        scenari/capitolo_7_calcoli.json. Nessun valore nuovo.
# Output: report/grafici/cap7_{investimenti,costi_mw,lavoro}.png (300 dpi, 11,7 cm),
#         dati/cap7_{investimenti,costi_mw,lavoro}.csv.
import csv, pathlib, textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle

R = pathlib.Path(__file__).resolve().parent.parent
D_, G = R / "dati", R / "report" / "grafici"
for f in fm.findSystemFonts():
    if "Inter-" in f or "/Inter" in f:
        fm.fontManager.addfont(f)
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 7.2, "hatch.linewidth": 0.6})
INK, GRID, D, S, O = "#1E2A38", "#E4DFD3", "#0F8A6A", "#B05E00", "#7B3F8C"
L = 11.7

def scrivi(n, testa, righe):
    with open(D_ / n, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(testa); w.writerows(righe)

def tela(H):
    fig = plt.figure(figsize=(L / 2.54, H / 2.54), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, L); ax.set_ylim(H, 0); ax.axis("off")
    return fig, ax

def salva(fig, n):
    fig.savefig(G / n, dpi=300, facecolor="white"); plt.close(fig)

T = dict(ha="left", va="center", color=INK, linespacing=1.25)

# 1. Investimenti: periodo coperto (asse degli anni) e natura della cifra; nessun asse degli importi.
# (voce, anno iniziale, anno finale compreso, importo, natura, etichetta, fonti)
inv = [("Italia, realizzati", 2023, 2024, "5 mld EUR", "realizzato", "D", "F155"),
       ("Italia, previsti", 2025, 2026, "10,1 mld EUR", "previsto", "D", "F155"),
       ("Lombardia, previsti", 2023, 2026, "8-12 mld EUR", "previsto", "D", "F155"),
       ("Italia, realizzati\n(Osservatorio, ott. 2026)", 2023, 2025, "10,5 mld EUR", "realizzato", "D", "F091"),
       ("Italia, realizzati\n(articolo gen. 2026)", 2023, 2025, "7 mld EUR", "realizzato", "D via stampa", "F156"),
       ("Italia, 2025 implicito", 2025, 2025, "circa 2 mld EUR", "derivato", "S", "C7-invest-2025-implicito"),
       ("Italia, annunci\n(83 progetti)", 2026, 2028, "25,4 mld EUR", "annunciato", "D via stampa", "F156"),
       ("BCG, capex aggiuntivo,\n«pieno potenziale»", None, 2030, "5-7 mld EUR, al 2030", "dichiarato", "O", "F079"),
       ("Sette programmi\nstrategici", None, None, "«oltre 25 mld EUR»", "dichiarato", "O", "F025")]
scrivi("cap7_investimenti.csv", ["voce", "anno_da", "anno_a", "importo", "natura", "etichetta", "fonte_o_calcolo"],
       [(a.replace("\n", " "), b or "", c or "", d, e, f, g) for a, b, c, d, e, f, g in inv])
H = 9.4
fig, ax = tela(H)
X0, PASSO = 3.55, 1.0  # 2023 inizia in X0; un anno = 1 cm
def x(anno): return X0 + (anno - 2023) * PASSO
for a in range(2023, 2031):
    ax.plot([x(a), x(a)], [0.5, 7.8], color=GRID, lw=0.6, zorder=0)
    ax.text(x(a) + PASSO / 2, 0.28, str(a), ha="center", va="center", color=INK, fontsize=6.7)
for j, (voce, da, a, imp, nat, et, _) in enumerate(inv):
    y = 0.9 + j * 0.8
    ax.text(0.1, y, voce, fontsize=6.5, **T)
    col = {"D": D, "D via stampa": D, "S": S, "O": O}[et]
    testo = f"{imp} [{et}]"
    if da:
        x0, x1 = x(da) + 0.03, x(a + 1) - 0.03
        stile = {"realizzato": dict(fc=col, ec=col), "previsto": dict(fc="white", ec=col, hatch="//////"),
                 "annunciato": dict(fc="white", ec=col, hatch="\\\\\\\\\\\\"), "derivato": dict(fc="white", ec=col, hatch="....")}[nat]
        ax.add_patch(Rectangle((x0, y - 0.24), x1 - x0, 0.22, lw=0.8, **stile))
        ax.text(x0, y + 0.17, testo, fontsize=6.3, **T)
    elif a:  # solo l'anno finale noto
        ax.plot([x(a)], [y - 0.13], "D", ms=5, mfc="white", mec=col, mew=1.1)
        ax.text(x(a) + 0.05, y + 0.17, testo, fontsize=6.3, ha="right", va="center", color=INK)
    else:
        ax.text(x(2023) + 0.1, y, testo + "\nnessun anno indicato: non collocata sull'asse", fontsize=6.3, **T,
                bbox=dict(fc="white", ec="none", pad=1.5))
yl = 8.25
for k, (lab, st) in enumerate((("realizzato", dict(fc=INK, ec=INK)), ("previsto", dict(fc="white", ec=INK, hatch="//////")),
                               ("annunciato", dict(fc="white", ec=INK, hatch="\\\\\\\\\\\\")), ("derivato da noi", dict(fc="white", ec=INK, hatch="....")))):
    px = 0.15 + k * 2.55
    ax.add_patch(Rectangle((px, yl - 0.11), 0.5, 0.22, lw=0.8, **st)); ax.text(px + 0.65, yl, lab, fontsize=6.5, **T)
ax.plot([0.4], [yl + 0.45], "D", ms=5, mfc="white", mec=INK, mew=1.1)
ax.text(0.8, yl + 0.45, "cifra riferita a un anno finale, inizio non indicato", fontsize=6.5, **T)
ax.text(0.15, yl + 0.9, "Le barre indicano gli anni coperti, non gli importi. Le cifre non si sommano.", fontsize=6.5, **T)
salva(fig, "cap7_investimenti.png")

def matrice(nome, colonne, larghezze, righe, H):
    """colonne: intestazioni; larghezze: (x, caratteri per riga); righe: tuple di celle di testo."""
    fig, ax = tela(H)
    for (px, _), s in zip(larghezze, colonne):
        ax.text(px, 0.35, s, fontweight="bold", fontsize=6.6, **T)
    ax.plot([0.1, L - 0.1], [0.7, 0.7], color=INK, lw=0.7)
    y = 0.7
    for r in righe:
        celle = ["\n".join(textwrap.fill(p, w, break_long_words=False) for p in c.split("\n"))
                 for c, (_, w) in zip(r, larghezze)]
        h = max(c.count("\n") + 1 for c in celle) * 0.28 + 0.24
        for (px, _), c in zip(larghezze, celle):
            ax.text(px, y + h / 2, c, fontsize=6.2, **T)
        y += h
        ax.plot([0.1, L - 0.1], [y, y], color=GRID, lw=0.6)
    assert y < H, (nome, y)
    salva(fig, nome)

# 2. Costi per MW: valori non confrontabili (nessun asse comune)
costi = [("Milano, costo di costruzione", "9,79 mln USD/MW (9,79 USD/W)", "costruzione; perimetro e anno non indicati", "non definito", "[D via stampa] F165"),
         ("Stati Uniti, sviluppo greenfield (2026)", "17,6 mln USD/MW", "costo di sviluppo; perimetro non letto", "non definito", "[D] F166"),
         ("Campus K2", "13,3-17,7 mln EUR/MW", "investimento dichiarato; apparati IT inclusi o no: non noto", "300 o 400 MW; IT o allacciamento: non noto", "[S] su [O] F025, F169"),
         ("BCG, al 2030", "7,1-14 mln EUR/MW IT", "capex «aggiuntivo»; base non dichiarata", "0,5-0,7 GW IT aggiuntivi", "[S] su [O] F079")]
col = ["Caso", "Valore", "Che cosa conta il costo", "Quale MW", "Tipo e fonte"]
scrivi("cap7_costi_mw.csv", ["caso", "valore", "perimetro_costo", "definizione_MW", "tipo_e_fonte"], costi)
matrice("cap7_costi_mw.png", col, [(0.1, 19), (2.5, 18), (4.75, 24), (7.65, 18), (9.9, 13)], costi, 4.5)

# 3. Lavoro: fase, componenti, unità, orizzonte
lav = [("K2: cantiere", "circa 2.000 ULA per 4 anni; oppure «fino a 8.000 occupati a tempo pieno»", "ULA; occupati", "cantiere; componenti non indicate", "4 anni", "[O] F025, F169"),
       ("K2: esercizio", "circa 200 diretti; circa 1.300 indotto", "addetti", "esercizio; diretti, indotto", "non indicato", "[O] F025, F169"),
       ("Opera (60 MW)", "«400 posti di lavoro»", "posti", "fase e componenti non indicate", "non indicato", "[D via stampa] F041"),
       ("IDA, Italia: esercizio", "circa 26.000: 11.900 diretti, circa 11.000 indiretti, circa 3.000 indotti", "FTE ricorrenti", "esercizio; diretti, indiretti, indotti", "al 2036", "[O] F161"),
       ("IDA, Italia: cantiere", "circa 20.000", "FTE annui medi", "progettazione e costruzione", "fino al 2036", "[O] F161"),
       ("TEHA con A2A, Italia", "77.000 (base); 150.000 («pieno potenziale»)", "addetti", "fasi non distinte; diretti, indiretti, indotti", "al 2035", "[O] F157"),
       ("JLARC, Virginia", "circa 39.400 diretti (35.000 cantiere, 4.400 esercizio); circa 74.000 con indiretti e indotti", "posti (modello IMPLAN)", "cantiere ed esercizio; diretti e totale", "FY23", "[D] F164"),
       ("PwC per DCC, Stati Uniti", "1.005.080 diretti; 4.490.020 indiretti e indotti", "posti, non FTE", "fasi non distinte; diretti, indiretti, indotti", "2024", "[O] F159")]
scrivi("cap7_lavoro.csv", ["soggetto", "cifra", "unita", "fase_componenti", "orizzonte", "tipo_e_fonte"], lav)
matrice("cap7_lavoro.png", ["Soggetto", "Cifra", "Unità", "Fase e componenti", "Orizzonte", "Tipo e fonte"],
        [(0.1, 14), (1.95, 25), (4.85, 13), (6.5, 18), (8.7, 11), (10.05, 12)], lav, 9.6)
