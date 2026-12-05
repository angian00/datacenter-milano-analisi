# Capitolo 10. Rassegna dei progetti previsti

*Bozza del 5 dicembre 2026 (C10.3). Base: `dati/progetti_data_center.csv` (33 righe, congelato in C10.2), `dati/LEGGIMI_progetti.md`, schede in `fonti/schede/`, `report/capitolo_10/piano.md`. Nessuna fonte nuova. I conteggi sono calcolati da `scripts/calcoli_capitolo_10.py` e registrati in `scenari/capitolo_10_calcoli.json`. Le avvertenze sui limiti delle fonti sono nelle note a piè pagina.*

Etichette: [D] dato su fonte primaria letta; [D via stampa] dato riferito da un articolo, senza atto letto; [S] calcolo nostro, con l'ID in `scenari/capitolo_10_calcoli.json`; [O] posizione o cifra dichiarata da un attore (anche da un proponente), non confermata su atti. ⟦DA CONFERMARE: Axxx⟧ rimanda ad `APERTI.md`.

Il capitolo 9 descrive il quadro lombardo, le regole e gli attori. Questo capitolo scende al livello del singolo progetto: per ogni riga della rassegna dice che cosa è dichiarato, a quale data, da chi e con quale prova. Non stima quanta potenza arriverà né quando.

## 10.1 Criterio di ricerca, data e limiti

La rassegna è stata costruita in cinque passaggi tra il 3 e il 5 dicembre 2026, con un tetto di dieci fonti nuove per passaggio: ricerche su procedimenti regionali e ministeriali, comunicati e stampa per la Lombardia (R1); resto d'Italia (R2); fonti primarie per le righe lombarde (R3); controllo delle cifre (R4); aggiornamento da schede già lette per altri capitoli e da sette fonti nuove (C10.2).[^c10-criterio] Il risultato sono 33 righe: 4 programmi multi-sito, dichiarati di interesse strategico nazionale, e 29 righe di singoli siti o procedimenti [S, C10-righe-totali].

Una riga non è un sito. Alcuni programmi comprendono siti che hanno anche una riga propria, e alcune righe possono descrivere lo stesso progetto da due fonti diverse (§ 10.6). Contare le righe misura quindi ciò che la ricerca ha trovato, non il numero di progetti esistenti.

La rassegna non è completa ⟦DA CONFERMARE: A012⟧. Per l'area di Como, la Campania, la Sicilia e l'Abruzzo non è stato trovato alcun progetto; per Veneto, Emilia-Romagna, Lazio e Toscana non è stata letta nessuna pagina su progetti nominati.[^c10-assenze] In Lombardia mancano righe per Bergamo e Monza, mentre la stampa cita località bergamasche (capitolo 9, § 9.3). Le sei righe aggiunte il 5 dicembre (P028-P033) vengono da fonti lette per altri capitoli, non da una ricerca sistematica.

## 10.2 Come leggere le tabelle

**Stato.** Il dataset usa nove stati: ipotesi (voci o trattative senza atti), annuncio, istanza, autorizzato, in costruzione, operativo, sospeso, ritirato, non verificato. La data dello stato è quella a cui la fonte lo attesta: spesso è la data dell'articolo, non quella dell'atto.[^c10-data-stato] Nessuna riga risulta autorizzata, operativa, sospesa o ritirata nelle fonti lette; una sola risulta in costruzione [S, C10-stato-regione].

| Stato | Lombardia | Altre regioni | Totale |
|---|---|---|---|
| annuncio | 8 | 6 | 14 |
| istanza | 8 | 0 | 8 |
| ipotesi | 3 | 0 | 3 |
| in costruzione | 1 | 0 | 1 |
| non verificato | 7 | 0 | 7 |
| **Totale** | **27** | **6** | **33** |

*Tabella 10.1. Righe della rassegna per stato e area, numero di righe su 33 [S, C10-stato-regione].*[^c10-tab-stati]

**Prova.** La colonna «prova» dice da dove viene lo stato. Undici righe poggiano su una fonte primaria letta (D), una su una dichiarazione dell'operatore, tre sul solo titolo di un procedimento ministeriale, sedici sulla stampa (D via stampa) e due su fonti non verificate: una lettera a un giornale e un articolo non rileggibile [S, C10-prova]. In Lombardia la stampa sostiene 13 righe su 27 [S, C10-prova]. «Fonte primaria» non significa «fatto accertato»: una pagina ministeriale attesta che un procedimento esiste, un documento del proponente attesta che cosa il proponente dichiara.

**Potenza.** Le cifre di potenza stanno in tre gruppi che non si sommano né si convertono l'uno nell'altro ⟦DA CONFERMARE: A017⟧:

- *potenza IT* (apparecchiature informatiche): 2 righe, entrambe dichiarate dal proponente (P023, P024);
- *potenza termica dei gruppi elettrogeni di emergenza* (MWt), ricavata dai titoli dei procedimenti o dai documenti del proponente: 5 righe;
- *MW di altra grandezza o non definiti* (capacità massima dichiarata, richiesta di connessione, «consumo», potenza totale di sito): 12 righe.

Quindici righe non hanno alcuna cifra di potenza, e nessuna ha la potenza in prelievo [S, C10-grandezze-potenza].[^c10-p023-doppia] I MWt misurano i motori diesel di riserva, non il carico del data center: servono a capire quale ente è competente, perché il procedimento unico regionale riguarda i centri dati con gruppi tra 50 e meno di 300 MWt, mentre da 300 MWt, o per i siti di interesse strategico nazionale, la competenza è statale [D, F013, F043].

**Investimento.** Undici righe hanno un importo dichiarato: i quattro programmi e sette righe di sito [S, C10-investimenti]. Gli importi non si sommano, perché i programmi possono comprendere siti con una riga propria e perché la definizione di investimento (spesa in Italia, su quanti anni, con o senza apparecchiature) non è indicata nelle fonti ⟦DA CONFERMARE: A046⟧.

**Completezza.** Su 33 righe, il proponente è noto in 27, lo stato in 26, la data dello stato in 23, una posizione di enti locali in 15, una posizione di comitati o altri soggetti in 11 [S, C10-completezza]. Delle 23 date, 16 sono del 2026, 5 del 2025, una del 2024 e una del 2023; la più recente è del 26 novembre 2026 [S, C10-date].

## 10.3 Città metropolitana di Milano

Undici righe di sito sono in provincia di Milano, più due programmi con siti solo milanesi (Amazon ed Equinix, § 10.6) [S, C10-province]. La Tabella 10.2 dà stato e prova, la Tabella 10.3 potenza, investimento e fonti.

| ID | Progetto | Comune | Stato | Data | Prova |
|---|---|---|---|---|---|
| P001 | Campus K2 | Zibido S. G.; Lacchiarella | annuncio | 04/08/2026 | D |
| P002 | Campus Apto (MASE 11503) | Lacchiarella | istanza | 01/09/2026 | D via stampa |
| P003 | Area ex CISE (MASE 10977) | Segrate | non verificato | non verificato | D (solo titolo) |
| P004 | Ampliamento Noovle (MASE 11715) | Rozzano | non verificato | non verificato | D (solo titolo) |
| P006 | Ex cotonificio Cederna | Milano (Gratosoglio) | ipotesi | 10/11/2026 | D via stampa |
| P019 | Data center Opera | Opera | annuncio | 03/07/2026 | D via stampa |
| P024 | Vantage MXP2 | Settimo Milanese | annuncio | 15/10/2025 | D (operatore) |
| P027 | Rho/Pero, edifici A e B | Rho; Pero | istanza | 04/10/2024 | D |
| P028 | Amazon, via Longarone | Zibido S. G. | istanza | 01/09/2026 | D via stampa |
| P031 | MIL03 | Settimo Milanese | istanza | 20/02/2023 | D |
| P032 | ML9 | Settimo Milanese | istanza | non verificato | D |

*Tabella 10.2. Righe in provincia di Milano: stato, data a cui è attestato, tipo di prova.*

| ID | Potenza dichiarata (definizione) | Investimento (mld €) | Fonti |
|---|---|---|---|
| P001 | circa 400 MW, massimo dichiarato, non definita | 5,3 | F025, F046, F047, F171, F191, F202 |
| P002 | 1.010 MWt, gruppi di emergenza | non verificato | F027, F043, F191 |
| P003 | 132 MWt, gruppi di emergenza | non verificato | F026, F043, F189, F205 |
| P004 | 270 MWt, gruppi di emergenza | non verificato | F028, F043, F190 |
| P006 | non verificato | non verificato | F030, F031, F208 |
| P019 | 60 MW, indicati come consumo | 2 [O] | F041 |
| P024 | 32 MW IT [O] | oltre 0,35 [O] | F049, F044 |
| P027 | non verificato | non verificato | F045, F046 |
| P028 | 61,9 MW, non definita | non verificato | F191 |
| P031 | 64 MWt, gruppi di emergenza [O] | non verificato | F142, F182 |
| P032 | non verificato | non verificato | F153 |

*Tabella 10.3. Righe in provincia di Milano: potenza con la sua definizione, investimento dichiarato, fonti. Le colonne non si sommano.*[^c10-tab-milano]

**Sud di Milano.** Tra Zibido San Giacomo e Lacchiarella ci sono tre righe. Il campus K2 è stato dichiarato di preminente interesse strategico nazionale; alla data del comunicato del ministero l'autorizzazione unica non era rilasciata [D, F025]. Il comunicato indica una capacità «fino a circa 400 MW» e un investimento di circa 5,3 miliardi di euro, senza definire i MW [D, F025]; a giugno lo stesso ministero, riferendo l'incontro con il proponente, aveva scritto «circa 300 MW» [D, F169] ⟦DA CONFERMARE: A050⟧.[^c10-k2] Il Comune di Zibido segnala una variante urbanistica in corso e aree a destinazione agricola [D, F047, F171]. Il secondo progetto di Lacchiarella, Campus Apto, è noto da un procedimento ministeriale di cui si conosce il titolo, con 1.010 MWt di gruppi di emergenza [D (solo titolo), F027]: oltre la soglia di 300 MWt, quindi di competenza statale [D, F043]. Secondo la stampa è in VIA, su quasi 23 ettari di area «greenfield», con 160 gruppi diesel di emergenza e 300 MW di definizione non indicata [D via stampa, F191]; la stessa testata lo tratta come distinto dal campus K2.[^c10-apto] La terza riga è un progetto Amazon a Zibido, in via Longarone, in VIA secondo la stampa, con 61,9 MW non definiti [D via stampa, F191].

Rozzano e Segrate compaiono con il solo titolo di procedimenti ministeriali: 270 MWt per l'ampliamento del data center Noovle e 132 MWt per l'area ex CISE [D (solo titolo), F028, F026]. Entrambe le cifre stanno nella fascia regionale di 50-300 MWt [D, F043]; la competenza effettiva e lo stato dei procedimenti non sono verificati.[^c10-competenza] A Opera la stampa riferisce una presentazione pubblica del 2 luglio 2026 per un progetto EdgeConneX con 60 MW indicati come consumo [D via stampa, F041].[^c10-opera]

**Ovest di Milano.** Settimo Milanese ha tre righe di sito e compare in due programmi. Vantage dichiara per MXP2 32 MW IT e oltre 350 milioni di euro [O, F049]; il decreto di nomina del commissario colloca MXP2 a Settimo Milanese [D, F044]. Come ordine di grandezza, 32 MW IT sono circa l'8% dei 414 MW IT stimati installati nell'area di Milano a fine 2025 [S, C10-IT-su-installato, su F091] ⟦DA CONFERMARE: A017⟧.[^c10-mxp2] Gli altri due siti sono procedimenti di verifica di assoggettabilità a VIA presentati da Microsoft (MIL03, 64 MWt nei documenti del proponente del 2023) [O, F142, F182] ed Equinix (ML9) [D, F153]; l'esito di entrambi non è verificato. A Rho e Pero Amazon Data Services Italy ha presentato nel 2024 uno screening di valutazione di incidenza per due edifici, con connessione in alta tensione dalla stazione Terna di Bollate [D, F045]; il documento non riporta potenze.

**Milano città.** L'unica riga nel comune capoluogo è l'ex cotonificio Cederna, classificata come ipotesi (§ 10.7).

## 10.4 Altre province lombarde

Lodi ha cinque righe di sito, Pavia quattro, Brescia tre [S, C10-province].

| ID | Progetto | Comune (prov.) | Stato | Data | Prova |
|---|---|---|---|---|---|
| P005 | Bornasco (MASE 8791) | Bornasco (PV) | non verificato | non verificato | D (solo titolo) |
| P007 | Casalpusterlengo | Casalpusterlengo (LO) | istanza | 16/11/2026 | D via stampa |
| P008 | Tavazzano 5.0 | Tavazzano con V. (LO) | non verificato | non verificato | D via stampa |
| P009 | Campus Vantage (centrale EP) | Tavazzano; Montanaso (LO) | annuncio | non verificato | D via stampa |
| P010 | Ex raffineria Gulf | Bertonico; Turano L. (LO) | in costruzione | 16/11/2026 | D via stampa |
| P011 | Ex Polenghi | Lodi (LO) | ipotesi | 16/11/2026 | D via stampa |
| P012 | Cascina Colombara | Certosa di Pavia (PV) | istanza | 18/05/2026 | D via stampa |
| P018 | Data center Montirone | Montirone (BS) | ipotesi | 26/11/2026 | non verif. (lettera) |
| P025 | Via Averolda | Travagliato (BS) | istanza | 25/07/2026 | D via stampa |
| P029 | Bornasco, Microsoft | Bornasco (PV) | non verificato | non verificato | D via stampa |
| P030 | Bornasco, Vld | Bornasco (PV) | non verificato | non verificato | D via stampa |
| P033 | Intred, via Milano | Brescia (BS) | non verificato | non verificato | D |

*Tabella 10.4. Righe nelle province di Lodi, Pavia e Brescia: stato, data, prova.*

| ID | Potenza dichiarata (definizione) | Investimento (mld €) | Fonti |
|---|---|---|---|
| P005 | superiore a 50 MWt (dal titolo) | non verificato | F029, F188, F207 |
| P007 | non verificato | non verificato | F032, F203, F195, F210 |
| P008 | non verificato | non verificato | F032 |
| P009 | non verificato | 3,79 | F032 |
| P010 | non verificato | non verificato | F032 |
| P011 | non verificato | non verificato | F032 |
| P012 | non verificato | non verificato | F033 |
| P018 | 100 MW richiesti in connessione | non verificato | F040 |
| P025 | 120 MW, non definita | non verificato | F048 |
| P029 | non verificato | non verificato | F188, F207 |
| P030 | meno di 50 MW indicativi [O] | non verificato | F188 |
| P033 | non verificato | non verificato | F183 |

*Tabella 10.5. Righe nelle province di Lodi, Pavia e Brescia: potenza, investimento, fonti.*[^c10-tab-province]

**Lodigiano.** Tutte le righe lodigiane vengono dalla stampa, in gran parte da un solo articolo del 16 novembre 2026 [F032]. L'ex raffineria Gulf di Bertonico e Turano Lodigiano, legata a EdgeConneX, è l'unica riga della rassegna in costruzione, autorizzata nel 2025 secondo la stessa fonte [D via stampa, F032]. A Tavazzano la stampa descrive due iniziative, un campus Vantage presso la centrale EP, con un investimento di 3,79 miliardi, e un progetto chiamato «Tavazzano 5.0», contro cui il Consiglio comunale ha votato un atto di indirizzo il 9 ottobre [D via stampa, F032].[^c10-tavazzano] A Casalpusterlengo la società Cimi ha depositato un piano attuativo in variante al PGT per un'area di oltre 100.000 m², sottoposto a verifica di assoggettabilità a VAS; la conferenza era fissata al 28 luglio 2026 [D via stampa, F203, F195] e l'esito non è noto.[^c10-casale] A Lodi, l'ex Polenghi è solo un'ipotesi di riconversione [D via stampa, F032].

**Pavese.** Bornasco ha tre righe: un procedimento ministeriale con gruppi di emergenza oltre 50 MWt [D (solo titolo), F029] e due progetti descritti da un'inchiesta del maggio 2025, uno di Microsoft su un lotto di circa 165.000 m² e uno di Vld, per cui il proponente indica meno di 50 MW [D via stampa, F188; O, F188]. Che il procedimento ministeriale coincida con uno dei due non è provato.[^c10-bornasco] A Certosa di Pavia il progetto di Cascina Colombara, da sottoporre a VAS secondo la stampa, ha suscitato una raccolta firme e una risposta della Giunta regionale che riconosce criticità su suolo, paesaggio e falda [D via stampa, F033].

**Bresciano.** A Travagliato la stampa riferisce un progetto di East Gate in fase preliminare, con 120 MW non definiti e una conferenza dei servizi provinciale sulla connessione convocata per il 24 agosto 2026 [D via stampa, F048]. A Brescia un data center di Intred è noto da una valutazione di impatto acustico allegata a una variante al PGT [D, F183]; potenza e stato non sono indicati. Montirone compare solo in una lettera a un giornale [F040].[^c10-montirone]

## 10.5 Altre regioni

Le sei righe fuori dalla Lombardia sono tutte annunci; nessuna ha un atto autorizzativo letto [S, C10-stato-regione].

| ID | Progetto | Comune (prov.) | Stato | Data | Prova |
|---|---|---|---|---|---|
| P017 | Cavour Hyperscale Campus | Trino (VC) | annuncio | 24/07/2026 | D |
| P020 | Adriatic DC Bari | Bari (BA) | annuncio | 03/06/2025 | D via stampa |
| P021 | Adriatic DC Brindisi | Brindisi (BR) | annuncio | 03/06/2025 | D via stampa |
| P022 | Adriatic DC Hub | non verificato | annuncio | 03/06/2025 | D via stampa |
| P023 | Digital Vault Sulcis | Gonnesa (SU) | annuncio | 04/08/2026 | D |
| P026 | Ex ILTE | Moncalieri (TO) | annuncio | non verificato | non verif. (stampa) |

*Tabella 10.6. Righe in Piemonte, Puglia e Sardegna: stato, data, prova.*

| ID | Potenza dichiarata (definizione) | Investimento (mld €) | Fonti |
|---|---|---|---|
| P017 | 300-400 MW, non definita (stampa) | circa 4 | F036, F039, F025, F212 |
| P020 | 200 MW, non definita | circa 2 (iniziale) | F037 |
| P021 | 500 MW, non definita | non verificato | F037, F211 |
| P022 | 1.500 MW, non definita | non verificato | F037 |
| P023 | circa 30 MW IT, fase 1 [O]; 100 MW potenza totale di sito, massimo [O] | 1,49 | F025, F038, F051 |
| P026 | 576 MW, capacità elettrica totale prevista | non verificato | F050 |

*Tabella 10.7. Righe in Piemonte, Puglia e Sardegna: potenza, investimento, fonti.*[^c10-tab-regioni]

In Piemonte, il campus di Trino, nell'area dell'ex centrale, è presentato dalla Regione con favore, con attenzione alle fasi autorizzative [O, F036]; il ministero lo include tra i programmi di interesse strategico, con circa 4 miliardi [D, F025] ⟦DA CONFERMARE: A014⟧. La Regione indica come previsti la conferenza dei servizi entro la fine del 2026, l'autorizzazione unica nel 2027 e il primo lotto in esercizio nel 2028 [D, F036].[^c10-trino] A Moncalieri la stampa riferisce 576 MW di capacità elettrica totale prevista per l'area ex ILTE [F050].[^c10-moncalieri]

In Puglia le tre righe di Adriatic DC vengono dalle dichiarazioni del proponente riportate da un articolo del giugno 2025 [D via stampa, F037]: 200 MW a Bari, 500 a Brindisi e 1.500 per un hub non localizzato, con definizione non indicata. Nessun atto del 2026 è stato trovato.[^c10-adriatic]

In Sardegna, Digital Vault Sulcis a Gonnesa è stato dichiarato di preminente interesse strategico nazionale, con un investimento di circa 1,49 miliardi [D, F025]; l'autorizzazione non è verificata.[^c10-sulcis] Il proponente dichiara 30 MW IT nella prima fase, un'espansione a 50-60 MW IT e 100 MW di potenza totale di sito, con esercizio nel 2030 subordinato alle autorizzazioni [O, F051]. I 30 MW IT della prima fase sono circa il 5% dei 609 MW IT stimati installati in Italia a fine 2025 [S, C10-IT-su-installato, su F091].

## 10.6 Programmi multi-sito e sovrapposizioni

Il comunicato del ministero del 4 agosto 2026 elenca, oltre a K2 e Sulcis, altri programmi di interesse strategico nazionale [D, F025] ⟦DA CONFERMARE: A014⟧. Quattro sono righe a sé nella rassegna.

| ID | Programma | Comuni | Data | Investimento (mld €) | Fonti |
|---|---|---|---|---|---|
| P013 | Amazon | Rho; Pero; Zibido S. G. | 04/08/2026 | circa 1,2 | F025 |
| P014 | Vantage | Melegnano; Settimo M.; Cornaredo; Tavazzano | 02/10/2025 | 8 | F025, F044, F049 |
| P015 | EdgeConneX | Opera; Pieve Emanuele; Bertonico | 04/08/2026 | circa 3 | F025 |
| P016 | Equinix per l'Italia | Settimo M.; Cusago | 04/08/2026 | circa 4 | F025, F039 |

*Tabella 10.8. Programmi multi-sito: tutti in stato «annuncio», prova D, potenza non verificata. Gli importi non si sommano tra loro né con le righe dei siti.*[^c10-tab-programmi]

Una dichiarazione di interesse strategico non è un'autorizzazione: per K2 e Sulcis il ministero scrive che l'autorizzazione unica non è ancora rilasciata [D, F025]. Per il programma Vantage è stato nominato un commissario straordinario; il decreto cita la delibera del Consiglio dei ministri del 2 ottobre 2025, tre siti (Melegnano, Settimo Milanese, Cornaredo) e un valore non inferiore a un miliardo, la soglia di legge [D, F044]. Tavazzano compare nel comunicato del ministero ma non nel decreto [D, F025, F044] ⟦DA CONFERMARE: A014⟧. L'operatore dichiara 96 MW IT per MXP1 e MXP2 insieme [O, F049], circa il 23% dei 414 MW IT dell'area di Milano a fine 2025 [S, C10-IT-su-installato, su F091]; la cifra non copre Cornaredo e Tavazzano e non è la potenza del programma.

Le relazioni tra righe sono undici; una sola è provata.[^c10-coppie]

- *Provata:* MXP2 (P024) è parte del programma Vantage (P014), per la sigla comune nel decreto e nel comunicato dell'operatore [D, F044; O, F049].
- *Probabili, non provate:* Rho e Pero (P027) e via Longarone a Zibido (P028) nel programma Amazon (P013); Bertonico (P010) e Opera (P019) nel programma EdgeConneX (P015); il campus di Tavazzano (P009) nel programma Vantage (P014); ML9 (P032) nel programma Equinix (P016). La coincidenza di comune e proponente è un indizio, non una prova [S].
- *Incerte:* il procedimento ministeriale di Bornasco (P005) e i progetti Microsoft (P029) e Vld (P030); «Tavazzano 5.0» (P008) e il campus Vantage (P009); il campus K2 (P001) e Campus Apto (P002), che la stampa tratta come distinti [D via stampa, F191].

A Rho, un esposto alla Corte dei conti riguarda un data center nell'area ATU4 [D via stampa, F163]. Proponente e potenza non sono indicati, quindi non ha una riga: può coincidere con P027.

## 10.7 Il caso Cederna, una riga tra le altre

Nella rassegna l'ex cotonificio Cederna è la riga P006: stato «ipotesi», data 10 novembre 2026, prova «D via stampa». Tre articoli, del 29 settembre, del 1° novembre e del 10 novembre 2026, riferiscono una trattativa tra il gruppo proprietario e un fondo straniero non nominato, senza istanze presentate [D via stampa, F031, F030, F208]. Dettagli e posizioni sono nel capitolo 9 (§ 9.8).

Messo accanto alle altre righe, il caso ha tre caratteristiche. È l'unica riga nel comune di Milano. È una delle tre ipotesi, insieme all'ex Polenghi di Lodi e a Montirone, cioè una delle righe con la prova più debole sullo stato. Ed è una delle quindici righe senza alcuna cifra di potenza [S, C10-grandezze-potenza]: l'ultimo articolo parla di «decine di megawatt», senza valore né atto [D via stampa, F208].[^c10-cederna-potenza] Secondo la stampa l'iter richiederebbe un parere di Terna sulla connessione [D via stampa, F030]. Il Comune di Milano non ha espresso posizioni nelle fonti lette ⟦DA CONFERMARE: A061⟧.

## 10.8 Che cosa la rassegna dice su acqua, calore e gruppi di emergenza

Per singolo progetto le fonti lette dicono poco. Nessuna riga ha un fabbisogno idrico dichiarato in un atto ⟦DA CONFERMARE: A031⟧; le citazioni sull'acqua sono contestazioni di comitati e cittadini, per esempio a Travagliato [O, F048] e a Gonnesa [O, F038]. Sul recupero di calore ci sono dichiarazioni: Noovle presenta per Rozzano la cessione di calore al teleriscaldamento [O, F190], il ministero cita il recupero di calore per il programma Equinix [O, F039] ⟦DA CONFERMARE: A034⟧. Sui gruppi di emergenza la rassegna ha le potenze termiche di cinque procedimenti e, per Apto, il numero di 160 gruppi secondo la stampa [D via stampa, F191]; ore di funzionamento ed emissioni annue autorizzate non sono note per nessun sito ⟦DA CONFERMARE: A039⟧.

Anche i tempi effettivi delle procedure non si ricavano: per MIL03 il documento più recente letto è del 2023, per Rho e Pero del 2024, e l'esito non è verificato in nessuno dei due casi ⟦DA CONFERMARE: A027⟧.

## 10.9 Le tesi a confronto

La rassegna è usata da due letture opposte. Le presentiamo nella versione più solida che le fonti consentono, poi diciamo che cosa i dati della rassegna permettono di valutare.

**Tesi 1: i progetti sono investimenti da accompagnare, e molti riusano aree già costruite** [O]. Il governo ha dichiarato di interesse strategico nazionale programmi per miliardi di euro in Lombardia, Piemonte e Sardegna [F025]. Diversi progetti stanno su aree dismesse o già trasformate: l'ex raffineria di Bertonico, con sindaci favorevoli [F032]; l'area ex CISE a Segrate, che per il sindaco ha un impatto minore dell'ipotesi logistica precedente e recupera volumetrie esistenti [F205]; l'ex centrale di Trino [F036]; un'ex miniera nel Sulcis [F025]. Alcuni proponenti presentano il recupero di calore per le reti locali [F190]. I Comuni ricevono compensazioni, come riferito per Opera [F041]. Le dichiarazioni di interesse strategico, inoltre, non sostituiscono le valutazioni: VIA, VAS e verifiche di assoggettabilità sono previste o in corso per diversi siti [F025, F045, F153, F203].

**Tesi 2: i progetti si accumulano in poche aree senza una valutazione d'insieme, e una parte occupa suolo agricolo** [O]. Le righe si concentrano tra il sud di Milano, il Pavese e il Lodigiano, dove più progetti vicini sono valutati ciascuno per conto proprio; la mozione per la moratoria chiede di sospendere i nuovi procedimenti finché non ci sia un piano [F202]. Alcuni siti sono su terreni agricoli o «greenfield»: Zibido [F047, F171], Apto [F191], Bornasco [F188], Certosa di Pavia, dove la Giunta regionale riconosce criticità su suolo e falda [F033]. I comitati chiedono la VAS e temono i gruppi diesel [F032, F195]; a Rho un esposto contesta il valore attribuito all'area [F163]. Le cifre su acqua ed emissioni, aggiungono, non sono pubbliche per progetto.

**Che cosa dicono i dati della rassegna** [S]. Le due tesi descrivono righe diverse della stessa tabella, ed entrambe trovano casi a sostegno: la rassegna contiene sia aree dismesse sia aree agricole, e non contiene un censimento per stabilire quale tipo prevalga ⟦DA CONFERMARE: A012⟧. La concentrazione geografica è verificabile come conteggio di righe (24 delle 27 righe lombarde stanno nelle province di Milano, Lodi e Pavia [S, C10-province]), ma il cumulo di potenza non si può calcolare, perché due righe su 33 hanno una potenza IT e nessuna ha la potenza in prelievo [S, C10-completezza]. La tesi 1 si appoggia a dichiarazioni di strategicità e a importi che non sono autorizzazioni né spese effettuate ⟦DA CONFERMARE: A046⟧; la tesi 2 si appoggia a posizioni note quasi solo dalla stampa (capitolo 9, § 9.7). Il disaccordo su quanto pesino suolo e investimenti è di valore e i dati non lo risolvono; quello su quanta potenza arriverà e dove è di fatto, e richiede gli atti dei procedimenti, oggi in gran parte non letti.

## 10.10 Dove controllare

Le indicazioni seguenti servono a chi vuole verificare da sé. Per ciascuna diciamo se l'abbiamo verificata leggendo la pagina ⟦DA CONFERMARE: A013⟧.

- **Ministero dell'Ambiente, portale delle valutazioni ambientali** (va.mite.gov.it). Ha una scheda per ogni procedimento di VIA statale; i numeri dei procedimenti di Segrate, Lacchiarella, Rozzano e Bornasco sono 10977, 11503, 11715 e 8791 [F026-F029]. *Non verificato come modalità di consultazione:* le schede non si sono aperte con i nostri strumenti; si sono letti invece singoli documenti allegati, raggiungibili come file (Rho e Pero [F045], MIL03 [F142, F182], ML9 [F153]).
- **Regione Lombardia, procedimento unico centri dati** [F013, F043] e pagina sui procedimenti autorizzatori dei data center [F204]. *Verificato:* pagine lette, aggiornate al 24 novembre e al 2 settembre 2026; spiegano competenze e norme, ma non elencano i progetti.
- **Presidenza del Consiglio, Amministrazione trasparente, commissari straordinari.** *Verificato* per il decreto del programma Vantage [F044]; per gli altri programmi non sono stati trovati decreti ⟦DA CONFERMARE: A014⟧.
- **Ministero delle Imprese, comunicati stampa** [F025, F169]. *Verificato:* riportano le dichiarazioni di interesse strategico, senza numero della delibera.
- **Siti dei Comuni.** *Verificato* per Zibido San Giacomo (comunicati e report dell'incontro in Regione [F047, F171]), Rho (risposta a un'interpellanza [F174]) e Brescia (allegati della variante al PGT [F183]). *Non verificato* per gli altri Comuni, compreso l'albo pretorio del Comune di Milano ⟦DA CONFERMARE: A061⟧.
- **Per il caso Cederna.** Nessun atto è stato trovato. Se un'istanza venisse presentata, dovrebbe comparire in uno dei canali sopra, a seconda della potenza termica dei gruppi di emergenza: Regione tra 50 e meno di 300 MWt, Stato oltre [D, F043]. È una deduzione dalla norma regionale, non una verifica [S].

## 10.11 Cosa non si sa

- Quanti progetti esistono: la rassegna conta 33 righe, non siti, e ha lacune regionali dichiarate ⟦DA CONFERMARE: A012⟧.
- Quanta potenza elettrica chiederanno i progetti: nessuna riga ha la potenza in prelievo; due hanno una potenza IT, dichiarata dal proponente ⟦DA CONFERMARE: A017⟧.
- Lo stato di Segrate, Rozzano e Bornasco, noti solo dal titolo del procedimento, e l'esito delle verifiche di MIL03, ML9 e Rho-Pero.
- L'esito della VAS di Casalpusterlengo e della conferenza di Travagliato.
- Gli atti dei programmi Amazon, EdgeConneX ed Equinix e la base dell'inclusione di Tavazzano nel programma Vantage ⟦DA CONFERMARE: A014⟧.
- Quale cifra di potenza valga per il campus K2 ⟦DA CONFERMARE: A050⟧.
- Che cosa comprendono gli investimenti dichiarati ⟦DA CONFERMARE: A046⟧.
- Fabbisogno d'acqua, calore recuperato e ore dei gruppi di emergenza per singolo sito ⟦DA CONFERMARE: A031⟧ ⟦DA CONFERMARE: A034⟧ ⟦DA CONFERMARE: A039⟧.
- Per il Cederna: chi sia il fondo, quale potenza, se e quando sarà presentata un'istanza, e la posizione del Comune di Milano ⟦DA CONFERMARE: A061⟧.

[^c10-criterio]: I criteri di ogni passaggio, con le fonti aperte, sono in `dati/LEGGIMI_progetti.md`. Nel passaggio C10.2 due pagine sono risultate duplicati di fonti già registrate e sono state eliminate.
[^c10-assenze]: L'assenza di righe per un'area indica che la ricerca non le ha trovate o non le ha cercate, non che non esistano progetti.
[^c10-data-stato]: Per Casalpusterlengo, Bertonico e Lodi la data dello stato è quella dell'articolo [F032]; per Vantage è la data della delibera citata nel decreto [F044]; per i programmi Amazon, EdgeConneX ed Equinix è la data del comunicato, perché la data delle delibere non è indicata.
[^c10-tab-stati]: Righe, non siti; programmi e siti si sovrappongono. Le classificazioni come «istanza» di Casalpusterlengo, Certosa di Pavia e Travagliato vengono dalla stampa e sono da confermare sugli atti.
[^c10-p023-doppia]: La riga di Gonnesa (P023) ha sia una potenza IT sia una potenza totale di sito, quindi compare in due gruppi; la riga MXP2 (P024) ha solo la potenza IT.
[^c10-tab-milano]: Le potenze termiche di P002, P003 e P004 vengono dai soli titoli dei procedimenti; per P003 un blog di un attivista attribuisce i 132 MWt alla prima fase e a un decreto ministeriale non letto [O, F189]. Gli importi di P024 e la potenza IT sono dichiarati dall'operatore; i 2 mld di P019 sono citati da una consigliera di opposizione, non dal proponente [O, F041]. I 64 MWt di P031 vengono da documenti del proponente, uno in bozza, con incongruenze interne [F142, F182].
[^c10-k2]: La stampa attribuisce i 400 MW a un decreto «del 5 agosto» [F191], mentre il comunicato è del 4 agosto 2026 [F025]. Il report dell'incontro in Regione del 26 maggio 2026 indica una sottostazione Terna condivisa da sei richieste di allacciamento, senza MW [F171]; l'autore del documento non è indicato.
[^c10-apto]: I 300 MW non sono attribuiti a un atto e la definizione non è indicata; restano separati dai MWt. Il fascicolo del procedimento non è stato letto, quindi stato e data vengono dall'articolo.
[^c10-competenza]: La competenza effettiva non è verificata: per i siti di interesse strategico nazionale la competenza è statale anche sotto i 300 MWt [D, F013]. Una pagina regionale aggiornata al 2 settembre 2026 non elenca questi procedimenti [F204].
[^c10-opera]: La definizione dei 60 MW non è indicata dalla fonte; il dataset li registra come consumo. Il collegamento con il programma EdgeConneX è una nostra lettura [S]. L'articolo riferisce anche compensazioni al Comune e posti di lavoro, cifre per cui le fonti lette non danno un termine di confronto.
[^c10-mxp2]: I 414 MW IT sono una ricostruzione dal confronto di due fonti (capitolo 9, § 9.1) e il perimetro di «Milano» non è precisato. L'entrata in esercizio di MXP2, attesa dall'operatore per la primavera 2026, non è verificata; il rapporto è un ordine di grandezza, non una crescita.
[^c10-tab-province]: Tutte le righe lodigiane e tre pavesi su quattro vengono da stampa. L'investimento di P009 è riferito dalla stampa. I MW di P030 sono indicativi, dichiarati dal proponente e contestati secondo l'inchiesta, del maggio 2025. Un riepilogo di stampa senza atti [F207] riporta un'altra soglia di potenza termica per Bornasco, non usata.
[^c10-tavazzano]: L'anno dell'atto del 9 ottobre (2026) è dedotto dall'articolo. L'articolo tratta le due iniziative come distinte; un collegamento non è escluso. Montanaso Lombardo non compare né nel comunicato del ministero né nel decreto Vantage [F025, F044]. L'interesse strategico del campus è riferito dalla stampa e non è confermato su atto.
[^c10-casale]: Un articolo del 16 novembre cita un decreto del 2 novembre senza anno, che può riferirsi all'avvio del procedimento (2025) o all'esito della verifica (2026) [F032, F203]. A settembre 2026 il comitato CasaleRespira riferisce una risposta della Regione che chiede approfondimenti su energia, acqua, suolo e ambiente [O, F210]; l'atto non è stato letto. Un articolo chiama l'area Lever Gibbs e non cita Cimi [F195]: l'identificazione è da confermare.
[^c10-bornasco]: Un riepilogo di stampa senza atti attribuisce a Microsoft i generatori di Bornasco [F207]; la lottizzazione del progetto Vld è stata approvata in giunta il 3 aprile 2025 secondo l'inchiesta, ma non è un'autorizzazione del data center [F188].
[^c10-montirone]: La lettera riporta 100 MW richiesti in connessione, attribuiti a una rilevazione di stampa del 30 settembre 2026 di cui non indica la testata; nessuna fonte primaria.
[^c10-tab-regioni]: La potenza di P017 viene solo dalla stampa [F039]. P026 viene da una scheda la cui fonte non è stata rileggibile al controllo; l'anno dell'articolo non è indicato. P023: il ministero indica una capacità di circa 30 MW senza definizione [F025]; i dati di fase vengono dal comunicato del proponente [F051]; un quotidiano indica circa 1,5 mld [F038].
[^c10-trino]: L'interlocutore citato dalla Regione è TechBau; il proponente non è dichiarato. Un database commerciale senza fonti indica il 2029 invece del 2028 [F212]; nessun atto o notizia datata dopo il 24 luglio 2026 è stato trovato.
[^c10-moncalieri]: La fonte è un sito di settore che cita una testata locale; la scheda non è stata riletta al controllo e tutti i dati vengono dalla sola scheda. Secondo lo stesso articolo il progetto era in consultazione pubblica.
[^c10-adriatic]: Un database commerciale senza fonti riferisce che a luglio 2026 non risultavano domande formali per Brindisi [F211]; non è verificato. La Regione Puglia è indicata come promotrice dell'iniziativa con un gruppo di lavoro, senza dichiarazioni dirette [F037].
[^c10-tab-programmi]: L'elenco dei programmi oltre K2 e Sulcis viene da un'integrazione della scheda del comunicato non ancora riscontrata sulla pagina; anche il totale «oltre 25 mld» per sette programmi dipende da essa. Per Vantage la data è quella della delibera citata nel decreto; per gli altri programmi è la data del comunicato. Il periodo 2026-2033 di Equinix viene solo dalla stampa [F039].
[^c10-coppie]: L'elenco delle undici coppie è in `scenari/capitolo_10_calcoli.json` (C10-sovrapposizioni), ricavato dalle note del dataset.
[^c10-sulcis]: Un quotidiano locale, di data non verificata, riporta lo stato autorizzativo come non verificato e posizioni contrarie di comitati [F038]. Il proponente subordina cantiere ed esercizio alle autorizzazioni [O, F051].
[^c10-cederna-potenza]: «Decine di megawatt» non indica valore, definizione né fonte; non è confrontabile con le altre righe. L'articolo non nomina il fondo né cita atti.
