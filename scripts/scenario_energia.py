#!/usr/bin/env python3
"""Scenari di consumo elettrico annuo di un sito data center (capitolo 3, Energia).

Scopo: trasformare i parametri con fonte in grandezze annue confrontabili con denominatori nazionali.
Input: scenari/pilota_energia.json (parametri: min, base, max, unita, fonte [lista o null], etichetta;
       i parametri con "escluso": true e i valori null non usati dal calcolo sono saltati).
Output: dati/scenari_energia.csv      min, base, max
        dati/sensibilita_energia.csv  un parametro per volta rispetto al base
        dati/griglia_energia.csv      tutte le combinazioni (27)
        dati/denominatori_energia.csv termini di confronto con fonti
        report/grafici/energia_scenari.png e energia_sensibilita.png (salvo --senza-grafici)
        tabella Markdown su stdout.

Formule (identità di contabilità):
  energia_it_GWh     = carico_it_mw * fattore_utilizzo * 8760 / 1000
  energia_totale_GWh = energia_it_GWh * pue
  quota              = energia_totale_GWh / consumo_riferimento_GWh   (sempre il valore base)
  potenza_media_MW   = energia_totale_GWh * 1000 / 8760
  prelievo_max_MW    = carico_it_mw * pue   (IT a pieno carico)
Lettura alternativa (le cifre Terna sono potenze in prelievo, non IT):
  energia_totale_GWh = carico_mw * fattore_utilizzo * 8760 / 1000   (senza PUE)
Gli scenari min e max combinano tutti gli estremi: casi limite, non casi probabili. Nessuna probabilità è assegnata.

Uso: python3 scripts/scenario_energia.py [--senza-grafici]
"""
import argparse
import csv
import itertools
import json
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
VARIABILI = ["carico_it_mw", "fattore_utilizzo", "pue"]
CASI = ["min", "base", "max"]
FONTE_DENOMINATORI = "consumo_riferimento_gwh_anno"


def carica(percorso: Path):
    par = json.loads(percorso.read_text(encoding="utf-8"))["parametri"]
    errori = []
    for k in VARIABILI + [FONTE_DENOMINATORI, "picco_nazionale_mw", "consumo_dc_italia_2030_twh_terna"]:
        p = par.get(k, {})
        if p.get("escluso") or any(p.get(c) is None for c in CASI):
            errori.append(f"{k}: valori mancanti")
        elif not p.get("fonte") and p.get("etichetta") != "S":
            errori.append(f"{k}: senza fonte e non dichiarato come ipotesi [S]")
    if errori:
        sys.exit("Parametri non utilizzabili: " + "; ".join(errori))
    return par


def calcola(carico, utilizzo, pue, riferimento, prelievo=False):
    """Con prelievo=True il carico è letto come potenza prelevata dalla rete (il PUE non si applica)."""
    e_it = carico * utilizzo * 8760 / 1000
    if prelievo:
        e_tot, e_it = e_it, e_it / pue
    else:
        e_tot = e_it * pue
    return {
        "energia_it_GWh": round(e_it, 1),
        "energia_totale_GWh": round(e_tot, 1),
        "quota_fabbisogno_nazionale_pct": round(100 * e_tot / riferimento, 3),
        "potenza_media_MW": round(e_tot * 1000 / 8760, 1),
        "prelievo_max_MW": round(carico if prelievo else carico * pue, 1),
    }


def scrivi_csv(percorso: Path, righe):
    percorso.parent.mkdir(parents=True, exist_ok=True)
    with open(percorso, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(righe[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(righe)


def numero(x, decimali=0):
    return f"{x:,.{decimali}f}".replace(",", "\u0000").replace(".", ",").replace("\u0000", ".")


def grafici(par, scenari, sensibilita, cartella: Path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    BLU, ARANCIO, TESTO, GRIGIO, GRIGLIA = "#2a78d6", "#eb6834", "#191919", "#666666", "#e5e5e5"
    plt.rcParams.update({"font.size": 9, "text.color": TESTO, "axes.labelcolor": GRIGIO,
                         "xtick.color": GRIGIO, "ytick.color": GRIGIO})
    cartella.mkdir(parents=True, exist_ok=True)
    rif = par[FONTE_DENOMINATORI]["base"]

    def pulisci(ax, asse):
        for lato in ("top", "right", "left", "bottom"):
            ax.spines[lato].set_visible(False)
        ax.grid(axis=asse, color=GRIGLIA, linewidth=0.6)
        ax.set_axisbelow(True)
        ax.tick_params(length=0)

    def testi(fig, titolo, sottotitolo, nota):
        fig.text(0.02, 0.965, titolo, fontsize=11.5, fontweight="bold", va="top")
        fig.text(0.02, 0.895, sottotitolo, fontsize=8.5, color=GRIGIO, va="top")
        fig.text(0.02, 0.02, nota, fontsize=7.5, color=GRIGIO, va="bottom", linespacing=1.5)

    # Grafico 1: tre scenari
    fig, ax = plt.subplots(figsize=(7, 4.4))
    nomi = [f"{n}\n{numero(par['carico_it_mw'][c])} MW · {numero(100 * par['fattore_utilizzo'][c])}% · PUE {numero(par['pue'][c], 2)}"
            for n, c in zip(("Minimo", "Base", "Massimo"), CASI)]
    valori = [r["energia_totale_GWh"] for r in scenari]
    barre = ax.bar(nomi, valori, color=BLU, width=0.45)
    for b, r in zip(barre, scenari):
        ax.annotate(f"{numero(r['energia_totale_GWh'])} GWh\n{numero(r['quota_fabbisogno_nazionale_pct'], 2)}% nazionale",
                    (b.get_x() + b.get_width() / 2, b.get_height()), xytext=(0, 3),
                    textcoords="offset points", ha="center", va="bottom", fontsize=8.5)
    ax.set_ylim(0, max(valori) * 1.2)
    ax.set_ylabel("GWh/anno")
    pulisci(ax, "y")
    testi(fig, "Consumo elettrico annuo di un sito data center: tre scenari",
          f"Quota sul fabbisogno elettrico italiano 2024 ({numero(rif / 1000, 1)} TWh) [F009, F003]",
          "Stime proprie [S]. Carico IT ancorato alle richieste di connessione [F002, F012]; PUE [F005, F008, F010];\n"
          "fattore di utilizzo: ipotesi, base come in LBNL [F019]. Minimo e massimo combinano tutti gli estremi (casi limite).")
    fig.tight_layout(rect=(0, 0.09, 1, 0.84))
    fig.savefig(cartella / "energia_scenari.png", dpi=200)
    plt.close(fig)

    # Grafico 2: sensibilità un parametro per volta
    base = scenari[1]["energia_totale_GWh"]
    etichette = {
        "fattore_utilizzo": f"Fattore di utilizzo\n{numero(100 * par['fattore_utilizzo']['min'])}%–{numero(100 * par['fattore_utilizzo']['max'])}% (base {numero(100 * par['fattore_utilizzo']['base'])}%)",
        "carico_it_mw": f"Carico IT\n{numero(par['carico_it_mw']['min'])}–{numero(par['carico_it_mw']['max'])} MW (base {numero(par['carico_it_mw']['base'])})",
        "pue": f"PUE\n{numero(par['pue']['min'], 2)}–{numero(par['pue']['max'], 2)} (base {numero(par['pue']['base'], 2)})",
        "lettura_potenza": "Potenza letta come\nprelievo, non IT",
    }
    righe = sorted(sensibilita, key=lambda r: r["ampiezza_GWh"])
    fig, ax = plt.subplots(figsize=(7, 4.2))
    for i, r in enumerate(righe):
        for chiave, colore, nome in (("valore_basso_GWh", BLU, "sotto il caso base"),
                                     ("valore_alto_GWh", ARANCIO, "sopra il caso base")):
            v = r[chiave]
            if abs(v - base) < 0.05:
                continue
            ax.barh(i, v - base, left=base, color=colore, height=0.5, label=nome)
            giu = v < base
            ax.annotate(numero(v), (v, i), xytext=(-4 if giu else 4, 0), textcoords="offset points",
                        ha="right" if giu else "left", va="center", fontsize=8.5)
    ax.axvline(base, color=TESTO, linewidth=0.8)
    ax.set_yticks(range(len(righe)), [etichette[r["parametro"]] for r in righe])
    ax.set_xlim(0, max(r["valore_alto_GWh"] for r in righe) * 1.12)
    ax.set_xlabel(f"GWh/anno (linea verticale: caso base, {numero(base)} GWh)")
    pulisci(ax, "x")
    manici, nomi_leg = ax.get_legend_handles_labels()
    unici = dict(zip(nomi_leg, manici))
    ax.legend(unici.values(), unici.keys(), frameon=False, loc="lower right", fontsize=8)
    testi(fig, "Quale ipotesi sposta di più il risultato",
          f"Un parametro per volta, gli altri al caso base. 1% del fabbisogno 2024 = {numero(rif / 100)} GWh [F009, F003]",
          "Stime proprie [S]. L'ampiezza di ogni barra dipende dall'intervallo scelto per quel parametro;\n"
          "quello del fattore di utilizzo è un'ipotesi (base come in LBNL [F019]).")
    fig.tight_layout(rect=(0, 0.09, 1, 0.84))
    fig.savefig(cartella / "energia_sensibilita.png", dpi=200)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--parametri", default=str(RADICE / "scenari" / "pilota_energia.json"))
    ap.add_argument("--senza-grafici", action="store_true")
    a = ap.parse_args()
    par = carica(Path(a.parametri))
    rif = par[FONTE_DENOMINATORI]["base"]
    base = {k: par[k]["base"] for k in VARIABILI}
    run = lambda v, **kw: calcola(v["carico_it_mw"], v["fattore_utilizzo"], v["pue"], rif, **kw)

    scenari = []
    for c in CASI:
        v = {k: par[k][c] for k in VARIABILI}
        scenari.append({"scenario": c, **v, **run(v)})

    e_base = run(base)["energia_totale_GWh"]
    sensibilita = []
    for k in VARIABILI:
        basso = run({**base, k: par[k]["min"]})["energia_totale_GWh"]
        alto = run({**base, k: par[k]["max"]})["energia_totale_GWh"]
        sensibilita.append({"parametro": k, "minimo": par[k]["min"], "massimo": par[k]["max"],
                            "valore_basso_GWh": basso, "valore_base_GWh": e_base, "valore_alto_GWh": alto,
                            "ampiezza_GWh": round(alto - basso, 1)})
    alt = run(base, prelievo=True)["energia_totale_GWh"]
    sensibilita.append({"parametro": "lettura_potenza", "minimo": "prelievo", "massimo": "IT",
                        "valore_basso_GWh": alt, "valore_base_GWh": e_base, "valore_alto_GWh": e_base,
                        "ampiezza_GWh": round(e_base - alt, 1)})

    griglia = []
    for combo in itertools.product(CASI, repeat=len(VARIABILI)):
        v = {k: par[k][c] for k, c in zip(VARIABILI, combo)}
        griglia.append({**v, **run(v)})

    terna = par["consumo_dc_italia_2030_twh_terna"]["base"] * 1000
    picco = par["picco_nazionale_mw"]["base"]
    previsione_2030 = par[FONTE_DENOMINATORI]["max"]
    denominatori = []
    for r in scenari:
        s = r["scenario"]
        denominatori += [
            {"scenario": s, "confronto": "fabbisogno nazionale 2024", "denominatore": rif, "unita": "GWh/anno",
             "quota_pct": r["quota_fabbisogno_nazionale_pct"], "fonti": "F009 F003"},
            {"scenario": s, "confronto": "fabbisogno nazionale previsto 2030", "denominatore": previsione_2030,
             "unita": "GWh/anno", "quota_pct": round(100 * r["energia_totale_GWh"] / previsione_2030, 3), "fonti": "F003"},
            {"scenario": s, "confronto": "consumo data center Italia previsto 2030 (Terna)", "denominatore": terna,
             "unita": "GWh/anno", "quota_pct": round(100 * r["energia_totale_GWh"] / terna, 2), "fonti": "F003"},
            {"scenario": s, "confronto": "punta di domanda di luglio 2026 (prelievo max del sito)", "denominatore": picco,
             "unita": "MW", "quota_pct": round(100 * r["prelievo_max_MW"] / picco, 3), "fonti": "F023"},
        ]

    dati = RADICE / "dati"
    for nome, righe in (("scenari", scenari), ("sensibilita", sensibilita),
                        ("griglia", griglia), ("denominatori", denominatori)):
        scrivi_csv(dati / f"{nome}_energia.csv", righe)
    for righe in (scenari, sensibilita, denominatori):
        print("\n| " + " | ".join(righe[0]) + " |\n|" + "---|" * len(righe[0]))
        for r in righe:
            print("| " + " | ".join(str(x) for x in r.values()) + " |")
    q = [r["energia_totale_GWh"] for r in griglia]
    print(f"\nGriglia: {len(q)} combinazioni, {min(q)}–{max(q)} GWh/anno")
    print(f"Media data center Terna 2030: {terna / 8760:.2f} GW continui")
    if not a.senza_grafici:
        grafici(par, scenari, sensibilita, RADICE / "report" / "grafici")


if __name__ == "__main__":
    main()
