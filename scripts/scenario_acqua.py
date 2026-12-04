#!/usr/bin/env python3
"""Scenari [S] sull'acqua diretta in sito e altri calcoli del capitolo 4.

Scopo: calcolare in modo ripetibile il consumo idrico DIRETTO di moduli ipotetici di potenza IT
       per quattro classi di raffreddamento (WUE a intervallo), il prelievo stimato dove la fonte
       da' un rapporto di consumo, i confronti con i prelievi potabili (F125) e con la soglia di
       grande derivazione (F121), e gli altri calcoli [S] citati nel capitolo 4.
       L'acqua indiretta (EWIF italiano) non e' calcolata: manca la fonte.
Input: scenari/capitolo_4_calcoli.json (sezione "parametri", con fonte di ciascun valore).
Output: lo stesso file, con i campi "risultati" di ogni calcolo riscritti (gli altri campi restano
        invariati); riepilogo a schermo.
Uso: python3 scripts/scenario_acqua.py
"""
import json
from pathlib import Path

R = Path(__file__).resolve().parent.parent
FILE = R / "scenari/capitolo_4_calcoli.json"

d = json.loads(FILE.read_text(encoding="utf-8"))
p = d["parametri"]
H = p["ore_anno"]["valore"]
SEC = p["secondi_anno"]["valore"]
PIT = p["potenza_IT_MW"]["valori"]
U = p["utilizzo"]
WUE = p["WUE_classi_L_per_kWh_IT"]
RC = p["rapporto_consumo"]
LOMB = p["prelievi_potabili_Lombardia_2024_m3"]["valore"]
ITA = p["prelievi_potabili_Italia_2024_m3"]["valore"]
PROCAP = p["prelievi_potabili_pro_capite_Italia_m3"]["valore"]
SOGLIA = p["soglia_grande_derivazione_altri_usi_l_s"]["valore"]


def e_it(mw, u):
    """Energia IT in GWh/anno."""
    return mw * H * u / 1000


def m3(mw, u, wue):
    """Consumo diretto in m3/anno (1 L/kWh x 1 GWh = 1.000 m3)."""
    return e_it(mw, u) * wue * 1000


def r0(x):
    return round(x)


def r2(x):
    return round(x, 2)


res = {}

res["C4-energia-IT"] = {
    f"{mw}_MW": {k: r2(e_it(mw, U[k])) for k in ("min", "centrale", "max")} | {"unita": "GWh/anno"}
    for mw in PIT
}

dir_ = {}
for mw in PIT:
    dir_[f"{mw}_MW"] = {}
    for cl, w in WUE.items():
        dir_[f"{mw}_MW"][cl] = {
            "minimo": r0(m3(mw, U["min"], w["min"])),
            "centrale_da": r0(m3(mw, U["centrale"], w["min"])),
            "centrale_a": r0(m3(mw, U["centrale"], w["max"])),
            "massimo": r0(m3(mw, U["max"], w["max"])),
            "unita": "m3/anno",
        }
res["C4-acqua-diretta"] = dir_

c117 = p["WUE_controllo_F117"]
res["C4-controllo-F117"] = {
    f"{mw}_MW": {k: r0(m3(mw, U["centrale"], c117[k])) for k in ("basso", "alto")} | {"unita": "m3/anno"}
    for mw in PIT
}

prel, quota, abit, port = {}, {}, {}, {}
for mw in PIT:
    k = f"{mw}_MW"
    prel[k], quota[k], abit[k], port[k] = {}, {}, {}, {}
    for cl in ("evaporativo_torre", "ibrido"):
        w, r = WUE[cl], RC[cl]
        v = {
            "centrale_da": m3(mw, U["centrale"], w["min"]) / r["max"],
            "centrale_a": m3(mw, U["centrale"], w["max"]) / r["min"],
            "massimo": m3(mw, U["max"], w["max"]) / r["min"],
        }
        prel[k][cl] = {a: r0(b) for a, b in v.items()} | {"unita": "m3/anno"}
        quota[k][cl] = {a: round(100 * b / LOMB, 3) for a, b in v.items()} | {"unita": "% dei prelievi potabili lombardi 2024"}
        abit[k][cl] = {a: r0(b / PROCAP) for a, b in v.items()} | {"unita": "abitanti equivalenti (150 m3/ab)"}
        port[k][cl] = {a: r2(b / SEC * 1000) for a, b in v.items()} | {
            "unita": "l/s medi annui",
            "soglia_l_s": SOGLIA,
        }
res["C4-prelievo-diretto"] = prel
res["C4-quota-potabile-Lombardia"] = quota
res["C4-abitanti-equivalenti"] = abit
res["C4-portata-media"] = port

rf = p["riempimento_iniziale_100MW_L"]
cent100 = dir_["100_MW"]
res["C4-riempimento"] = {
    "m3_min": rf["min"] / 1000,
    "m3_max": rf["max"] / 1000,
    "percento_del_consumo_annuo_centrale_ibrido_da_a": [
        r2(100 * rf["min"] / 1000 / cent100["ibrido"]["centrale_a"]),
        r2(100 * rf["max"] / 1000 / cent100["ibrido"]["centrale_da"]),
    ],
    "percento_del_consumo_annuo_centrale_evaporativo_da_a": [
        r2(100 * rf["min"] / 1000 / cent100["evaporativo_torre"]["centrale_a"]),
        r2(100 * rf["max"] / 1000 / cent100["evaporativo_torre"]["centrale_da"]),
    ],
}

pe = p["F117_PUE_per_EWIF"]
res["C4-F117-indiretta-su-diretta"] = {
    "alto": r2(pe["alto"] / c117["alto"]),
    "basso": r2(pe["basso"] / c117["basso"]),
    "unita": "volte",
}

av = p["F122_Avalon3"]
ore = av["energia_aggiuntiva_GWh"] * 1000 / av["potenza_termica_MWt"]
res["C4-F122-ore-equivalenti"] = {"ore": r0(ore), "frazione_anno": r2(ore / H)}

res["C4-quota-Lombardia-Italia"] = {"percento": round(100 * LOMB / ITA, 1)}

for c in d["calcoli"]:
    c["risultati"] = res[c["id"]]

FILE.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

for c in d["calcoli"]:
    print(c["id"])
    print(json.dumps(c["risultati"], ensure_ascii=False, indent=1))
