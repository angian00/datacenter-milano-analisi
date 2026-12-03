# Capitolo 1 – Definizioni e grandezze (materiale di lavoro C1.2, non bozza)

Redatto il 2026-12-03 (modello: Opus 5.5). Etichette: [D] dato da fonte, [S] calcolo o lettura propria, [O] posizione attribuita. Le virgolette provengono da estrazioni automatiche (WebFetch): **nessuna è stata confrontata visivamente sul documento**; vanno riscontrate prima della citazione in bozza.

Nota sulla fonte: gli artt. 1-2 del Reg. 2024/1364 [F008] sono stati letti in italiano sul documento del Consiglio [F073], non sulla GUUE.

## 1. Definizioni giuridiche di centro dati

| Atto | Stato | Contenuto | Soglia |
|---|---|---|---|
| Reg. es. (UE) 2022/132, All. A, p. 2.6.3.1.16 [F053] | vigente, solo statistica | struttura o gruppo di strutture per ospitare, collegare e gestire server e apparecchiature associate, più attività connesse [D] (traduzione propria dallo spagnolo) | nessuna [D] |
| Reg. delegato (UE) 2024/1364, artt. 1-2 [F008] | vigente | **nessuna definizione generale**; tre tipologie: aziendale (p. 1), in coubicazione (p. 2), in co-hosting (p. 3) [D] | ≥ 500 kW di "domanda di potenza delle tecnologie dell'informazione installate" (art. 1), solo per l'obbligo di comunicazione [D] |
| Dir. (UE) 2023/1791, art. 2 e art. 12 [F070] | vigente | **non letto** ⟦DA CONFERMARE: A016⟧ | non verificato |
| DL 21/2026, art. 8 [F055] | vigente | nessuna definizione propria; rinvio all'art. 2, nn. 1-3, del Reg. 2024/1364, cioè alle tre tipologie [D]; nessuna soglia in MW nell'articolo [D] | solo 220 kV per la competenza (c. 8) [D] |
| L.R. Lombardia 11/2026, art. 1 [F054, F071] | vigente, testo ufficiale non letto | "il complesso costituito dalla struttura fisica e dall'infrastruttura tecnologica…" (citazione troncata, da fonte secondaria) [D via fonte secondaria, F054: testo riportato da un sito tecnico, non verificato sul BURL]; rinvio al Reg. 2024/1364 (c. 3) ⟦DA CONFERMARE: A015⟧ | 5/10/50 MW, grandezza discordante (§4) |
| PdL C. 1928 (XIX leg.) [F072] | **non vigente** | "centri di elaborazione dati" come insieme di risorse anche umane (parafrasi) [D] | nessuna [D] |

Osservazioni [S]: (a) l'unica definizione UE generale letta è statistica (F053) e include "attività connesse"; (b) il Reg. 2024/1364 definisce per tipo di gestione (chi possiede e gestisce l'IT), non per dimensione; (c) il rinvio di DL 21/2026 e L.R. 11/2026 al regolamento non importa la soglia di 500 kW, che sta nell'art. 1 e riguarda la comunicazione dei dati (lettura combinata, da confermare con un giurista o con un commento autorevole); (d) le tipologie di mercato "hyperscale", "edge", "enterprise" non hanno soglie formali nelle fonti lette: F056 dà solo un ordine di grandezza per l'hyperscale ("tens or even hundreds of megawatts of IT capacity") e un massimo di 2 MW di "maximum power demand" per l'edge, con base (IT o struttura) non specificata [D].

## 2. Grandezze di potenza ed energia

| Grandezza | Definizione testuale (fonte) | Si applica a | Cosa NON dice |
|---|---|---|---|
| Domanda di potenza IT installata (kW) | "somma della domanda di potenza nominale, espressa in kW" di reti, server e archiviazione installati nella sala computer, art. 2 p. 14 [F008] | apparecchiature IT di un centro dati | non è assorbimento medio né picco misurato; esclude raffreddamento e perdite |
| Carico nominale IT (kW) | carico massimo IT che l'infrastruttura elettrica e di controllo ambientale "è in grado di gestire" con la disponibilità desiderata, p. 15 [F008] | capacità dell'infrastruttura | non è potenza di rete né consumo |
| Potenza totale della struttura | **nessuna definizione da fonte primaria letta**; implicita nel PUE (EDC/EIT, All. III) [F008] | — | lacuna (A017) |
| Potenza disponibile (kW) | "la massima potenza prelevabile in un punto di prelievo senza che il cliente finale sia disalimentato" [F067] | punto di prelievo, cliente finale | nulla sulla potenza IT; contesto distribuzione |
| Potenza impegnata | potenza contrattualmente impegnata o, se non prevista, "il valore massimo della potenza prelevata nel mese" [F067] | come sopra | non è media |
| Potenza prelevata | "il valore medio della potenza prelevata nel quarto d'ora fisso in cui tale valore è massimo" [F067] | come sopra | è un picco su 15 minuti, non la media annua |
| Potenza di connessione (MW) | "Potenza dell'impianto per la quale è richiesto l'accesso alle infrastrutture della rete" [F069, versione 2013] | rete di trasmissione | non è prelievo effettivo; revisione attuale e TICA non letti |
| "Potenza media standard" (MW) | supera i 100 MW per i data center, "anche a causa del forte sviluppo" dell'IA, p. 48 [F062] | richieste di connessione a Terna (contesto) | grandezza non definita: né IT, né connessione, né prelievo |
| Potenza termica nominale (MWt) | PCI del combustibile × portata massima dichiarata dal costruttore, "espressa in Watt termici", art. 268 c. 1 lett. hh) [F068] | singolo impianto di combustione (gruppi elettrogeni) | non è potenza elettrica né potenza IT |
| Energia (MWh, TWh) | EDC ed EIT, base del PUE = EDC/EIT [F008]; F063 la usa per i totali nazionali | periodo (anno) | da sola non dice la potenza di picco |

Conversioni [S]: potenza media = energia annua / 8.760 h; fattore di utilizzo = energia annua / (potenza di riferimento × 8.760 h). F019 non misura questo fattore: lo **assume** al 50% per passare da TWh a GW [D sulla frase]. Da MWt a MW elettrici serve un rendimento dei gruppi che nessuna fonte letta fornisce: conversione non fattibile per ora.

## 3. Componenti e quote di consumo

| Quota | Valore | Denominatore | Anno, paese | Fonte |
|---|---|---|---|---|
| Infrastruttura (raffreddamento e distribuzione) | 36% → 31% | consumo totale dei data center | 2018 → 2024, USA | [F063] [D] |
| Rete | 3,4% → 4,5% | idem | 2018 → 2024, USA | [F063] [D] |
| PUE medio | 1,55 → 1,45 | EDC/EIT | 2018 → 2024, USA | [F063] [D] |
| Infrastruttura di sito | 50% | 61,4 miliardi di kWh | 2006, USA | [F065] [D] |
| Server (volume, mid-range, high-end) / storage / rete | 34%+4%+2% / 5% / 5% | idem | 2006, USA | [F065] [D] |
| Raffreddamento | ~7% (hyperscale efficienti), >30% (enterprise meno efficienti) | consumo del data center (base non precisata) | anno e paese non indicati | [F001] [D] |
| Server AI | 55% | consumo totale dei data center | 2030, scenario di riferimento, USA | [F063] [D, proiezione] |

Coerenza [S]: con PUE = EDC/EIT, la quota non IT è 1 − 1/PUE: 1 − 1/1,55 ≈ 35% e 1 − 1/1,45 ≈ 31%, in linea con il 36% e il 31% di F063. F064 (Tabella 4, 2014) dà quote per UPS e raffreddamento per tipo di spazio, ma con base ambigua (somma 100 o IT = 1,0): non usare finché la p. 24 non è riletta. **Nessuna quota per l'Italia o la Lombardia**; nessuna quota separata per UPS, trasformatori e gruppi elettrogeni nelle fonti recenti.

## 4. Discordanze

1. **Soglie L.R. 11/2026.** F054 [O, Osborne Clarke] collega 5/10/50 e 50-300 MW alla potenza termica dei gruppi elettrogeni; F071 [O, newsletter di studio legale] riferisce 5/10/50 MW alla "potenza di connessione" e non riporta i 300 MW. Ipotesi [S], non verificata: l'intervallo 50-300 coincide con la competenza AIA regionale in MWt (F043, D.Lgs. 152/2006), quindi una delle due letture potrebbe sovrapporre soglie urbanistiche (art. 5) e soglie ambientali. Le due grandezze non sono equivalenti né convertibili con le fonti lette. Decide solo il BURL ⟦DA CONFERMARE: A015⟧.
2. **Definizione regionale.** Certifico (F054) riporta un testo dell'art. 1; Osborne Clarke afferma che la legge "non riporta la definizione letterale" [O].
3. **"Potenza media standard" (F062)** senza definizione: non confrontabile con le soglie in MWt né con la potenza IT.
4. **Hyperscale ed edge (F056)**: cifre in "IT capacity" e "maximum power demand", basi diverse e non definite.

## 5. Definizioni operative proposte (proprie, non da fonte; coerenti con A002)

- **Potenza IT (P_IT, MW)**: la domanda di potenza IT installata dell'art. 2 p. 14 del Reg. 2024/1364 quando la fonte la usa; altrimenti "potenza IT dichiarata", con la definizione della fonte o "non specificata".
- **Potenza di prelievo (P_rete, MW)**: la potenza richiesta o assegnata in connessione al punto di prelievo (F069; F067 per disponibile e impegnata). È un limite superiore, non un consumo.
- **Energia (MWh/anno)** e **potenza media** = energia / 8.760 h, sempre separate dalle due grandezze precedenti.
- **MWt**: solo per i gruppi elettrogeni (F068) e per le soglie ambientali; mai sommata o confrontata con MW elettrici.
- Ogni cifra in bozza porta l'etichetta della grandezza; se la fonte non la dichiara, si scrive "grandezza non dichiarata".

## 6. Lacune

- Testo di dir. 2023/1791, art. 2 e art. 12 (A016); linee guida JRC (F058).
- BURL n. 23/2026: definizione e grandezza delle soglie (A015).
- Definizione di "potenza richiesta" nel TICA e revisione vigente del Codice di rete Terna (A017).
- Definizione primaria di potenza totale della struttura (A017).
- Testo dell'art. 8 sulla GU (non riletto; confermato solo da commento LCA, non registrato).
- Quote di consumo per componente in Italia/Lombardia; UPS, trasformatori, gruppi elettrogeni.
- Norme EN 50600 / ISO/IEC 30134 (testo non letto).
