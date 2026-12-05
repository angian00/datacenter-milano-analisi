#!/usr/bin/env python3
"""Calcoli [S] del capitolo 9 (blocco C9.3; corretto nel controllo cifre C9.4; rieseguito in C10.3a sul dataset a 33 righe).

Scopo: ricalcolare le cifre derivate citate nel testo del capitolo 9.
Input: valori dalle schede (F002, F006, F007, F018, F023, F091, F105, F155) e dati/progetti_data_center.csv.
Output: scenari/capitolo_9_calcoli.json.
Uso: python3 scripts/calcoli_capitolo_9.py
"""
import csv, json, collections, os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
r=lambda x,n=1: round(x,n)
calc=[]
def add(id,descr,formula,fonti,avv,ris): calc.append(dict(id=id,descrizione=descr,formula=formula,fonti=fonti,avvertenze=avv,risultati=ris))

add("C9-F018-totale-nazionale-implicito","Totale nazionale implicito nei 414 MW 'nominali' pari al 68% (F018), confronto con i 609 MW IT di F091",
 "T [MW] = 414 / 0,68",["F018","F091"],
 "Ricostruzione: suggerisce che F018 e F091 usino la stessa base (Osservatorio, fine 2025) e che 'nominale' = IT, ma non e' verificato (A017).",
 {"valore":r(414/0.68,0),"unita":"MW","confronto_F091_MW_IT":609})
add("C9-F155-quota-citta-metropolitana","Quota della Citta' metropolitana sulla potenza IT nazionale 2024 (F155), confronto con il '47%' senza denominatore",
 "q [%] = 100 * 238 / 513",["F155"],
 "Il 47% compare nelle slide accanto alla Lombardia (scheda F155), senza denominatore; 46,4% e' vicino ma non uguale a 47%: la vicinanza non prova che si riferisca alla Citta' metropolitana.",
 {"valore":r(100*238/513),"unita":"% della potenza IT nazionale 2024"})
dcm=414-238; dit=609-513; dres=(609-414)-(513-238)
add("C9-serie-non-riconciliate","Variazioni implicite se si confrontassero le serie F155 (2024) e F091 (fine 2025)",
 "dCM = 414 - 238; dIT = 609 - 513; dResto = (609 - 414) - (513 - 238)",["F155","F091"],
 "Calcolo usato solo per mostrare che le due serie non sono confrontabili (basi di 186 e oltre 300 infrastrutture, metodo non dichiarato): non e' una crescita.",
 {"delta_citta_metropolitana_MW":dcm,"delta_italia_MW":dit,"delta_resto_italia_MW":dres})
add("C9-F018-quota-attivi","Quota della Citta' metropolitana sui data center attivi in Lombardia (conteggio)",
 "q [%] = 100 * 33 / 49",["F018"],"Conteggio di impianti, non di potenza.",{"valore":r(100*33/49),"unita":"% degli impianti attivi lombardi"})
add("C9-F018-media-implicita","Potenza media implicita per impianto attivo nella Citta' metropolitana, confronto con la 'media sotto 10 MW' di F018",
 "m [MW] = 414 / 33",["F018"],
 "Se i 414 MW si riferissero ai soli 33 attivi, la media sarebbe superiore a 10 MW. Tre letture possibili, nessuna verificata: 414 MW comprensivi di impianti non attivi; media calcolata su un altro perimetro (la scheda F018 non dice se la media sotto 10 MW riguarda la Citta' metropolitana, la Lombardia o l'Italia); incoerenza del comunicato.",
 {"valore":r(414/33),"unita":"MW per impianto"})
prov={"Milano":12.93,"Lodi":2.94,"Pavia":2.93,"Bergamo":2.19,"Monza":1.83,"Mantova":1.3,"Brescia":1.18,"Cremona":0.7,"Varese":0.26}
s=sum(prov.values())
add("C9-F002-province","Richieste di connessione per provincia (maggio 2025): somma e quote sul totale lombardo",
 "S = somma delle province; q_p [%] = 100 * p / 26,25",["F002"],"Potenza in prelievo richiesta, non potenza installata ne' consumo.",
 {"somma_GW":r(s,2),"totale_fonte_GW":26.25,"quota_Milano_pct":r(100*12.93/26.25),"quota_Lodi_Pavia_pct":r(100*(2.94+2.93)/26.25),"quota_Bergamo_Monza_pct":r(100*(2.19+1.83)/26.25)})
add("C9-richieste-su-installato-Milano","Rapporto tra richieste di connessione dell'area di Milano (maggio 2025) e potenza IT installata (fine 2025)",
 "k = 12930 / 414",["F002","F091"],"Grandezze diverse (prelievo richiesto contro potenza IT) e date diverse: serve solo a mostrare la distanza tra richieste e impianti, non e' un fattore di crescita.",
 {"valore":r(12930/414),"unita":"rapporto adimensionale"})
add("C9-richieste-lombardia-2025-2026","Variazione delle richieste lombarde tra maggio 2025 (F002) e novembre 2026 (F007)",
 "k_GW = 48,6 / 26,25; k_pratiche = 316 / 188",["F002","F007"],
 "Il dato 2026 viene da stampa; non e' verificato che misuri la stessa grandezza ne' come siano trattate le richieste ritirate (A007).",
 {"rapporto_GW":r(48.6/26.25,2),"rapporto_pratiche":r(316/188,2)})
add("C9-richieste-lombardia-su-punta","Richieste lombarde (novembre 2026) rispetto alla punta di domanda nazionale di luglio 2026",
 "q [%] = 100 * 48,6 / 57,94",["F007","F023"],
 "Richieste di connessione, non carico: la gran parte non sara' realizzata (Terna, F002). La punta di luglio non e' necessariamente annuale.",
 {"valore":r(100*48.6/57.94),"unita":"% della punta di luglio 2026"})
add("C9-richieste-lombardia-su-nazionale","Quota lombarda sulle richieste nazionali, con totale nazionale tra 95,38 GW (F006) e circa 100 GW (F105)",
 "q [%] = 100 * 48,6 / T, T in [95,38; 100]",["F007","F006","F105"],
 "Date diverse tra numeratore e denominatore; 95,38 GW da stampa (F006; C9.4: prima si usava 95 arrotondato, che dava 51,2%), circa 100 GW da documento Terna senza data esplicita (A007).",
 {"intervallo_pct":[r(100*48.6/100),r(100*48.6/95.38)]})
add("C9-scenario-F091-vs-F018","Incremento implicito dello scenario 'best case' di F091 per Milano al 2028, confronto con i +318 MW di F018",
 "d [MW] = 1109 - 414; k = d / 318",["F091","F018"],"Definizioni di scenario non dichiarate; 318 MW 'nominali' con apertura 2028.",
 {"incremento_MW_IT":1109-414,"rapporto_su_318":r((1109-414)/318,2)})
rows=list(csv.DictReader(open(R+'dati/progetti_data_center.csv')))
lom=[x for x in rows if x['regione']=='Lombardia']
pc=collections.Counter(x['provincia'] for x in lom); st=collections.Counter(x['stato'] for x in lom)
add("C9-conteggio-righe","Righe lombarde del dataset per provincia e per stato (conteggio di righe, non di siti)",
 "conteggio su dati/progetti_data_center.csv con regione = Lombardia",["dataset"],"Programmi multi-sito e siti si sovrappongono; la rassegna non e' completa (A012).",
 {"righe_lombarde":len(lom),"per_provincia":dict(pc),"per_stato":dict(st),
  "con_potenza_IT":[x['id_progetto'] for x in lom if x['potenza_it_mw']!='non verificato']})
out={"descrizione":"Calcoli [S] del capitolo 9 (Milano e Lombardia: progetti, attori, posizioni), bozza C9.3 del 2026-12-04, controllati e ricalcolati in C9.4, con python. Nessuna fonte nuova.",
 "avvertenze_generali":["Nessuna somma tra grandezze di potenza diverse (IT, nominale non definita, richiesta di connessione, connessa, termica).",
  "Le serie F155, F091, F018 e F007 non sono riconciliabili: i calcoli che le mettono a confronto servono a dichiararlo, non a stimare crescite."],
 "parametri":{},"calcoli":calc}
json.dump(out,open(R+'scenari/capitolo_9_calcoli.json','w'),ensure_ascii=False,indent=1)
for c in calc: print(c['id'],c['risultati'])
