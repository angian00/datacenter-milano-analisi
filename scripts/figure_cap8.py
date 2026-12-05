#!/usr/bin/env python3
# Scopo: figure del capitolo 8 (quadro normativo) nello stile V2 (blocco VIS-8): linea del tempo di atti e
#        scadenze; autorità per fascia di potenza termica; posizioni degli attori.
# Input: testo di §8.1-§8.9 e scenari/capitolo_8_calcoli.json. Nessun valore nuovo.
# Output: report/grafici/cap8_{atti,competenze,posizioni}.png (300 dpi, 11,7 cm), dati/cap8_*.csv.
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
INK, GRID, D, S, O = "#1E2A38", "#E4DFD3", "#0F8A6A", "#B05E00", "#7B3F8C"
L = 11.7
T = dict(ha="left", va="center", color=INK, linespacing=1.25)

def scrivi(n, testa, righe):
    with open(D_ / n, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(testa); w.writerows(righe)

def tela(H):
    fig = plt.figure(figsize=(L / 2.54, H / 2.54), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, L); ax.set_ylim(H, 0); ax.axis("off")
    return fig, ax

def salva(fig, n):
    fig.savefig(G / n, dpi=300, facecolor="white"); plt.close(fig)

# 1. Linea del tempo: righe in ordine di data (spaziatura non in scala), tre corsie, forma = stato.
segni = {"in vigore": ("o", True), "approvato, non riscontrato": ("o", False), "proposta": ("^", False),
         "annuncio": ("D", False), "documento di indirizzo": ("s", False), "scadenza o previsione": ("_", True)}
V, A, P, N, I, X = segni
atti = [("15/5/2024", "UE", "Direttiva 2023/1791: primo termine di pubblicazione", X, "[D] F097"),
        ("6/6/2024", "UE", "Reg. delegato 2024/1364 in vigore", V, "[D] F004, F008"),
        ("ago 2024", "Italia", "Linee guida MASE sulla valutazione ambientale", I, "[D] F099"),
        ("15/9/2024", "UE", "Regolamento: prima comunicazione", X, "[D] F008, F004"),
        ("17/9/2024", "Italia", "DL 131/2024 in vigore", V, "[S] F111"),
        ("16/11/2024", "Italia", "DL 131/2024: primo termine", X, "[S] F111"),
        ("15/5/2025", "UE", "Regolamento: comunicazione, poi annuale", X, "[D] F008, F004"),
        ("11/10/2025", "UE", "Termine di recepimento dell'art. 12", X, "[D] F097"),
        ("3/2/2026", "Italia", "ARERA 12/2026/R/eel, sperimentale", V, "[D] F107"),
        ("24/2/2026", "Italia", "Delega approvata dalla Camera (S. 1821)", P, "[D] F098, F110"),
        ("3/6/2026", "Lombardia", "L.R. 11/2026", V, "[D] F013"),
        ("3/8/2026", "Lombardia", "DGR XII/6645 e XII/6646", A, "[D via fonte sec.] F102, F103"),
        ("21/9/2026", "UE", "Schema di rating proposto", P, "[D] F095, F096"),
        ("circa 21/11/2026", "UE", "Rating: fine stimata del controllo", X, "[S] F095"),
        ("27/11/2026", "Italia", "MIMIT: proposta di linee guida inviata", N, "[D via stampa] F052"),
        ("30/11/2026", "Lombardia", "Modifiche alla L.R. 11/2026 votate", A, "[D via stampa] F021"),
        ("14/12/2026", "UE", "Standard minimi: chiude la consultazione", X, "[D] F095, F004"),
        ("28/2/2027", "Italia", "ARERA: termine dei contratti sperimentali", X, "[D] F107"),
        ("2° trim. 2027", "UE", "Standard minimi: proposta prevista", X, "[D] F095, F004"),
        ("2027", "UE", "Rating: prime etichette previste", X, "[D] F096")]
scrivi("cap8_atti.csv", ["data", "livello", "evento", "stato", "etichetta_e_fonti"], atti)
H = 14.6
fig, ax = tela(H)
corsie = {"UE": 2.15, "Italia": 2.78, "Lombardia": 3.55}
for px, s in ((0.1, "Data"), (4.0, "Atto, scadenza o previsione")):
    ax.text(px, 0.35, s, fontweight="bold", fontsize=6.6, **T)
for s, px in corsie.items():
    ax.text(px, 0.35, "Lomb." if s == "Lombardia" else s, fontweight="bold", fontsize=6.4, ha="center", va="center", color=INK)
    ax.plot([px, px], [0.65, 12.1], color=GRID, lw=0.8, zorder=0)
ax.plot([0.1, L - 0.1], [0.65, 0.65], color=INK, lw=0.7)

def segno(px, y, stato, col):
    m, pieno = segni[stato]
    ax.plot([px], [y], m, ms=9 if m == "_" else 5, mfc=col if pieno else "white", mec=col, mew=1.8 if m == "_" else 1.1)

y = 0.95
for k, (data, liv, ev, stato, et) in enumerate(atti):
    if data == "14/12/2026":
        ax.plot([0.1, L - 0.1], [y - 0.2, y - 0.2], color=INK, lw=0.7, ls=(0, (4, 3)))
        ax.text(L - 0.1, y - 0.04, "dopo lo stato di riferimento (dicembre 2026)", fontsize=5.8, ha="right", va="center", color=INK)
        y += 0.35
    col = S if et.startswith("[S]") else D
    ax.text(0.1, y, data, fontsize=6.2, **T)
    segno(corsie[liv], y, stato, col)
    ax.text(4.0, y - 0.11, ev, fontsize=6.3, **T)
    ax.text(4.0, y + 0.14, et, fontsize=5.6, **T)
    y += 0.55
assert y < 12.45, y
ax.plot([0.1, L - 0.1], [12.2, 12.2], color=INK, lw=0.7)
ax.text(0.1, 12.6, "Senza data nel capitolo: DL 21/2026, art. 8 (in vigore) [D] F055;\nCloud and AI Development Act (proposta) [D] F094.", fontsize=6.3, **T)
for k, stato in enumerate(segni):
    px, py = 0.25 + (k % 2) * 5.6, 13.15 + (k // 2) * 0.35
    segno(px, py, stato, INK); ax.text(px + 0.3, py, stato, fontsize=6.3, **T)
ax.text(0.1, 14.3, "Colore: verde [D], ocra [S]. Spaziatura delle righe non in scala.", fontsize=6.3, **T)
salva(fig, "cap8_atti.png")

def matrice(nome, colonne, larghezze, righe, H, coda=None):
    fig, ax = tela(H)
    for (px, _), s in zip(larghezze, colonne):
        ax.text(px, 0.4, s, fontweight="bold", fontsize=6.6, **T)
    ax.plot([0.1, L - 0.1], [0.8, 0.8], color=INK, lw=0.7)
    y = 0.8
    for r in righe:
        celle = ["\n".join(textwrap.fill(p, w, break_long_words=False) for p in c.split("\n"))
                 for c, (_, w) in zip(r, larghezze)]
        h = max(c.count("\n") + 1 for c in celle) * 0.28 + 0.24
        for (px, _), c in zip(larghezze, celle):
            ax.text(px, y + h / 2, c, fontsize=6.2, **T)
        y += h
        ax.plot([0.1, L - 0.1], [y, y], color=GRID, lw=0.6)
    if coda:
        ax.text(0.1, y + 0.35, coda, fontsize=6.3, **T); y += 0.6
    assert y < H, (nome, y)
    salva(fig, nome)

# 2. Autorità per fascia di potenza termica dei gruppi elettrogeni
comp = [("oltre 50 e fino a 150", "Regione Lombardia (competente tra 50 e 300 MWt) [D] F013, F043", "verifica di assoggettabilità a VIA, statale [D] F099", "Regione e Stato [S]"),
        ("oltre 150 e fino a 300", "Regione Lombardia [D] F013, F043", "VIA statale [D] F099", "Regione e Stato [S]"),
        ("oltre 300", "Stato [D] F013, F043", "VIA statale [D] F099", "Stato [S]")]
scrivi("cap8_competenze.csv", ["fascia_MWt", "AIA", "valutazione_ambientale", "livelli"], comp)
matrice("cap8_competenze.png", ["Fascia (MWt)", "AIA: autorità", "Valutazione ambientale", "Livelli coinvolti"],
        [(0.1, 22), (2.7, 27), (6.1, 24), (9.4, 15)], comp, 4.0,
        "Connessione oltre 220 kV: autorità del procedimento unico è la Regione\ninteressata (art. 8, comma 8) [D] F055.")

# 3. Posizioni degli attori e tipo di fonte (tutte [O])
pos = [("IDA", "procedimento unico; costi e garanzie per MW [F112, F106]", "sì [F112]", "● diretta"),
       ("Terna", "capacità riservata ai progetti maturi [F105]", "non indicato", "● diretta"),
       ("Assolombarda", "localizzare vicino alle reti esistenti [F015]", "non indicato", "● diretta"),
       ("Ministro Urso (MIMIT)", "regole uniformi nazionali [F052]", "sì [F052]", "○ stampa"),
       ("Legambiente Lombardia", "piano attuativo, VAS, alternative ai gruppi diesel [F113, F022]", "sì [F113]", "● diretta"),
       ("Rete Stop Data Center", "sospendere le autorizzazioni fino a un piano nazionale [F016]", "sì [F016]", "○ stampa"),
       ("Comitati del Milanese e del Lodigiano", "moratoria [F104]", "non indicato", "○ stampa"),
       ("Altri comitati", "studi di ricaduta degli inquinanti, valutazioni cumulative [F017]", "non indicato", "○ stampa"),
       ("Cgil Lombardia", "percorso di partecipazione [F104]", "non indicato", "○ stampa"),
       ("ANCI Lombardia", "strumenti, competenze e ruolo dei Comuni [F114]", "sì [F114]", "● diretta")]
scrivi("cap8_posizioni.csv", ["attore", "indirizzo_O", "quadro_nazionale_O", "fonte"], pos)
matrice("cap8_posizioni.png", ["Attore [O]", "Che cosa sostiene [O]", "Quadro nazionale [O]", "Fonte"],
        [(0.1, 21), (2.65, 40), (7.5, 18), (10.2, 11)], pos, 8.4)
