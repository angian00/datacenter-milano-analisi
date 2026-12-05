#!/usr/bin/env python3
"""Scenari [S] di emissioni elettriche e altri calcoli del capitolo 6 (emissioni e bilancio climatico).

Scopo: calcolare in modo ripetibile le emissioni di CO2 (non CO2eq) attribuite al consumo elettrico del
       sito ipotetico del capitolo 3, con due grandezze tenute separate:
       - per localizzazione: energia consumata x fattore medio nazionale sul consumato [F135];
       - di mercato, solo per la quota di energia NON coperta da strumenti contrattuali: residual mix [F151].
       Calcola inoltre le quote sui denominatori con fonte e alcuni controlli sulle cifre delle fonti.
       Il fattore medio non misura l'effetto marginale di un nuovo carico. Nessuna CO2 dei gruppi
       elettrogeni (manca la densita' del gasolio con fonte, A039).
Input: scenari/pilota_energia.json (carico_it_mw, fattore_utilizzo, pue: nessun nuovo parametro di consumo);
       scenari/capitolo_6_calcoli.json (sezione "parametri", con fonte di ciascun valore).
Output: scenari/capitolo_6_calcoli.json, con i campi "risultati" di ogni calcolo riscritti (gli altri campi
        restano invariati); riepilogo a schermo.
Uso: python3 scripts/calcoli_emissioni.py
"""
import json
from pathlib import Path

R = Path(__file__).resolve().parent.parent
FILE = R / "scenari/capitolo_6_calcoli.json"
PILOTA = R / "scenari/pilota_energia.json"

d = json.loads(FILE.read_text(encoding="utf-8"))
p = d["parametri"]
pe = json.loads(PILOTA.read_text(encoding="utf-8"))["parametri"]

H = p["ore_anno"]["valore"]
CAR, UT, PUE = pe["carico_it_mw"], pe["fattore_utilizzo"], pe["pue"]
FE = p["fattore_consumato_gCO2_kWh"]
FE_LO, FE_HI = FE["2024"], FE["2025_preliminare"]
RM = p["residual_mix_Italia_2025_gCO2_kWh"]["valore"]
COP = p["quota_coperta_da_strumenti_contrattuali"]["valori"]
EL_IT = p["emissioni_elettricita_Italia_2024_Mt_CO2"]["valore"] * 1e6
GHG_LOM = p["emissioni_gas_serra_Lombardia_2023_Mt_CO2eq"]["valore"] * 1e6
GHG_IT_MIN = p["emissioni_gas_serra_Italia_2024_Mt_CO2eq"]["limite_inferiore"] * 1e6
CONS_LOM = p["consumo_elettrico_Lombardia_2023_GWh"]["valore"]
TERNA = p["consumo_dc_Italia_2030_Terna_TWh"]["valore"]
INC = p["incorporate_edificio_A1A3_tCO2e_per_MW"]
TPU = p["F143_TPU_v6e_kgCO2e"]
MIL = p["MIL03_gruppi"]
ML9 = p["ML9_gruppi"]


def energia(c, u, pue, prelievo=False):
    """GWh/anno. Con prelievo=True il carico e' letto come potenza prelevata (PUE non applicato)."""
    e = c * u * H / 1000
    return e if prelievo else e * pue


def r(x, n=1):
    return round(x, n)


casi = {k: energia(CAR[k], UT[k], PUE[k]) for k in ("min", "base", "max")}
casi["base_lettura_prelievo"] = energia(CAR["base"], UT["base"], PUE["base"], prelievo=True)

res = {}
res["C6-energia"] = {k: r(v) for k, v in casi.items()} | {"unita": "GWh/anno"}

# Emissioni per localizzazione: GWh x gCO2/kWh = t CO2
loc = {k: {"FE_2024": round(v * FE_LO), "FE_2025_prel": round(v * FE_HI)} for k, v in casi.items()}
res["C6-localizzazione"] = loc | {
    "intervallo_citato_t": [loc["min"]["FE_2024"], loc["max"]["FE_2025_prel"]],
    "base_t": [loc["base"]["FE_2024"], loc["base"]["FE_2025_prel"]],
    "unita": "t CO2/anno",
}

sens = {}
for nome, par in (("carico_it_mw", CAR), ("fattore_utilizzo", UT), ("pue", PUE)):
    out = {}
    for est in ("min", "max"):
        v = {"carico_it_mw": CAR["base"], "fattore_utilizzo": UT["base"], "pue": PUE["base"]}
        v[nome] = par[est]
        e = energia(v["carico_it_mw"], v["fattore_utilizzo"], v["pue"])
        out[est] = {"GWh": r(e), "t_FE_2024": round(e * FE_LO), "t_FE_2025_prel": round(e * FE_HI)}
    sens[nome] = out
res["C6-sensibilita"] = sens | {"unita": "GWh/anno e t CO2/anno"}

merc = {}
for c in COP:
    merc[f"copertura_{c:.1f}"] = {k: round(v * (1 - c) * RM) for k, v in casi.items()}
res["C6-mercato-quota-non-coperta"] = merc | {
    "unita": "t CO2/anno attribuite alla sola energia non coperta",
    "nota": "la parte coperta non e' calcolata (fattore dello strumento non nelle schede)",
}


def quota(t, den, n=3):
    return round(100 * t / den, n)


q = {}
for nome, den in (("elettricita_Italia_2024", EL_IT), ("gas_serra_Lombardia_2023_CO2eq", GHG_LOM),
                  ("gas_serra_Italia_2024_limite_superiore", GHG_IT_MIN)):
    q[nome] = {
        "min": quota(loc["min"]["FE_2024"], den),
        "min_a": quota(loc["min"]["FE_2025_prel"], den),
        "max_da": quota(loc["max"]["FE_2024"], den),
        "base_da": quota(loc["base"]["FE_2024"], den),
        "base_a": quota(loc["base"]["FE_2025_prel"], den),
        "max": quota(loc["max"]["FE_2025_prel"], den),
        "base_prelievo_da": quota(loc["base_lettura_prelievo"]["FE_2024"], den),
        "base_prelievo_a": quota(loc["base_lettura_prelievo"]["FE_2025_prel"], den),
    }
res["C6-quote"] = q | {"unita": "% del denominatore"}

pr = p["Lombardia_2005_e_obiettivo_PREAC"]
obiettivo = pr["emissioni_2005_Mt_CO2eq"] * (1 - pr["riduzione_obiettivo_2030"])
distanza = GHG_LOM / 1e6 - obiettivo
res["C6-PREAC"] = {
    "variazione_2023_su_2005_pct": r(100 * (GHG_LOM / 1e6 / pr["emissioni_2005_Mt_CO2eq"] - 1)),
    "livello_obiettivo_2030_Mt_CO2eq": r(obiettivo, 1),
    "distanza_2023_obiettivo_Mt_CO2eq": r(distanza, 1),
    "quota_base_sulla_distanza_pct": [quota(loc["base"]["FE_2024"], distanza * 1e6, 2),
                                      quota(loc["base"]["FE_2025_prel"], distanza * 1e6, 2)],
}

res["C6-energia-Lombardia"] = {k: quota(v, CONS_LOM, 2) for k, v in casi.items()} | {
    "unita": "% del consumo elettrico lombardo 2023 (Terna, F223)"}

t30 = [TERNA * 1000 * FE_LO / 1e6, TERNA * 1000 * FE_HI / 1e6]
res["C6-Terna-2030"] = {
    "Mt_CO2": [r(t30[0], 2), r(t30[1], 2)],
    "percento_elettricita_Italia_2024": [quota(t30[0] * 1e6, EL_IT, 1), quota(t30[1] * 1e6, EL_IT, 1)],
    "siti_base_equivalenti": r(TERNA * 1000 / casi["base"], 1),
}

per_mw = [loc["base"]["FE_2024"] / CAR["base"], loc["base"]["FE_2025_prel"] / CAR["base"]]
res["C6-incorporate-edificio"] = {
    "CO2_base_per_MW_IT_t_anno": [round(per_mw[0]), round(per_mw[1])],
    "anni_equivalenti_immersione": [r(INC["immersione"] / per_mw[1], 2), r(INC["immersione"] / per_mw[0], 2)],
    "anni_equivalenti_evaporativo": [r(INC["evaporativo"] / per_mw[1], 2), r(INC["evaporativo"] / per_mw[0], 2)],
    "A1A3_sito_base_t_CO2eq": [round(INC["immersione"] * CAR["base"]), round(INC["evaporativo"] * CAR["base"])],
    # F154, p. 58: totale su 60 anni (con energia operativa) in t CO2eq per MW
    "A1A3_quota_ciclo_60anni_pct": [r(100 * INC["immersione"] / 9780.293, 2), r(100 * INC["evaporativo"] / 22045.568, 2)],
}

res["C6-controlli"] = {
    "F143_quota_incorporate_MB_pct": r(100 * TPU["incorporate"] / (TPU["incorporate"] + TPU["operative_market_based"])),
    "F143_quota_incorporate_LB_pct": r(100 * TPU["incorporate"] / (TPU["incorporate"] + TPU["operative_location_based"])),
    "MIL03_MWt_su_MWe": r(MIL["potenza_termica_MWt"] / MIL["potenza_elettrica_MWe"], 2),
    "ML9_NOx_kg_per_ora_manutenzione_senza_SCR": r(ML9["NOx_t_anno_senza_SCR"] * 1000 / ML9["ore_manutenzione"]),
    "ML9_riduzione_SCR_pct": r(100 * (1 - ML9["NOx_t_anno_con_SCR"] / ML9["NOx_t_anno_senza_SCR"])),
}

for c in d["calcoli"]:
    c["risultati"] = res[c["id"]]

FILE.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

for c in d["calcoli"]:
    print(c["id"])
    print(json.dumps(c["risultati"], ensure_ascii=False))
