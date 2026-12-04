# Capitolo 2: confronto delle posizioni (blocco C2.2, 2026-12-04)

Base: solo schede e registro (F001-F003, F006, F009, F012, F018-F020, F023-F025, F035, F056, F063-F065, F072, F074-F094). Nessuna fonte grezza riletta. Diverse schede derivano da letture parziali (pagine di sintesi, comunicati, porzioni di PDF): il limite è indicato accanto a ciascuna cifra quando pesa sulla conclusione. Marcatori ⟦DA CONFERMARE⟧ solo con ID esistenti in `APERTI.md`.

Convenzione (A002): tre famiglie di grandezze che non si mettono in serie: (a) potenza IT installata o prevista (MW o GW IT); (b) energia consumata (TWh/anno); (c) potenza richiesta in connessione alla rete (GW di richieste, definizione spesso non indicata). Le crescite in percentuale si confrontano solo se hanno stessa grandezza e stesso anno base.

---

## Q4. Previsioni: cosa dicono e perché divergono

### Versione migliore della tesi di crescita forte

- Goldman Sachs [O] (F077): la potenza assorbita dai data center nel mondo cresce del 50% al 2027 e "fino al" 165% al 2030 rispetto al 2023, perché la capacità esistente è quasi satura (occupazione da circa 85% nel 2023 a oltre 95% a fine 2026, come riportato) e il ciclo di investimenti è pluriennale; il vincolo è la rete, non la domanda. Base dichiarata: circa 55 GW assorbiti nel 2023, esclusi raffreddamento e overhead. Letto l'articolo, non il report.
- BCG [O] (F079), per l'Italia: da 0,6 GW IT (anno non indicato) a 1,2 GW IT al 2030 nello scenario tendenziale e 1,7-1,9 GW IT nel "pieno potenziale"; consumi da circa 4 TWh/anno a 10-20 TWh. Argomento: vantaggi di posizione e domanda europea da cogliere in 12-24 mesi con una regia nazionale. Letto solo il comunicato ⟦DA CONFERMARE: A019⟧. BCG cita tra i dati di ingresso le proiezioni dell'Osservatorio del Politecnico (F079): questa previsione e la successiva non sono indipendenti [S]; i 0,6 GW IT di partenza sono compatibili con i 609 MW IT di fine 2025 di F091, ma l'anno base resta non indicato.
- Osservatorio Data Center PoliMi (F091), scenario "best case": da 609 MW IT a fine 2025 a 1.483 MW IT nel 2028 [D come dichiarato dalla fonte; scenario]. L'abbinamento anno-valore (823/1.171/1.483 MW per 2026/2027/2028) è ricostruito dalla scheda ⟦DA CONFERMARE: A019⟧. Controllo [S]: 1.109 MW IT di Milano al 2028 / 1.483 = 74,8%, coerente con il "75%" riportato; questo sostiene l'abbinamento 1.483 = 2028, non quello degli altri due anni.

### Versione migliore della tesi prudente o critica

- Masanet e coautori, Science 2020 [O degli autori; accademica] (F089): stime "semplicistiche" del passato prevedevano raddoppi e triplicazioni dei consumi; la crescita osservata è stata più moderata perché l'efficienza è cresciuta in parallelo. Letta solo la pagina di sintesi LBNL: nessuna cifra utilizzabile.
- IEEFA [O; advocacy contro] (F078): le previsioni delle utility USA sono probabilmente sovrastimate; casi citati: Georgia Power ha tolto 5.445 MW su 12.135 MW di crescita prevista in 18 mesi (testimonianza al regolatore, come riportata); CEO di Vistra: code di allacciamento forse 3-5 volte la realtà [O].
- LEI per SELC [O; advocacy contro] (F080): le proiezioni USA richiederebbero oltre il 90% della nuova offerta mondiale di chip 2025-2030; vincolo fisico non considerato. PDF non letto; conversione chip-potenza non dichiarata.
- QualEnergia [O; stampa, autore e data assenti] (F090), sull'Italia: le richieste di connessione sono in gran parte "rumore"; circa 2 GW IT effettivi al 2030 (1,4-2,0), circa 14 TWh/anno.
- Terna [O del gestore] (F002): il totale delle richieste è "non realistico". Nella stessa presentazione Terna stima che ogni 10 GW di data center valgano circa +20-25% del carico nazionale [D, stima della fonte; denominatore non definito]: il denominatore implicito è 40-50 GW [S, 10/0,25 e 10/0,20], tra la potenza media 2024 (circa 36 GW [S, 312 TWh / 8.760 h], F003) e la punta di luglio 2026 (57,94 GW [D], F023).

### Posizioni intermedie e dati primari

- IEA [D] (F001), mondo: 415 TWh nel 2024 (circa 1,5% del consumo elettrico mondiale), 945 TWh nel 2030 nello scenario Base; al 2035 tra circa 700 (Headwinds) e oltre 1.700 TWh (Lift-Off).
- LBNL [D] (F019), USA: 176 TWh nel 2023 (4,4% del consumo USA), 325-580 TWh nel 2028 (6,7-12,0%). L'edizione successiva (F063, giugno 2026) indica 192 TWh nel 2024 (4,7%): due edizioni diverse, la cui scheda non riporta il 2023 rivisto; la differenza non è una crescita annua [S].
- Terna [D] (F003): 11 TWh di consumo dei data center al 2030, 3% del fabbisogno nazionale previsto (362 TWh). Controllo [S]: 11 / 362 = 3,0%, coerente.

### Valutazione

1. **La divergenza principale è tra grandezze, non tra previsioni.** Le stime italiane al 2030 espresse in potenza IT stanno tra 1,2 GW IT (BCG tendenziale [O], F079) e circa 2 GW (IDA [O], F009, definizione non dichiarata; QualEnergia [O], F090). Le richieste di connessione sono un'altra grandezza: circa 30 GW in alta tensione al 31/12/2024 [D] (F012), circa 42 GW a marzo 2025 [D] (F003), circa 44 GW a maggio 2025 [D] (F002); "quasi 50 GW" a giugno 2025 secondo QualEnergia, che cita Terna tramite Reuters (F090, fonte di terza mano, non usata: vedi Incongruenze, punto 7); poi circa 95-96 GW nel 2026 da fonti secondarie (F006, F024, F035, F079, F088) ⟦DA CONFERMARE: A007⟧. Il rapporto "96 GW = 160 volte la potenza installata" di F088 divide una potenza richiesta per una potenza IT: è un rapporto tra grandezze diverse e non va ripreso. Il dato che le prove sostengono è più limitato: le richieste non misurano la capacità che sarà costruita, come dichiarano lo stesso gestore (F002) e lo stato di avanzamento delle pratiche (0,6 GW in realizzazione e 170 MW in esercizio su circa 30 GW al 31/12/2024 [D], F012).
2. **Sul consumo, le previsioni italiane stanno nello stesso ordine di grandezza, non su un valore.** Al 2030: 11 TWh (Terna [D], F003), circa 14 TWh (QualEnergia [O], F090), 10-20 TWh (BCG [O], F079); IDA prevede +12-15 TWh "dopo 10 anni" [O] (F009), su un orizzonte diverso. La vicinanza non è una conferma indipendente: BCG usa le proiezioni del Politecnico come dato di ingresso e QualEnergia attribuisce la sua stima in GW IT anche al Politecnico (F079, F090) [S]; solo Terna è una fonte distinta. Conversione [S]: 11 TWh / 8.760 h = 1,26 GW di potenza media annua prelevata dall'intera struttura (non potenza IT, non potenza di punta né potenza contrattuale). Non la dividiamo per le richieste di connessione: queste sono potenze massime richieste in prelievo (definizione spesso non indicata), di un anno diverso (2026 contro 2030) e di fonte non primaria ⟦DA CONFERMARE: A007⟧; il rapporto confonderebbe due delle tre grandezze della convenzione A002, come il rapporto di F088 escluso al punto 1.
3. **Incongruenza interna a BCG (F079).** 10-20 TWh corrispondono al 5-10% della domanda nazionale: il denominatore implicito è [S] 10 / 0,05 = 20 / 0,10 = 200 TWh, mentre Terna prevede 362 TWh al 2030 (F003). Con 362 TWh le stesse cifre darebbero [S] 2,8-5,5%. Anche il dato attuale (4 TWh = 1,3%) implica [S] circa 308 TWh, vicino ai 312 TWh 2024 (F003): il problema è solo nel dato 2030. Da verificare sul report completo ⟦DA CONFERMARE: A019⟧.
4. **Perché divergono (cause sostenute dalle schede).** (a) Grandezze e anni base diversi: F077 (GW assorbiti, 2023), F079 (GW IT, anno base non indicato per l'Italia), F001 (TWh, 2024); i moltiplicatori al 2030 (IEA circa 2,3; Goldman Sachs fino a circa 2,65; BCG 2,0-3,2 [S]) non vanno messi in serie. (b) Richieste multiple o speculative: sostenuto per gli USA da documenti regolatori citati in F078 (caso Georgia Power), per l'Italia solo da opinioni (Terna, F002; F088; F090). (c) Efficienza: la sola fonte accademica (F089) è letta in sintesi. (d) Vincoli di offerta (chip, rete): argomento di F080 e, per la rete, anche di F077, quindi condiviso da posizioni opposte. (e) Metodo non dichiarato: scenari PoliMi (F091) e BCG (F079) senza nota metodologica letta; i due non sono indipendenti, perché BCG usa le proiezioni PoliMi come dato di ingresso (F079). (f) Interessi: banca d'investimento (F077), consulenza (F079), associazione di settore (F009), advocacy ambientale (F078, F080).
5. **Cosa non è sostenuto.** Né la tesi "le richieste anticipano la domanda reale" né la tesi opposta "la crescita è in gran parte bolla" hanno per l'Italia un dato primario: manca una serie di Terna su quante richieste sono state ritirate o decadute. La stima del consumo italiano attuale diverge tra fonti di parte: IDA parla di 0,5 fino a "2-3 TWh max" senza fonte (F009), BCG di circa 4 TWh (F079) ⟦DA CONFERMARE: A009⟧.

## Q3 (in breve). Domanda di calcolo ed efficienza

- [D, Epoch] (F076): calcolo per l'addestramento dei modelli di frontiera circa 5 volte all'anno dal 2020; calcolo dei chip IA venduti 2,5 volte all'anno; efficienza energetica delle GPU +34% all'anno dal 2008. Fonte senza revisione paritaria.
- Valutazione: con le schede attuali il ponte tra calcolo e MW non si può costruire. Il rapporto 2,5 / 1,34 ≈ 1,9 combinerebbe un flusso di vendite trimestrali, una media dal 2008 e un parco installato non misurato: non va usato. L'incertezza sull'efficienza è quantificata solo dagli scenari IEA al 2035 (High Efficiency circa 970 TWh contro Lift-Off oltre 1.700 TWh, F001).

## Q6. Perché Italia e Milano

### Versione migliore della tesi favorevole

- Concentrazione già esistente [D come dichiarato]: 414 MW su 609 MW nazionali, 68%, a Milano (F018 parla di "potenza nominale" non definita; F091 di MW IT) e 33 data center attivi in Città metropolitana su 49 in Lombardia (F018).
- Interconnessione [D del gestore, non indipendente] (F085): MIX al 31/12/2025, 445+ reti connesse (ASN), picco di traffico di 3,44 Tb/s (insieme dei punti MIX, non solo Milano), +20% in 12 mesi.
- Mercato [O di broker] (F087): Milano previsto come quinto mercato europeo di colocation nel 2028, davanti a Dublino; 255 MW di nuova offerta 2027-2028 (grandezza non indicata).
- Logica di localizzazione [O degli autori, studio USA 2018-2019, letto il comunicato] (F086): per la colocation conta la prossimità ai clienti (finanza, sanità, latenza); per gli hyperscale contano energia, terreni, dorsali di rete, scala.
- Scelta pubblica [D] (F025): sette programmi dichiarati di preminente interesse strategico per oltre 25 mld EUR; cinque su sette hanno sedi in comuni dell'area milanese o lodigiana (K2, Amazon, Vantage, EdgeConneX, Equinix), uno è in Piemonte (TechBau, Trino) e uno in Sardegna (Energy Vault, Gonnesa) ⟦DA CONFERMARE: A014⟧.

### Versione migliore delle obiezioni

- IDA, associazione del settore [O] (F009): localizzare nel Mezzogiorno o dove ci sono rinnovabili.
- Costo dell'energia: BCG riporta un prezzo all'ingrosso italiano di 116 EUR/MWh (gen-ott 2025) contro 61 in Francia e 65 in Spagna (F079, dato riportato da un comunicato). Questo contrasta con il "vantaggio di costo energetico" che la scheda F079 attribuisce a BCG nella "versione migliore": incongruenza della scheda, da verificare sul report ⟦DA CONFERMARE: A019⟧.
- Ricercatori PoliMi [O] (F018): gli impianti più grandi si installano su aree ancora verdi.

### Valutazione

Le schede sostengono che a Milano ci sono già capacità e interconnessione e che la domanda di connessione si concentra lì: area di Milano 12,93 GW su circa 44 GW (<30%, maggio 2025 [D], F002); Lombardia circa 60% (F002) o 46-49 GW su 95 (2026, stampa) ⟦DA CONFERMARE: A006⟧. Non sostengono ancora il perché: nessuna scheda misura latenza in millisecondi, prezzi zonali, costo del suolo, disponibilità di nodi di rete o un confronto quantitativo con Francoforte, Londra, Amsterdam, Parigi e Dublino. Lo studio F086 è statunitense e prepandemico; applicarlo a Milano è un'ipotesi [S], non un risultato: la logica "prossimità ai clienti" si adatta alla colocation, meno ai campus da centinaia di MW (per esempio circa 400 MW dichiarati a Zibido e Lacchiarella, definizione non indicata, F025).

## Q5. Sovranità e localizzazione dei dati

### Versione migliore della tesi "sovranità richiede capacità sul territorio"

- Strategia Cloud Italia [D] (F082): i dati strategici della PA vanno su soluzioni private o ibride che consentono la localizzazione in Italia; il Polo Strategico Nazionale è "localizzato sul territorio nazionale". La strategia descrive criteri di scelta, non obblighi giuridici; il regolamento ACN non è stato letto ⟦DA CONFERMARE: A020⟧.
- CLOUD Act [D] (F093): un fornitore soggetto alla legge USA deve consegnare dati sotto il suo controllo "regardless of whether [they are] located within or outside of the United States". Argomento: senza controllo europeo degli operatori, i dati europei restano raggiungibili da autorità straniere.

### Versione migliore della tesi "la sovranità non coincide con la localizzazione"

- Reg. (UE) 2018/1807 [D] (F081): vieta i requisiti nazionali di localizzazione dei dati non personali, salvo pubblica sicurezza.
- GDPR capo V [D, lettura parziale] (F092): regola le condizioni di trasferimento verso paesi terzi; nelle porzioni lette non compare un obbligo generale di localizzazione. È un argomento dall'assenza su testo letto in sintesi, con art. 44 troncato ⟦DA CONFERMARE: A020⟧.
- Proposta CADA [D, lettura parziale] (F094): livelli di garanzia ("assurance levels") per i fornitori del settore pubblico; la valutazione d'impatto afferma che la localizzazione "only partially" risolve i requisiti di sovranità; il considerando 64 indica che i dati non vanno confinati in un solo Stato membro ⟦DA CONFERMARE: A020⟧.

### Valutazione

Le prove sostengono un legame tra sovranità e capacità in Italia solo per una parte dei dati della PA (strategici, e in parte critici), su base di strategia e non di norma letta. Il diritto UE letto spinge contro la localizzazione nazionale (F081) e la proposta CADA sposta il criterio dal luogo al controllo del fornitore (F094). Il CLOUD Act (F093) rafforza questo punto: la sola collocazione fisica in Italia non esclude l'accesso estero se l'operatore è soggetto alla legge USA. Se questo valga per gli operatori di colocation, che affittano spazi e non gestiscono i dati, non è verificato. Nessuna scheda quantifica la capacità richiesta dai dati della PA (PSN): la sovranità non spiega, sulla base delle schede, la scala delle richieste di connessione. La CADA introduce invece un fattore di localizzazione diverso: almeno una zona di accelerazione per Stato membro e autorizzazioni entro 12 mesi nelle zone (artt. 10 e 13(5), numerazione da verificare, F094) ⟦DA CONFERMARE: A020⟧.

---

## Incongruenze tra schede

1. Totale richieste 2026: 96 GW "a fine giugno" (F088), 95,9 GW al 31/7 (F079), 95,38 GW "al 21/8" (F024) e in F006 (senza data). Il valore più recente è il più basso. Controllo [S] su F035: 13,13 / 0,137 = 95,8 GW e 11,79 / 0,123 = 95,9 GW, coerenti con 95,9 al 31/7. Probabile che 95,38 GW sia un dato precedente riportato in agosto ⟦DA CONFERMARE: A007⟧. Lombardia 46 GW (F024) contro 49 GW (F006) ⟦DA CONFERMARE: A006⟧.
2. F091: abbinamento anno-valore ricostruito; il "75%" conferma solo 1.483 MW = 2028. Inoltre la scheda dice che il comunicato di gennaio 2026 riporta "le stesse cifre" ma indica 7 mld per il 2023-2025 contro i 10,5 mld della presentazione: non sono le stesse.
3. F094: triplicazione della capacità UE al 2030 (valutazione d'impatto) contro "5-7 anni" (relazione), dentro lo stesso documento; numerazione degli articoli (15/16) non coerente tra porzioni. F083 (pagina di sintesi) non trova obiettivi quantitativi: non è una contraddizione, è una lettura diversa.
4. F018 ("potenza nominale" non definita) e F091 ("MW IT") per gli stessi 414 MW.
5. F079: "vantaggio di costo energetico" contro prezzi all'ingrosso più alti in Italia; denominatore implicito di 200 TWh al 2030.
6. F090: la stima di circa 2 GW è attribuita sia all'autore sia a "Politecnico di Milano e principali analisti", senza rapporto. Controllo [S]: 2 GW × 8.760 h × 0,6 = 10,5 TWh; per arrivare a 14 TWh serve un PUE implicito di circa 1,33, non dichiarato.
7. F090 contro F002: "quasi 50 GW" di richieste a giugno 2025 (QualEnergia, che cita Terna tramite Reuters) contro circa 44 GW a maggio 2025 (Terna, F002, fonte primaria). Le cause possibili (crescita in un mese, perimetro diverso, arrotondamento giornalistico) non sono verificabili sulle schede: si usa F002. Per confronto, tra dicembre 2024 (circa 30 GW, F012) e maggio 2025 (circa 44 GW, F002) l'aumento medio è di circa 3 GW al mese, e tra marzo (circa 42 GW, F003) e maggio 2025 di circa 1 GW al mese [S]; i perimetri non sono identici (F012 e F003 contano l'alta tensione). Un aumento di circa 6 GW in un mese sarebbe fuori da entrambi i ritmi.
8. F002: l'equivalenza "+10 GW = +20-25% del carico nazionale" era etichettata [D] nella scheda e [O] in questo testo. Etichetta scelta: [D, stima della fonte], come le altre proiezioni quantitative di fonti primarie (Terna 11 TWh, IEA, LBNL); [O] resta per il giudizio "non realistico". Il denominatore non è definito (vedi Q4).

## Controllo delle schede F085-F094 (attribuzioni rispetto a quanto letto)

- F085: coerente; dati del gestore, estrazione automatica dichiarata.
- F086: la scheda dichiara di aver letto solo il comunicato, ma registro e scheda classificano la fonte come "accademica". Per coerenza con F018 (comunicato universitario = secondaria) va riclassificata secondaria finché lo studio non è letto.
- F087: la previsione di sorpasso di Dublino è riportata tra i "contenuti" senza etichetta: è una previsione del broker [O].
- F088: coerente nel distinguere le cifre con fonte da quelle senza; Banca d'Italia e lo studio su SSRN sono riferiti tramite l'articolo, non letti: usarli solo come "riportati da".
- F089: scheda prudente, ma il registro assegna affidabilità "alta" a una pagina di sintesi: va abbassata a "media" finché l'articolo non è letto.
- F090: attribuzione ambigua della stima (vedi sopra).
- F091: l'abbinamento anno-valore è dichiarato come ricostruzione; l'affermazione "stesse cifre" (7 contro 10,5 mld) eccede quanto letto.
- F092: dichiara correttamente la lettura in sintesi e la troncatura; la conclusione "nessun obbligo di localizzazione" è un argomento dall'assenza e va presentata così.
- F093: coerente; l'applicabilità a operatori specifici non è trattata e non va dedotta.
- F094: dichiara le porzioni non lette (300.000-339.727 caratteri, Allegato II); attribuzioni a singoli articoli da verificare.

## Copertura aggiornata

| Domanda | Copertura | Variazione |
|---|---|---|
| Q1 consumo e crescita | buona (mondo, USA); scarsa (Italia: solo F079 e F009, di parte, discordi) | invariata |
| Q2 adozione cloud e IA | parziale | invariata |
| Q3 calcolo ed efficienza | parziale; ponte FLOP-MW assente | invariata |
| Q4 previsioni | discreta: fonte accademica (in sintesi), voce italiana prudente (stampa), PoliMi diretta (presentazione) | da parziale |
| Q5 sovranità | discreta: GDPR, CLOUD Act, CADA letti in parte; manca regolamento ACN e capacità PSN | da parziale |
| Q6 perché Milano | parziale: interconnessione, mercato, studio USA; mancano latenza, prezzi zonali, suolo, confronto europeo | da scarsa |

## Scaletta proposta della bozza (C2.3, 2.500-3.500 parole)

1. Tre grandezze da non confondere: potenza IT, energia, richieste di connessione (circa 300 parole).
2. Quanto consumano oggi: mondo, USA, Italia, con il limite italiano dichiarato (Q1, circa 400).
3. Adozione di cloud e IA: cosa misura e cosa non misura (Q2, circa 300).
4. Calcolo ed efficienza: perché il ponte verso i MW manca (Q3, circa 300).
5. Previsioni: tesi di crescita, tesi critica, dati primari, cause della divergenza (Q4, circa 900).
6. Perché Milano: concentrazione, interconnessione, mercato, obiezioni, cosa non sappiamo (Q6, circa 600).
7. Sovranità: cosa impongono le norme lette e cosa no (Q5, circa 500).
8. Sintesi: cosa le prove sostengono, cosa resta aperto (circa 200).

## Lacune

- Serie primaria Terna delle richieste (data, definizione, pratiche ritirate o decadute): A007, A006.
- Rapporto BCG e nota metodologica PoliMi (scenari, anni, investimenti): A019.
- Consumo italiano attuale da fonte primaria: A009.
- Regolamento ACN, testo integrale GDPR capo V e CADA (Allegato II): A020.
- Nuovi punti proposti (non ancora in `APERTI.md`): fattori quantitativi di localizzazione a Milano (latenza, prezzi zonali Nord, nodi di rete, suolo, confronto con FLAP-D, report CBRE completo); domanda di capacità legata ai dati della PA (PSN) e applicabilità del CLOUD Act agli operatori di colocation; articolo integrale di Masanet e coautori.
