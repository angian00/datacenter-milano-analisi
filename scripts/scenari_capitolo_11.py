#!/usr/bin/env python3
"""Scenari alternativi, sensibilita' e soglie del capitolo 11 (blocco C11.3).

Scopo: ricombinare parametri GIA' presenti nei calcoli dei capitoli 2, 3, 4 e 6 su un solo sito ipotetico
       (A065: carico IT 50-75-140 MW; utilizzo 0,3-0,5-1,0 = energia IT annua / (carico IT x 8.760);
       PUE 1,10-1,30-1,54). Nessun parametro nuovo, tranne: le coppie PUE-WUE gia' scritte nelle note di
       scenari/capitolo_4_calcoli.json [F129, F117] e le frazioni di realizzazione scelte [S] (A066).
       Nessuna probabilita' e' assegnata: minimi e massimi sono casi limite.
Input: scenari/pilota_energia.json, capitolo_2_calcoli.json, capitolo_4_calcoli.json, capitolo_6_calcoli.json.
Output: scenari/capitolo_11_calcoli.json; dati/cap11_tecnologie.csv, cap11_sensibilita.csv,
        cap11_griglia.csv, cap11_soglie.csv, cap11_frazioni.csv, cap11_siti_equivalenti.csv.
Uso: python3 scripts/scenari_capitolo_11.py
"""
import csv
import itertools
import json
from pathlib import Path
from statistics import median

R = Path(__file__).resolve().parent.parent
leggi = lambda n: json.loads((R / "scenari" / n).read_text(encoding="utf-8"))

P3 = leggi("pilota_energia.json")["parametri"]
P4 = leggi("capitolo_4_calcoli.json")["parametri"]
P6 = leggi("capitolo_6_calcoli.json")["parametri"]
C2 = {c["id"]: c for c in leggi("capitolo_2_calcoli.json")["calcoli"]}

H = P4["ore_anno"]["valore"]
SEC = P4["secondi_anno"]["valore"]
CAR, UT, PUE = P3["carico_it_mw"], P3["fattore_utilizzo"], P3["pue"]
WUE = P4["WUE_classi_L_per_kWh_IT"]
RC = P4["rapporto_consumo"]
FE = [P6["fattore_consumato_gCO2_kWh"][k] for k in ("2024", "2025_preliminare")]
RM = P6["residual_mix_Italia_2025_gCO2_kWh"]["valore"]
COP = P6["quota_coperta_da_strumenti_contrattuali"]["valori"]
CONS_LOM = P6["consumo_elettrico_Lombardia_2023_GWh"]["valore"]
CONS_IT = P3["consumo_riferimento_gwh_anno"]["base"]
PUNTA = P3["picco_nazionale_mw"]["base"]
POT_LOM = P4["prelievi_potabili_Lombardia_2024_m3"]["valore"]
SOGLIA = P4["soglia_grande_derivazione_altri_usi_l_s"]["valore"]
CO2_EL = P6["emissioni_elettricita_Italia_2024_Mt_CO2"]["valore"] * 1e6
GHG_LOM = P6["emissioni_gas_serra_Lombardia_2023_Mt_CO2eq"]["valore"] * 1e6
CASI = ["min", "base", "max"]

NOMI = {"secco": "a secco", "liquido_torre_circuito_chiuso": "liquido, torre a circuito chiuso",
        "ibrido": "ibrido", "evaporativo_torre": "evaporativo a torre"}
# Intervallo PUE per classe: per tutte le classi si usa l'intervallo del capitolo 3 (A030). Per il secco
# F129 (tabella 3) da' solo un PUE *relativo* all'evaporativo, 1,25-1,40 (riscontro sull'originale,
# A037, 2026-12-08): si applica all'intervallo del capitolo 3 combinando gli estremi (basso x 1,25, alto x 1,40).
PUE_REL_SECCO = (1.25, 1.40)
PUE_CLASSE = {c: {"min": PUE["min"], "max": PUE["max"], "fonte": "intervallo del capitolo 3", "marcatore": "A030"}
              for c in NOMI}
PUE_CLASSE["secco"] = {"min": round(PUE["min"] * PUE_REL_SECCO[0], 4), "max": round(PUE["max"] * PUE_REL_SECCO[1], 4),
                       "fonte": "intervallo del capitolo 3 x PUE relativo 1,25-1,40 (F129)", "marcatore": "A030"}
# Esempi accoppiati USA 2030 costruiti dagli autori di F117 (illustrativi, non misure).
COPPIE_F117 = {"aria con rigetto evaporativo (esempio F117)": (1.75, P4["WUE_controllo_F117"]["alto"]),
               "rack a liquido (esempio F117)": (1.04, P4["WUE_controllo_F117"]["basso"])}
# A066: la prima e' la quota osservata a fine 2024 [F012]; le altre sono scelte [S] senza fonte.
FRAZIONI = [C2["C2-avanzamento-richieste-2024"]["risultati"]["quota_realizzazione_o_esercizio"], 0.10, 0.25, 0.50]


def e_it(carico, u):
    return carico * u * H / 1000  # GWh


def e_tot(carico, u, pue):
    return e_it(carico, u) * pue


def acqua(carico, u, wue):
    return e_it(carico, u) * wue * 1000  # m3 (1 L/kWh x 1 GWh = 1.000 m3)


def portata(m3):
    return m3 / SEC * 1000  # l/s medi annui


def co2(gwh, fe):
    return gwh * fe  # t


def pct(x, den, n=3):
    return round(100 * x / den, n)


def scrivi(nome, righe):
    with open(R / "dati" / f"cap11_{nome}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(righe[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(righe)


calcoli = []


def aggiungi(i, descrizione, formula, fonti, avvertenze, risultati):
    calcoli.append({"id": i, "descrizione": descrizione, "formula": formula, "fonti": fonti,
                    "etichetta": "S", "avvertenze": avvertenze, "risultati": risultati})


# 1. Scenari per tecnologia: energia, acqua e CO2 calcolate insieme
tec = []


def riga(tecnologia, caso, carico, u, pue_lo, pue_hi, w_lo, w_hi, cl=None):
    g_lo, g_hi = e_tot(carico, u, pue_lo), e_tot(carico, u, pue_hi)
    a_lo, a_hi = acqua(carico, u, w_lo), acqua(carico, u, w_hi)
    r = {"tecnologia": tecnologia, "caso": caso, "carico_IT_MW": carico, "utilizzo": u,
         "PUE_da": pue_lo, "PUE_a": pue_hi, "WUE_da": w_lo, "WUE_a": w_hi,
         "energia_GWh_da": round(g_lo, 1), "energia_GWh_a": round(g_hi, 1),
         "quota_consumo_Lombardia_pct_da": pct(g_lo, CONS_LOM, 2), "quota_consumo_Lombardia_pct_a": pct(g_hi, CONS_LOM, 2),
         "quota_fabbisogno_Italia_pct_da": pct(g_lo, CONS_IT, 3), "quota_fabbisogno_Italia_pct_a": pct(g_hi, CONS_IT, 3),
         "acqua_consumo_m3_da": round(a_lo), "acqua_consumo_m3_a": round(a_hi),
         "prelievo_m3_da": "", "prelievo_m3_a": "", "portata_media_l_s_da": "", "portata_media_l_s_a": "",
         "quota_prelievi_potabili_Lombardia_pct_da": "", "quota_prelievi_potabili_Lombardia_pct_a": "",
         "CO2_localizzazione_t_da": round(co2(g_lo, min(FE))), "CO2_localizzazione_t_a": round(co2(g_hi, max(FE)))}
    if cl in RC:
        p_lo, p_hi = a_lo / RC[cl]["max"], a_hi / RC[cl]["min"]
        r.update(prelievo_m3_da=round(p_lo), prelievo_m3_a=round(p_hi),
                 portata_media_l_s_da=round(portata(p_lo), 1), portata_media_l_s_a=round(portata(p_hi), 1),
                 quota_prelievi_potabili_Lombardia_pct_da=pct(p_lo, POT_LOM),
                 quota_prelievi_potabili_Lombardia_pct_a=pct(p_hi, POT_LOM))
    return r


for cl, nome in NOMI.items():
    q, w = PUE_CLASSE[cl], WUE[cl]
    for caso in CASI:
        tec.append(riga(nome, caso, CAR[caso], UT[caso], q["min"], q["max"], w["min"], w["max"], cl))
for nome, (pue, w) in COPPIE_F117.items():
    for caso in CASI:
        tec.append(riga(nome, caso, CAR[caso], UT[caso], pue, pue, w, w))
scrivi("tecnologie", tec)
aggiungi("C11-tecnologie", "Energia, acqua diretta e CO2 per classe di raffreddamento sul sito unico",
         "E = P_IT x u x 8.760 x PUE / 1.000; A = P_IT x u x 8.760 x WUE; prelievo = A / rapporto consumo; CO2 = E x FE",
         ["F002", "F012", "F019", "F005", "F008", "F010", "F117", "F128", "F129", "F135", "F147", "F009", "F003", "F125"],
         "In ogni riga 'da' combina PUE e WUE bassi, 'a' quelli alti: non e' una coppia misurata. Solo gli esempi "
         "F117 hanno PUE e WUE dalla stessa fonte (A030). Per il secco ad aria F129 da' un PUE relativo "
         "all'evaporativo (1,25-1,40), applicato all'intervallo del capitolo 3 (A037, 2026-12-08). Acqua indiretta esclusa (A035). Le colonne CO2 'da/a' combinano anche il fattore "
         "2024 e 2025. Il liquido con dry cooler [F128] ha consumo circa nullo ma nessun PUE nella scheda: non ha righe "
         "proprie. Il massimo della griglia non include gli esempi F117, che hanno PUE fuori intervallo.",
         {"righe": len(tec), "file": "dati/cap11_tecnologie.csv"})

# 2. Lettura della potenza (IT contro prelievo) e regimi di esercizio
lett = {}
for caso in CASI:
    it = e_tot(CAR["base"], UT[caso], PUE["base"])
    pr = e_it(CAR["base"], UT[caso])
    lett[f"utilizzo_{caso}"] = {"energia_GWh_lettura_IT": round(it, 1), "energia_GWh_lettura_prelievo": round(pr, 1),
                                "energia_IT_GWh_lettura_prelievo": round(pr / PUE["base"], 1),
                                "variazione_energia_e_acqua_pct": round(100 * (1 / PUE["base"] - 1), 1)}
aggiungi("C11-lettura-potenza", "75 MW letti come carico IT o come prelievo, per regime di utilizzo (PUE base)",
         "lettura prelievo: E = P x u x 8.760; E_IT = E / PUE; acqua proporzionale a E_IT",
         ["F002", "F012", "F019"], "Due grandezze di potenza diverse (A002, A017).", lett)

mercato = {f"copertura_{c:.1f}": {k: round(e_tot(CAR[k], UT[k], PUE[k]) * (1 - c) * RM) for k in CASI} for c in COP}
aggiungi("C11-mercato", "CO2 attribuita alla sola energia non coperta da strumenti contrattuali",
         "E x (1 - copertura) x residual mix", ["F021", "F151"],
         "Non si somma ne' si sottrae alla CO2 per localizzazione (A040).", mercato | {"unita": "t CO2/anno"})

ctrl = {}
for k in CASI:
    g = e_tot(CAR[k], 0.6, PUE["base"])
    ctrl[f"carico_{k}"] = {"energia_GWh": round(g, 1), "CO2_t": [round(co2(g, f)) for f in sorted(FE)]}
aggiungi("C11-controllo-utilizzo", "Controllo con utilizzo 0,6 (PUE base)", "come C11-tecnologie, u = 0,6",
         ["F090", "F135"], "0,6 e' il valore citato da una testata [O, F090].", ctrl)

# 3. Sensibilita' un parametro alla volta (modello moltiplicativo: conta solo l'ampiezza degli intervalli)
sens = []


def s_riga(variabile, parametro, lo, base, hi, nota=""):
    sens.append({"variabile": variabile, "parametro": parametro,
                 "basso_pct_su_base": "" if base is None else round(100 * (lo / base - 1), 1),
                 "alto_pct_su_base": "" if base is None else round(100 * (hi / base - 1), 1),
                 "rapporto_max_min": round(hi / lo, 2), "nota": nota})


for var in ("energia", "CO2 per localizzazione", "acqua diretta"):
    s_riga(var, "utilizzo", UT["min"], UT["base"], UT["max"])
    s_riga(var, "carico IT", CAR["min"], CAR["base"], CAR["max"])
    if var != "acqua diretta":
        s_riga(var, "PUE", PUE["min"], PUE["base"], PUE["max"])
        pr = 1 / PUE["base"]
        sens.append({"variabile": var, "parametro": "potenza letta come prelievo", "basso_pct_su_base": round(100 * (pr - 1), 1),
                     "alto_pct_su_base": 0.0, "rapporto_max_min": round(1 / pr, 2), "nota": "due letture, non un intervallo"})
    if var == "acqua diretta":
        sens.append({"variabile": var, "parametro": "potenza letta come prelievo",
                     "basso_pct_su_base": round(100 * (1 / PUE["base"] - 1), 1), "alto_pct_su_base": 0.0,
                     "rapporto_max_min": round(PUE["base"], 2), "nota": "due letture, non un intervallo (PUE base)"})
    if var == "CO2 per localizzazione":
        s_riga(var, "fattore di emissione (anno)", min(FE), None, max(FE), "nessun valore base: 2024 e 2025 preliminare")
    if var == "acqua diretta":
        for cl, nome in NOMI.items():
            if WUE[cl]["min"] > 0:
                s_riga(var, f"WUE dentro la classe {nome}", WUE[cl]["min"], None, WUE[cl]["max"],
                       "nessun valore base (A030)")
        lo = min(w["min"] for c, w in WUE.items() if c != "secco")
        s_riga(var, "WUE tra le classi che consumano acqua", lo, None, max(w["max"] for w in WUE.values()),
               "il secco (circa 0) e' escluso dal rapporto")
scrivi("sensibilita", sens)
aggiungi("C11-sensibilita", "Un parametro alla volta rispetto al caso base",
         "variazione = valore estremo / valore base - 1; rapporto = estremo alto / estremo basso",
         ["F019", "F002", "F012", "F005", "F008", "F010", "F128", "F129", "F135"],
         "Ogni parametro ha elasticita' 1: l'ordine dipende dall'ampiezza degli intervalli scelti, non dalla fisica.",
         {"righe": sens})

# 4. Griglie complete (descrizione, non probabilita')
griglia = []


def g_riga(variabile, unita, v, den=None, nome_den=""):
    griglia.append({"variabile": variabile, "unita": unita, "combinazioni": len(v), "minimo": round(min(v), 1),
                    "mediana": round(median(v), 1), "massimo": round(max(v), 1), "denominatore": nome_den,
                    "quota_pct_min": "" if not den else pct(min(v), den), "quota_pct_max": "" if not den else pct(max(v), den)})


comb = list(itertools.product(CASI, repeat=3))
en = [e_tot(CAR[a], UT[b], PUE[c]) for a, b, c in comb]
g_riga("energia", "GWh/anno", en, CONS_LOM, "consumo elettrico Lombardia 2023, GWh [F223; F147]")
g_riga("prelievo a pieno carico", "MW", [CAR[a] * PUE[c] for a, c in itertools.product(CASI, CASI)], PUNTA,
       "punta di luglio 2026, MW [F023]")
for fe, anno in zip(FE, ("2024", "2025 preliminare")):
    v = [co2(x, fe) for x in en]
    g_riga(f"CO2 localizzazione, fattore {anno}", "t CO2/anno", v, CO2_EL, "CO2 elettrica Italia 2024 [F135]")
    g_riga(f"CO2 localizzazione, fattore {anno}", "t CO2/anno", v, GHG_LOM,
           "gas serra Lombardia 2023, CO2eq [F145] (CO2 su CO2eq: approssimato)")
for cl, nome in NOMI.items():
    g_riga(f"acqua consumata, {nome}", "m3/anno",
           [acqua(CAR[a], UT[b], WUE[cl][w]) for a, b, w in itertools.product(CASI, CASI, ("min", "max"))])
scrivi("griglia", griglia)
aggiungi("C11-griglia", "Estremi e mediana delle combinazioni", "come C11-tecnologie, PUE del capitolo 3",
         ["F147", "F223", "F023", "F135", "F145", "F128", "F129"],
         "La mediana descrive la griglia scelta, non il caso piu' probabile. Griglia acqua: estremi di WUE, 18 combinazioni.",
         {"righe": griglia})

# 5. Soglie: unica soglia con fonte e' quella delle grandi derivazioni (F121)
soglie = []
m3_soglia = SOGLIA * SEC / 1000
for cl in ("evaporativo_torre", "ibrido"):
    w, r = WUE[cl], RC[cl]
    # intensita' di prelievo, L per kWh IT
    q_lo, q_hi = w["min"] / r["max"], w["max"] / r["min"]
    for caso in CASI:
        u_alta, u_bassa = (m3_soglia / (CAR[caso] * H * q) for q in (q_lo, q_hi))
        sopra = [portata(acqua(CAR[caso], UT[k], w[x]) / r[y]) > SOGLIA
                 for k in CASI for x in ("min", "max") for y in ("min", "max")]
        # Legenda (vedi dati/LEGGIMI_cap11.md): «prelievo alto» = WUE massimo e rapporto consumo/prelievo minimo;
        # «prelievo basso» = WUE minimo e rapporto massimo. Le due ipotesi variano insieme WUE e rapporto.
        soglie.append({"tecnologia": NOMI[cl], "carico_IT_MW": CAR[caso], "soglia_l_s": SOGLIA,
                       "WUE_prelievo_alto_L_kWh_IT": w["max"], "rapporto_consumo_prelievo_alto": r["min"],
                       "WUE_prelievo_basso_L_kWh_IT": w["min"], "rapporto_consumo_prelievo_basso": r["max"],
                       "utilizzo_di_soglia_con_prelievo_alto": round(u_bassa, 2),
                       "utilizzo_di_soglia_con_prelievo_basso": round(u_alta, 2),
                       "combinazioni_sopra_soglia": sum(sopra), "combinazioni_totali": len(sopra)})
for r in soglie:
    for k in ("utilizzo_di_soglia_con_prelievo_alto", "utilizzo_di_soglia_con_prelievo_basso"):
        cl = next(c for c, n in NOMI.items() if n == r["tecnologia"])
        w, rc = WUE[cl], RC[cl]
        q = w["max"] / rc["min"] if k.endswith("alto") else w["min"] / rc["max"]
        r[k + "_lettura_prelievo"] = round(SOGLIA * SEC / 1000 / (r["carico_IT_MW"] * H * q) * PUE["base"], 2)
scrivi("soglie", soglie)
aggiungi("C11-soglie", "Utilizzo al quale la portata media annua di prelievo raggiunge 100 l/s",
         "u* = 100 l/s x 31.536.000 s / 1.000 / (P_IT x 8.760 x WUE / rapporto consumo)",
         ["F121", "F129"],
         "Non verificato se la soglia valga sulla portata media o massima; la portata media annua e' inferiore alla "
         "punta. 'Prelievo alto' = WUE massimo della classe e rapporto consumo/prelievo minimo; 'prelievo basso' = "
         "WUE minimo e rapporto massimo: le due ipotesi variano insieme WUE e rapporto (colonne WUE_* e rapporto_*). "
         "Le colonne *_lettura_prelievo leggono la taglia come prelievo (carico IT = taglia / PUE base). "
         "Presuppone che tutta l'acqua venga da una sola derivazione e non dall'acquedotto. Utilizzo di soglia "
         "sopra 1 = soglia non raggiungibile. Per energia, CO2 e prelievo di rete non c'e' una soglia con fonte: "
         "si riportano solo le quote (C11-griglia). La classe a liquido con torre non ha rapporto di consumo.",
         {"righe": soglie})

# 6. Aggregati
siti = []
for twh in C2["C2-quote-2030-su-Terna"]["parametri"]["TWh_2030"]:
    siti.append({"previsione_2030_TWh": twh, "CO2_t_fattore_basso": round(co2(twh * 1000, min(FE))),
                 "CO2_t_fattore_alto": round(co2(twh * 1000, max(FE)))} |
                {f"siti_equivalenti_caso_{k}": round(twh * 1000 / e_tot(CAR[k], UT[k], PUE[k]), 1) for k in CASI})
scrivi("siti_equivalenti", siti)
aggiungi("C11-siti-equivalenti", "Quanti siti ipotetici equivalgono alle previsioni di consumo 2030",
         "n = previsione [GWh] / energia del sito", ["F003", "F079", "F090"],
         "Le previsioni sono [O] a valore singolo e con perimetri diversi; nessuna e' una previsione di siti. "
         "caso_min = sito piccolo, quindi piu' siti equivalenti. CO2 a fattore 2024-2025 invariato: ordine di grandezza.",
         {"righe": siti})
fraz = []
for gw, fonte in zip((P3["richieste_connessione_dc_gw"][k] for k in CASI), ("F012", "F002", "F006")):
    for f in FRAZIONI:
        fraz.append({"richieste_GW": gw, "fonte_richieste": fonte, "frazione_realizzata": f,
                     "tipo_frazione": "osservata a fine 2024 [F012]" if f == FRAZIONI[0] else "scelta [S]",
                     "potenza_richiesta_realizzata_GW": round(gw * f, 2),
                     "etichetta_richieste": "O via stampa (A006, A007)" if fonte == "F006" else "D", "quota_punta_luglio_2026_pct": pct(gw * 1000 * f, PUNTA, 1)})
scrivi("frazioni", fraz)
aggiungi("C11-frazioni", "Griglia su frazioni realizzate delle richieste di connessione (A066)",
         "potenza realizzata = richieste x frazione; quota = potenza realizzata / punta", ["F012", "F002", "F006", "F023"],
         "Frazioni scelte senza fonte tranne la prima (rapporto riferito alle richieste di fine 2024, applicato qui "
         "per confronto anche alle altre date). Richieste di prelievo, non carico effettivo: la potenza connessa non "
         "coincide con il prelievo alla punta. Nessun valore centrale.", {"righe": fraz})

doc = {"descrizione": "Calcoli [S] del capitolo 11, generati da scripts/scenari_capitolo_11.py (non modificare a mano).",
       "parametri": {"sito": {"file": "scenari/pilota_energia.json", "convenzione": "A065"},
                     "PUE_per_classe": PUE_CLASSE, "coppie_F117_PUE_WUE": COPPIE_F117, "frazioni_A066": FRAZIONI},
       "calcoli": calcoli}
(R / "scenari/capitolo_11_calcoli.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
for n in ("tecnologie", "sensibilita", "griglia", "soglie", "frazioni", "siti_equivalenti"):
    print(f"--- {n}")
    print((R / "dati" / f"cap11_{n}.csv").read_text(encoding="utf-8"))
for c in calcoli[1:3]:
    print(c["id"], json.dumps(c["risultati"], ensure_ascii=False))
