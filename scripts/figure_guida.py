#!/usr/bin/env python3
# Scopo: figure della guida divulgativa (guida/), semplificate rispetto a quelle del libro: schemi qualitativi e pochi
#        grafici con ordini di grandezza, senza etichette D/S/O. Nessun valore nuovo: i numeri vengono dai dati delle
#        figure del libro (dati/cap4_temperature.csv, dati/cap4_wue.csv, dati/cap8_atti.csv) o dalle schede citate.
# Input: valori riportati qui sotto con la fonte del registro in commento (F002, F025, F123, F126, F128, F129, F256,
#        F097, F008, F099, F111, F055, F110, F224, F225, F094, F096, F052, F021, F095).
# Output: guida/grafici/*.png (300 dpi, larghezza 11,7 cm).
# Uso: python3 scripts/figure_guida.py
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch, Rectangle, Polygon

R = pathlib.Path(__file__).resolve().parent.parent
OUT = R / "guida" / "grafici"
OUT.mkdir(parents=True, exist_ok=True)
for f in fm.findSystemFonts():
    if "IBMPlexSans" in f:
        fm.fontManager.addfont(f)
plt.rcParams.update({"font.family": ["IBM Plex Sans", "DejaVu Sans"], "font.size": 7})
INK, ACC, GRIGIO, CHIARO = "#1E2A38", "#C0561B", "#6B6B6B", "#E4DFD3"
ACQUA, ACC_T = "#3B6E8F", "#F6E3D6"
L = 11.7


def tela(alto):
    fig = plt.figure(figsize=(L / 2.54, alto / 2.54), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, L); ax.set_ylim(alto, 0); ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, s="", fc="white", ec=INK, lw=0.8, ls="-", size=6.6, weight="normal", color=INK):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.12", fc=fc, ec=ec, lw=lw, ls=ls))
    if s:
        ax.text(x + w / 2, y + h / 2, s, ha="center", va="center", fontsize=size, color=color,
                fontweight=weight, linespacing=1.3)


def fr(ax, a, b, color=INK, ls="-", lw=0.8):
    ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, ls=ls,
                                                    mutation_scale=7, shrinkA=0, shrinkB=0))


def tx(ax, x, y, s, size=6.4, ha="left", va="center", color=INK, weight="normal", style="normal"):
    ax.text(x, y, s, ha=ha, va=va, fontsize=size, color=color, fontweight=weight, style=style, linespacing=1.3)


def salva(fig, nome):
    fig.savefig(OUT / nome, dpi=300)
    plt.close(fig)
    print("ok", nome)


def grafico(alto, sx=0.30, dx=0.04, su=0.06, giu=0.20):
    fig = plt.figure(figsize=(L / 2.54, alto / 2.54), dpi=300)
    ax = fig.add_axes([sx, giu, 1 - sx - dx, 1 - su - giu])
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GRIGIO); ax.spines["bottom"].set_linewidth(0.6)
    ax.tick_params(axis="y", length=0, labelsize=6.6, colors=INK)
    ax.tick_params(axis="x", length=2, width=0.5, labelsize=6.2, colors=GRIGIO)
    return fig, ax


# ---------- 1.1 Che cosa c'è dentro un data center (schema) ----------
def cap1_componenti():
    fig, ax = tela(8.6)
    # edificio
    ax.add_patch(Rectangle((2.7, 1.7), 8.6, 4.6, fc="white", ec=INK, lw=1.0))
    tx(ax, 2.85, 1.95, "EDIFICIO", size=5.6, color=GRIGIO, weight="bold")
    # tetto: raffreddamento
    for i, x in enumerate((6.0, 7.7, 9.4)):
        box(ax, x, 0.95, 1.5, 0.6, "", fc=ACC_T, ec=ACC, size=5.8)
        for k in range(3):
            xx = x + 0.35 + k * 0.4
            ax.plot([xx, xx + 0.08, xx - 0.08, xx], [0.85, 0.65, 0.45, 0.25], color=ACC, lw=0.7)
    tx(ax, 5.85, 1.25, "impianti di\nraffreddamento", size=5.9, color=ACC, ha="right")
    tx(ax, 5.85, 0.4, "calore verso l'esterno", size=5.8, color=ACC, ha="right")
    # rete elettrica esterna
    box(ax, 0.2, 2.2, 1.9, 0.9, "rete elettrica\n(alta tensione)", fc=CHIARO, size=6.0)
    fr(ax, (2.1, 2.65), (3.0, 2.65))
    box(ax, 3.0, 2.25, 1.9, 0.8, "trasformatori\ne quadri", size=6.0)
    fr(ax, (4.9, 2.65), (5.5, 2.65))
    box(ax, 5.5, 2.25, 1.6, 0.8, "UPS\n(batterie)", size=6.0)
    fr(ax, (7.1, 2.65), (7.6, 3.4))
    # sala dei server con file di armadi
    ax.add_patch(Rectangle((7.6, 2.3), 3.5, 3.7, fc="#F4F5F6", ec=INK, lw=0.8))
    tx(ax, 9.35, 2.55, "sala dei server", size=6.2, ha="center", weight="bold")
    for r in range(3):
        for c in range(6):
            ax.add_patch(Rectangle((7.85 + c * 0.53, 3.0 + r * 0.9), 0.42, 0.62, fc=INK, ec=INK, lw=0.3))
    tx(ax, 9.35, 5.75, "armadi (rack) con server,\narchiviazione e apparati di rete", size=5.6, ha="center", color=GRIGIO)
    # calore dalla sala al raffreddamento
    fr(ax, (9.35, 2.3), (9.35, 1.6), color=ACC)
    fr(ax, (8.4, 2.3), (8.4, 1.6), color=ACC)
    # servizi
    box(ax, 4.3, 3.6, 3.0, 0.75, "impianti di servizio: luci,\nantincendio, sorveglianza", size=5.6, ec=GRIGIO)
    # gruppi elettrogeni in cortile
    for k in range(3):
        box(ax, 3.0 + k * 1.05, 6.9, 0.9, 0.55, "", fc=CHIARO)
    tx(ax, 4.55, 7.75, "gruppi elettrogeni a gasolio (cortile)", size=5.9, ha="center")
    fr(ax, (3.95, 6.9), (3.95, 3.05), ls="--")
    tx(ax, 2.9, 6.6, "se manca la rete", size=5.4, ha="right", color=GRIGIO, style="italic")
    # telecomunicazioni
    box(ax, 0.2, 4.6, 1.9, 0.9, "reti di\ntelecomunicazione", fc=CHIARO, size=6.0)
    ax.plot([2.1, 7.6], [5.05, 5.05], color=ACQUA, lw=0.9, ls=(0, (3, 1.5)))
    tx(ax, 2.9, 4.82, "fibra ottica", size=5.6, color=ACQUA)
    # legenda percorsi
    ax.plot([7.6, 8.1], [7.0, 7.0], color=INK, lw=0.8); tx(ax, 8.2, 7.0, "elettricità", size=5.6)
    ax.plot([7.6, 8.1], [7.35, 7.35], color=ACC, lw=0.8); tx(ax, 8.2, 7.35, "calore", size=5.6)
    ax.plot([7.6, 8.1], [7.7, 7.7], color=ACQUA, lw=0.9, ls=(0, (3, 1.5))); tx(ax, 8.2, 7.7, "dati", size=5.6)
    ax.plot([7.6, 8.1], [8.05, 8.05], color=INK, lw=0.8, ls="--"); tx(ax, 8.2, 8.05, "riserva", size=5.6)
    salva(fig, "cap1_componenti.png")


# ---------- 2.1 Linea del tempo 2024-2026 (eventi dal capitolo 2) ----------
EVENTI2 = [
    ("giu 2024", "UE", "In vigore il regolamento europeo sui dati dei data center"),
    ("giu 2025", "Italia", "Terna: richieste di allacciamento molto oltre il realizzabile"),
    ("ott 2025", "Italia", "Interesse strategico nazionale per il programma Vantage"),
    ("feb 2026", "Italia", "Decreto-legge: procedimento unico per i data center"),
    ("mag 2026", "Lombardia", "Il Consiglio regionale approva la legge sui data center"),
    ("giu 2026", "UE", "Proposta europea su cloud e IA: «zone di accelerazione»"),
    ("ago 2026", "Lombardia", "Delibere attuative della legge regionale"),
    ("ago 2026", "Italia", "Interesse strategico nazionale per il campus K2"),
    ("set 2026", "locale", "Prime notizie su un data center all'ex Cederna"),
    ("ott 2026", "locale", "Rete di comitati: sospendere le autorizzazioni"),
    ("nov 2026", "Italia", "Proposta di linee guida nazionali del ministero delle Imprese"),
    ("nov 2026", "Lombardia", "Approvate le modifiche alla legge regionale"),
]
LIV = {"UE": ("o", ACQUA), "Italia": ("s", INK), "Lombardia": ("D", ACC), "locale": ("^", GRIGIO)}


def cap2_linea_tempo():
    alto = 0.9 + 0.62 * len(EVENTI2) + 0.5
    fig, ax = tela(alto)
    y0 = 0.9
    ax.plot([2.0, 2.0], [y0 - 0.3, y0 + 0.62 * (len(EVENTI2) - 1) + 0.3], color=CHIARO, lw=1.6)
    for i, (d, liv, ev) in enumerate(EVENTI2):
        y = y0 + 0.62 * i
        m, c = LIV[liv]
        ax.plot(2.0, y, marker=m, color=c, ms=4.2, mec="white", mew=0.5)
        tx(ax, 1.7, y, d, size=6.2, ha="right", color=GRIGIO)
        tx(ax, 2.35, y, ev, size=6.5)
        tx(ax, 11.4, y, liv, size=5.8, ha="right", color=c, weight="bold")
    yl = 0.35
    x = 2.35
    for liv, (m, c) in LIV.items():
        ax.plot(x, yl, marker=m, color=c, ms=4, mec="white", mew=0.5)
        tx(ax, x + 0.2, yl, liv, size=5.8, color=c)
        x += 1.7
    salva(fig, "cap2_linea_tempo.png")


# ---------- 3.1 Che cosa dice il PUE ----------
# 1,2: valore del data center Microsoft a Milano nel 2025 (F256, PUE 1,17); 1,5: media mondiale dichiarata
# (Uptime Institute 2025, 1,54); circa 1,85: media autodichiarata di 288 siti europei nel 2017 (F126, 1,81-1,89).
PUE = [("un impianto efficiente\n(il data center Microsoft a Milano, 2025)", 1.2),
       ("media mondiale dichiarata\n(indagine Uptime Institute, 2025)", 1.5),
       ("media di siti europei\n(dati autodichiarati, 2017)", 1.85)]


def cap3_pue():
    fig, ax = grafico(4.6, sx=0.36, su=0.04, giu=0.24)
    for i, (et, v) in enumerate(PUE):
        y = len(PUE) - 1 - i
        ax.barh(y, 100, color=INK, height=0.55)
        ax.barh(y, (v - 1) * 100, left=100, color=ACC, height=0.55)
        ax.text(100 + (v - 1) * 100 + 3, y, f"PUE {str(v).replace('.', ',')}", va="center", fontsize=6.4, color=INK)
    ax.set_yticks(range(len(PUE))); ax.set_yticklabels([p[0] for p in PUE][::-1], fontsize=6.2)
    ax.set_xlim(0, 215); ax.set_xticks([0, 50, 100, 150, 200])
    ax.set_xlabel("kWh consumati in tutto per ogni 100 kWh che arrivano ai computer", fontsize=6.2, color=GRIGIO)
    ax.text(50, len(PUE) - 0.45, "ai computer", ha="center", fontsize=5.8, color=INK)
    ax.text(118, len(PUE) - 0.45, "raffreddamento e altro", ha="left", fontsize=5.8, color=ACC)
    ax.set_ylim(-0.5, len(PUE) - 0.2)
    salva(fig, "cap3_pue.png")


# ---------- 4.1 Le diverse potenze (schema) ----------
def cap4_potenze():
    fig, ax = tela(6.4)
    box(ax, 0.2, 1.9, 1.8, 1.0, "rete elettrica", fc=CHIARO)
    fr(ax, (2.0, 2.4), (3.0, 2.4))
    box(ax, 3.0, 1.9, 2.0, 1.0, "cabina e\ntrasformatori")
    fr(ax, (5.0, 2.4), (6.0, 2.4))
    box(ax, 6.0, 1.5, 2.0, 0.75, "raffreddamento,\nperdite, servizi", size=6.0)
    box(ax, 6.0, 2.55, 2.0, 0.75, "computer (IT)", fc=INK, color="white", weight="bold", size=6.2)
    box(ax, 2.8, 4.4, 2.4, 0.9, "motori di emergenza\n(gasolio)", fc=CHIARO, size=6.0)
    fr(ax, (4.0, 4.4), (4.0, 2.9), ls="--")
    # etichette delle potenze
    def chiave(x1, x2, y, testo, sotto):
        ax.plot([x1, x1, x2, x2], [y + 0.12, y, y, y + 0.12], color=ACC, lw=0.8)
        tx(ax, (x1 + x2) / 2, y - 0.3, testo, ha="center", size=6.4, weight="bold", color=ACC)
        tx(ax, (x1 + x2) / 2, y - 0.72, sotto, ha="center", size=5.7, color=GRIGIO)
    chiave(2.0, 3.0, 1.35, "potenza di connessione", "tetto chiesto al gestore della rete")
    ax.plot([5.3, 5.3, 8.3, 8.3], [3.55, 3.7, 3.7, 3.55], color=ACC, lw=0.8)
    tx(ax, 6.8, 4.0, "potenza prelevata", ha="center", size=6.4, weight="bold", color=ACC)
    tx(ax, 6.8, 4.38, "computer più tutto il resto", ha="center", size=5.7, color=GRIGIO)
    ax.plot([8.15, 8.3, 8.3, 8.15], [2.6, 2.6, 3.25, 3.25], color=ACC, lw=0.8)
    tx(ax, 8.45, 2.92, "potenza IT", size=6.4, weight="bold", color=ACC)
    tx(ax, 5.4, 4.85, "potenza termica", size=6.4, weight="bold", color=ACC)
    tx(ax, 5.4, 5.3, "calore del gasolio bruciato,\nin megawatt termici", size=5.7, color=GRIGIO)
    tx(ax, 8.6, 5.2, "Quattro grandezze diverse:\nnon si sommano e non\nsi confrontano tra loro.",
       size=6.0, style="italic")
    salva(fig, "cap4_potenze.png")


# ---------- 4.2 Prelievo, ingresso, consumo, scarico (schema) ----------
def cap4_acqua():
    fig, ax = tela(5.8)
    box(ax, 0.2, 1.0, 2.2, 0.8, "pozzo, fiume\no canale", fc=CHIARO, size=6.2)
    box(ax, 0.2, 3.2, 2.2, 0.8, "acquedotto", fc=CHIARO, size=6.2)
    box(ax, 4.6, 1.9, 2.6, 1.5, "data center", fc=INK, color="white", weight="bold", size=7)
    fr(ax, (2.4, 1.4), (4.6, 2.3), color=ACQUA)
    fr(ax, (2.4, 3.6), (4.6, 3.0), color=ACQUA)
    tx(ax, 3.2, 1.35, "prelievo", size=6.4, weight="bold", color=ACQUA)
    tx(ax, 3.05, 4.15, "acqua in ingresso:\ntutta quella che entra", size=6.0, color=ACQUA, ha="left")
    for k in range(3):
        xx = 5.4 + k * 0.5
        ax.plot([xx, xx + 0.1, xx - 0.1, xx], [1.8, 1.45, 1.1, 0.75], color=ACC, lw=0.8)
    tx(ax, 5.9, 0.45, "consumo: l'acqua che evapora e non torna", size=6.2, weight="bold", color=ACC, ha="center")
    fr(ax, (7.2, 2.65), (9.0, 2.65), color=ACQUA)
    box(ax, 9.0, 2.2, 2.5, 0.9, "scarico in falda,\ncanale o fognatura", fc=CHIARO, size=6.0)
    tx(ax, 7.3, 3.0, "restituita,\nspesso più calda", size=5.8, color=GRIGIO)
    tx(ax, 0.2, 5.2, "Un impianto può prelevare molto e consumare poco, o viceversa.", size=6.2, style="italic")
    salva(fig, "cap4_acqua.png")


# ---------- 5.1 Richieste di allacciamento per fase (F002, maggio 2025, circa 44 GW) ----------
FASI = [("solo richiesta", 6.8), ("soluzione tecnica definita", 24.2), ("progetto approvato", 11.9),
        ("contratto firmato", 0.8)]


def cap5_connessioni():
    fig, ax = grafico(4.4, sx=0.30, su=0.04, giu=0.22)
    for i, (et, v) in enumerate(FASI):
        y = len(FASI) - 1 - i
        ax.barh(y, v, color=ACC if et == "contratto firmato" else INK, height=0.55)
        lab = "meno di 1 GW" if v < 1 else f"circa {round(v)} GW"
        ax.text(v + 0.5, y, lab, va="center", fontsize=6.4, color=ACC if v < 1 else INK)
    ax.set_yticks(range(len(FASI))); ax.set_yticklabels([f[0] for f in FASI][::-1])
    ax.set_xlim(0, 30); ax.set_xticks([0, 10, 20, 30])
    ax.set_xlabel("gigawatt di potenza richiesta, Italia, metà 2025 (totale circa 44 GW)", fontsize=6.2, color=GRIGIO)
    salva(fig, "cap5_connessioni.png")


# ---------- 6.1 Acqua consumata in sito per tecnologia (dati/cap4_wue.csv: F128, F129) ----------
WUE = [("aria a secco", 0.0, 0.0), ("liquido con raffreddamento a secco", 0.0, 0.0),
       ("ibrido (evaporazione solo nei mesi caldi)", 0.3, 1.5), ("torre evaporativa", 2.0, 4.0)]


def cap6_tecnologie():
    fig, ax = grafico(4.2, sx=0.38, su=0.04, giu=0.24)
    for i, (et, a, b) in enumerate(WUE):
        y = len(WUE) - 1 - i
        if b == 0:
            ax.plot(0, y, marker="o", color=INK, ms=4)
            ax.text(0.15, y, "quasi zero", va="center", fontsize=6.2, color=INK)
        else:
            ax.plot([a, b], [y, y], color=ACQUA, lw=5, solid_capstyle="round")
    ax.set_yticks(range(len(WUE))); ax.set_yticklabels([w[0] for w in WUE][::-1])
    ax.set_xlim(-0.1, 4.3); ax.set_xticks([0, 1, 2, 3, 4]); ax.set_ylim(-0.6, len(WUE) - 0.5)
    ax.set_xlabel("litri d'acqua consumati per kWh di energia dei computer (studi americani)", fontsize=6.2,
                  color=GRIGIO)
    salva(fig, "cap6_tecnologie.png")


# ---------- 6.2 Temperature (dati/cap4_temperature.csv: F123) ----------
def cap6_temperature():
    fig, ax = grafico(3.8, sx=0.36, su=0.04, giu=0.26)
    ax.axvspan(45, 55, color=CHIARO, lw=0)
    ax.text(50, 1.62, "reti di teleriscaldamento", ha="center", fontsize=6.0, color=GRIGIO)
    ax.plot([25, 47], [1, 1], color=ACC, lw=5, solid_capstyle="round")
    ax.plot([50, 60], [0, 0], color=ACC, lw=5, solid_capstyle="round")
    ax.set_yticks([1, 0]); ax.set_yticklabels(["aria calda in uscita\n(raffreddamento ad aria)",
                                               "liquido in uscita\n(raffreddamento a liquido)"])
    ax.set_xlim(20, 65); ax.set_xticks([20, 30, 40, 50, 60]); ax.set_ylim(-0.5, 1.85)
    ax.set_xlabel("gradi Celsius", fontsize=6.2, color=GRIGIO)
    salva(fig, "cap6_temperature.png")


# ---------- 8.1 I due conti delle emissioni (schema) ----------
def cap8_conti():
    fig, ax = tela(5.6)
    box(ax, 0.2, 2.0, 2.2, 1.2, "elettricità\nconsumata\nnell'anno", fc=CHIARO, size=6.2)
    fr(ax, (2.4, 2.3), (3.4, 1.3)); fr(ax, (2.4, 2.9), (3.4, 3.9))
    box(ax, 3.4, 0.6, 4.2, 1.3, "per localizzazione\nconsumo × emissioni medie\ndella rete del luogo", size=6.0)
    box(ax, 3.4, 3.3, 4.2, 1.3, "di mercato\nenergia coperta da contratti = zero;\nil resto × «mix residuo»", size=6.0)
    # barre qualitative
    ax.add_patch(Rectangle((8.4, 0.6), 0.9, 1.3, fc=INK))
    ax.add_patch(Rectangle((8.4, 4.45), 0.9, 0.15, fc=INK))
    ax.plot([8.4, 9.3], [4.6, 4.6], color=INK, lw=0.6)
    tx(ax, 9.5, 1.25, "emissioni della rete\nattribuite al sito", size=5.9)
    tx(ax, 9.5, 4.2, "vicine a zero se\nquasi tutta l'energia\nè coperta da contratti", size=5.9)
    tx(ax, 0.2, 5.25, "Le due cifre rispondono a domande diverse e non si sottraggono.", size=6.2, style="italic")
    salva(fig, "cap8_conti.png")


# ---------- 9.1 Lavoro per fase (K2, cifre del proponente: F025) ----------
def cap9_lavoro():
    fig, ax = grafico(4.4, sx=0.10, su=0.10, giu=0.22)
    anni = range(1, 21)
    for a in anni:
        if a <= 4:
            ax.bar(a, 2000, color=ACC, width=0.75)
        else:
            ax.bar(a, 200, color=INK, width=0.75)
            ax.bar(a, 1300, bottom=200, color="none", edgecolor=GRIGIO, lw=0.5, ls="--", width=0.75)
    ax.text(2.5, 2120, "cantiere: circa 2.000\nunità di lavoro l'anno per 4 anni", ha="center", va="bottom",
            fontsize=6.0, color=ACC)
    ax.text(12.5, 1620, "esercizio: circa 200 addetti diretti (in scuro)\npiù circa 1.300 di indotto dichiarato (tratteggio)",
            ha="center", va="bottom", fontsize=6.0, color=INK)
    ax.set_xlim(0.3, 20.7); ax.set_ylim(0, 2800); ax.set_yticks([])
    ax.set_xticks([1, 5, 10, 15, 20]); ax.set_xlabel("anni dall'inizio del cantiere (esercizio: decenni)",
                                                    fontsize=6.2, color=GRIGIO)
    salva(fig, "cap9_lavoro.png")


# ---------- 10.1 Tappe delle regole (dati/cap8_atti.csv, eventi principali) ----------
ATTI = [  # (anno decimale, livello, etichetta)
    (2024.43, "UE", "regolamento sui dati\ndei data center in vigore"),
    (2024.6, "Italia", "linee guida per la\nvalutazione ambientale"),
    (2024.71, "Italia", "obbligo di pubblicare\ni dati (decreto)"),
    (2026.13, "Italia", "procedimento unico\n(decreto-legge)"),
    (2026.42, "Lombardia", "legge regionale\nsui data center"),
    (2026.58, "Lombardia", "delibere\nattuative"),
    (2026.72, "UE", "proposta di\n«etichetta»"),
    (2026.91, "Lombardia", "modifiche\nalla legge"),
    (2027.3, "UE", "standard minimi\n(proposta attesa)"),
]
RIGHE = {"UE": 1.5, "Italia": 3.2, "Lombardia": 4.9}


def cap10_atti():
    fig, ax = tela(7.0)
    x0, x1, a0, a1 = 2.0, 11.3, 2024.0, 2027.6
    X = lambda a: x0 + (a - a0) / (a1 - a0) * (x1 - x0)
    for liv, y in RIGHE.items():
        ax.plot([x0, x1], [y, y], color=CHIARO, lw=1.2)
        tx(ax, 0.2, y, liv, size=6.6, weight="bold", color=LIV[liv][1])
    for a in (2024, 2025, 2026, 2027):
        ax.plot([X(a), X(a)], [0.4, 6.0], color=CHIARO, lw=0.5, ls=":")
        tx(ax, X(a) + 0.05, 6.4, str(a), size=6.0, color=GRIGIO)
    usati = {}
    for a, liv, s in ATTI:
        y = RIGHE[liv]; m, c = LIV[liv]
        ax.plot(X(a), y, marker=m, color=c, ms=4.3, mec="white", mew=0.5)
        if s:
            k = usati.get(liv, 0); usati[liv] = k + 1
            dy = -0.45 if (liv == "UE" or k % 2 == 0) else 0.5
            tx(ax, X(a), y + dy, s, size=5.4, ha="center", va="bottom" if dy < 0 else "top")
    salva(fig, "cap10_atti.png")


# ---------- 10.2 Chi decide secondo la potenza termica dei motori (F099, F013, F043, F225) ----------
def cap10_competenze():
    fig, ax = tela(4.8)
    x0, x1 = 2.6, 11.4
    # scala non proporzionale: 0-50, 50-150, 150-300, oltre 300
    xs = [x0, 4.6, 6.8, 9.0, x1]
    for x in xs[1:-1]:
        ax.plot([x, x], [0.5, 3.9], color=GRIGIO, lw=0.5, ls=":", zorder=0)
    for x, s in zip(xs[1:-1], ("50", "150", "300")):
        tx(ax, x, 0.3, s, size=6.2, ha="center", color=GRIGIO)
    tx(ax, (x0 + x1) / 2, 4.4, "megawatt termici dei gruppi elettrogeni (scala non proporzionale)", size=6.0,
       ha="center", color=GRIGIO)
    tx(ax, 0.2, 1.3, "autorizzazione\nambientale", size=6.2, weight="bold")
    box(ax, xs[0], 0.85, xs[1] - xs[0] - 0.05, 0.9, "autorizzazioni\nsemplici o AUA", fc=CHIARO, size=5.8)
    box(ax, xs[1], 0.85, xs[3] - xs[1] - 0.05, 0.9, "AIA della Regione\n(guida il procedimento unico)", fc=ACC_T,
        ec=ACC, size=5.8)
    box(ax, xs[3], 0.85, xs[4] - xs[3], 0.9, "AIA dello Stato", fc=ACC_T, ec=ACC, size=5.8)
    tx(ax, 0.2, 2.95, "valutazione\nambientale", size=6.2, weight="bold")
    box(ax, xs[1], 2.5, xs[2] - xs[1] - 0.05, 0.9, "verifica di\nassoggettabilità", fc="white", size=5.8)
    box(ax, xs[2], 2.5, xs[4] - xs[2], 0.9, "valutazione d'impatto ambientale (VIA)\ndel Ministero dell'Ambiente",
        fc="white", size=5.8)
    tx(ax, xs[0] + 0.1, 2.95, "nessuna valutazione\nstatale prevista", size=5.6, color=GRIGIO)
    salva(fig, "cap10_competenze.png")


if __name__ == "__main__":
    for f in (cap1_componenti, cap2_linea_tempo, cap3_pue, cap4_potenze, cap4_acqua, cap5_connessioni,
              cap6_tecnologie, cap6_temperature, cap8_conti, cap9_lavoro, cap10_atti, cap10_competenze):
        f()
