# Capitolo 4: confronto tra fonti (blocco C4.2, 2026-12-04)

Base: solo schede (F008, F009, F017, F019, F046, F048, F057, F064, F097, F113, F115, F117-F123, F125-F134). Quasi tutte sono letture parziali o estrazioni automatiche. Etichette: **[D]** dato su fonte, **[S]** stima o calcolo proprio, **[O]** opinione o previsione di un attore. Le cifre di comunicati dei proponenti sono previsioni: [O] anche se la fonte è primaria.

## 1. Cosa risulta per domanda

**Q1. Che cosa si misura.**
- Prelievo: acqua estratta da fonti naturali; input: acqua immessa dal sistema di approvvigionamento (diversa dal prelievo per le perdite di rete); consumo: input meno scarichi [D] [F117].
- WUE secondo EN 50600-4-9: consumo idrico del data center diviso energia IT, in MWh [D] [F115, anteprima di terzo]. Il prelievo non compare nell'estratto; l'esponente dell'unità (m³) manca.
- Reg. delegato 2024/1364: WUE = WIN/EIT, con WIN acqua **in ingresso** [D] [F008]. È una grandezza diversa dal WUE di F115 (consumo): i due valori non vanno confrontati né sommati.
- Direttiva 2023/1791, All. VII: indicatori sull'acqua tra le informazioni da pubblicare per i centri da 500 kW IT; i dati dei singoli centri restano riservati, pubblicazione aggregata per Stato [D] [F097, F008]. Nessun dato aggregato italiano risulta letto.
- Acqua diretta: cinque categorie (servizi, umidificazione, rigetto evaporativo, riempimento dei circuiti, adiabatico) [D] [F117]. Acqua indiretta: quella della produzione elettrica (EWIF, L/kWh generato) [D] [F117].
- F127 definisce il WUE come litri consumati per "kWh elettrico" [O, fonte di parte], senza dire se il kWh è IT o totale: definizione da non usare.
- Copertura: **parziale** (A029).

**Q2. Tecnologie e scambio elettricità-acqua.**
- PUE autodichiarati 2017, 288 siti del Codice di condotta UE: medie tra 1,81 e 1,89 per aria diretta, aria indiretta, acqua diretta, acqua indiretta e "nessun free cooling", con intervalli da 1,10 a 2,83 [D] [F126]. Nessun dato idrico per tecnologia; la misura del consumo d'acqua era attuata dallo 0,4% dei siti [D] [F126].
- Simulazione, perimetro del solo raffreddamento, modulo da 10 kW IT, 57 città: liquido con torre evaporativa a circuito chiuso, WUE 0,38-2,63 L/kWh IT secondo il clima; liquido con dry cooler, WUE in sito nullo; PUE 1,07-1,08 per entrambi; il secco ha PUE più basso nel 75,6% delle combinazioni; il liquido riduce l'energia di raffreddamento del 25-56% rispetto all'aria [D, risultato di modello] [F128].
- Tabella di sintesi, dati prevalentemente USA (WUE diretto, L/kWh IT): torre evaporativa 1,99-4,00; economizzatore ad aria 0,50-1,80; ibrido 0,30-1,50; aria a secco circa 0, con PUE 1,25-1,40 e più acqua indiretta [D] [F129].
- Liquido con acqua calda: ingresso fino a circa 24 °C, uscita circa 38 °C, torri evaporative indirette, 60 kW per rack in un sito HPC [D] [F057].
- Quota del raffreddamento (USA, 2014): 13,3% con PUE 1,2, 49,2% con PUE 2,5; base da verificare [D] [F064].
- Copertura: **parziale** (prima scarsa). Manca il clima padano (A030).

**Q3. Quanta acqua.**
- Esempi USA 2030 costruiti dagli autori: WUE 2,5 L/kWh IT (aria con rigetto evaporativo, PUE 1,75) contro 0,22 (liquido, PUE 1,04); EWIF 7,6 contro 1,11 [D, esempio illustrativo] [F117]. Il risultato varia di oltre 20 volte [D] [F117].
- Riempimento iniziale: 468.000-1,5 milioni di litri per 100 MW IT [S degli autori] [F117].
- Variazione stagionale nello stesso impianto: 1,3-2,5 L/kWh [D] [F129]; WUE cumulativo hyperscale 0,09-1,80 [D] [F129].
- F019 (LBNL): parte acqua **non letta** (accesso negato). F127: nessun valore idrico.
- Progetti lombardi: nessun fabbisogno dichiarato letto (A031). F046 e F048 riportano solo contestazioni sul consumo d'acqua [O via stampa].
- Copertura: **scarsa** per l'Italia; **parziale** per i parametri generali.

**Q4. Denominatore.**
- Prelievi per uso potabile 2024: Italia 8,87 miliardi di m³; Lombardia 1,42 miliardi di m³, 16,0% [D] [F125]. Solo uso potabile.
- Milano: tutta l'acqua captata viene dalla falda, circa 400 pozzi attivi [D] [F118]; 193,4 milioni di m³ trattati, 95,5% del totale, anno non indicato [D] [F118]; totale circa 202 milioni di m³ per differenza [S] [F118].
- Al 18-19/10/2026: Po a Piacenza 380 m³/s; laghi tra l'11% (Idro) e il 52% (Iseo) di riempimento [D] [F120]. Istantanea, non media annua.
- Prelievi per tutti gli usi: nell'Elaborato 5 del PTUA 2025, archivio da circa 342 MB non scaricato [D] [F119, F132].
- Copertura: **parziale**, invariata.

**Q5. Regole.**
- Acque sotterranee pubbliche; grandi derivazioni alla Regione, piccole alla Città metropolitana per Milano; soglia di grande derivazione per "tutti gli altri usi" 100 l/s; concessioni industriali fino a 15 anni [D] [F121].
- R.R. 2/2006: disciplina anche l'uso delle acque sotterranee "per scambio termico" (profondità sotto 400 m, temperatura naturale sotto 25 °C); prevede il recupero energetico con pompe di calore; rinvia alla Giunta i criteri per derogare alla reimmissione in falda; le acque restituite non devono modificare i "parametri chimico-fisici" del corpo ricettore; diniego se mancano ricicli possibili [D] [F130]. Nessun limite di temperatura trovato; versione vigente non verificata.
- DGR XII/3768/2025: deflusso ecologico sui prelievi **superficiali**, adeguamento entro il 31/12/2026; nulla sulla falda [D] [F131].
- L.R. 11/2026: secondo un commento legale non registrato, priorità al raffreddamento "ad alta efficienza idrica" con criteri della Giunta [non verificato] [F121]; circuito chiuso e limiti all'acqua di raffreddamento solo via stampa, con formulazioni diverse [D via stampa] [F104, F021, cfr. capitolo 8].
- Copertura: **parziale** (prima scarsa).

**Q6. Calore di scarto.**
- Temperature di recupero: ritorno da liquido 50-60 °C, aria di ritorno 25-47 °C; mandata del teleriscaldamento 45-55 °C; pompe di calore necessarie per alzare la temperatura [D, da studi originali] [F123]. L'impianto F057 esce a circa 38 °C [D] [F057]: sotto la mandata tipica, quindi servirebbe una pompa di calore [S].
- Avalon 3 (Milano, Municipio 6): 2,5 MWt resi disponibili, +15 GWh, 1.250 famiglie, esercizio previsto a inizio 2026 [O, previsione del proponente] [F122, F134]. 3,2 MW di "potenza elettrica assorbita" solo secondo la stampa [F134]; F122 non definisce la base. Stato nel 2026: non verificato.
- A2A-Equinix (Settimo Milanese): fino a 225 GWh/anno a regime, pompe di calore per 72 MW (termici o elettrici non chiarito), +20% circa del calore della rete milanese, firmato un "agreement on terms" il 2/7/2026 [O, previsione dei firmatari] [F133]. Data di esercizio non indicata.
- Copertura: **parziale**; nessuna cifra misurata.

**Q7. Posizioni.** Vedi § 3. Copertura: **squilibrata**: nessun documento diretto di comitati o operatori sull'acqua.

## 2. Discordanze e incongruenze tra schede

1. **WUE in ingresso e WUE di consumo** [F008] contro [F115, F117]: basi diverse.
2. **Perimetro del PUE.** F126: sito intero, misurato, 2017. F128: solo raffreddamento, simulato. F127: valori tipici per classe ASHRAE. F129: aria a secco 1,25-1,40. Le cifre non sono confrontabili tra loro: il PUE 1,07 di F128 non contraddice le medie 1,8 di F126.
3. **Media di settore 2017**: circa 2,5 in F127 contro medie 1,81-1,89 nel campione del Codice di condotta [F126]. Campioni diversi (F126 solo aderenti volontari); F127 non indica la fonte.
4. **Evaporativo**: 1,99-4,00 L/kWh [F129, aria con torre] contro 0,38-2,63 [F128, liquido con torre a circuito chiuso]. Sistemi e climi diversi, non una contraddizione.
5. **"Circuito chiuso" Meta (Indiana)**: 30,3 ML/giorno [F129], senza potenza né WUE. Un volume di questa entità per un circuito chiuso va verificato; senza denominatore la cifra non si usa.
6. **F126**: il testo dice l'acqua indiretta "più efficiente", ma in tabella pareggia "nessun free cooling" (1,81): incoerenza interna della fonte.
7. **F127**: quattro incoerenze interne (probabilità al 110%, somme delle connessioni, quota del raffreddamento 25% o 30%); origine del target PUE ≤ 1,2 non verificata.
8. **Rapporto MWt/MW**: le schede F122 e F134 calcolano 2,5/3,2 = 0,78 [S]. Mette in rapporto potenza termica e potenza elettrica con base non accertata: **da non usare**, come già prescritto dal piano. Lo stesso vale per il confronto 225/15 GWh di F133 (basi diverse).
9. **Coerenza interna di F122** [S]: 15 GWh / 2,5 MWt equivalgono a circa 6.000 ore a piena potenza; compatibile ma non verificabile, perché "+15 GWh" è un incremento senza anno.
10. **Errori di scheda**: in F017 la sezione "Integrazione C4.2" è un titolo vuoto; in F117 numeri di sezione anomali (3.34, 3.41, 2.124) e unità di EWIF "presunta"; in F118 volume senza anno; in F131 "XII/3786" per XII/3768; in F019 l'integrazione acqua non contiene dati.

## 3. Questioni contese

### 3.1 Quanta acqua consuma un data center

**Versione migliore della tesi "consumo rilevante".** Con raffreddamento evaporativo il WUE diretto arriva a 2-4 L/kWh IT [F129], e l'acqua indiretta della produzione elettrica può superare quella diretta (esempio USA: EWIF 7,6 contro WUE 2,5) [F117]. Il consumo è concentrato nelle stagioni calde [F129], quando la risorsa è più scarsa: nell'ottobre 2026 i laghi lombardi erano tra l'11% e il 52% di riempimento [F120]. Comunità e cittadini a Lacchiarella-Zibido e Travagliato contestano il consumo d'acqua [O via stampa] [F046, F048].

**Versione migliore della tesi "consumo contenibile".** Il consumo dipende dalla tecnologia più che dalla presenza del data center: liquido con dry cooler azzera l'acqua diretta di evaporazione [F128]; l'esempio basso di F117 dà 0,22 L/kWh IT. Gli strumenti di trasparenza esistono (WUE obbligatorio dal Reg. 2024/1364 [F008]); IDA presenta il settore come fornitore di calore, non come consumatore critico [O] [F009].

**Valutazione.** Entrambe le tesi usano intervalli documentati, ma di sistemi diversi. Le fonti non dicono quanta acqua consumano i data center lombardi: nessun progetto dichiara un fabbisogno nelle fonti lette e i dati per centro non sono pubblici [F008]. La forchetta generale supera un ordine di grandezza [F117]. La prima tesi usa valori USA (clima, mix elettrico) non trasferibili; la seconda sposta parte del consumo sull'acqua indiretta e sull'energia [F129].

### 3.2 Aria, evaporativo o liquido

**Evaporativo.** Versione migliore: riduce l'energia di raffreddamento; un caso di raffreddamento evaporativo in container riporta -21% di consumo totale [D, studio originale non letto] [F123]. **Aria a secco.** Nessun consumo d'acqua diretto, ma PUE 1,25-1,40 e più acqua indiretta [F129]. **Liquido.** Riduce l'energia di raffreddamento del 25-56% e, con dry cooler, l'acqua diretta di evaporazione [F128]; permette densità di 60 kW per rack [F057] e temperature di recupero più alte [F123].

**Valutazione.** Lo scambio elettricità-acqua è documentato in modo qualitativo coerente [F128, F129, F117]; quantitativamente solo su simulazioni o dati USA. F128 esclude l'acqua indiretta e modella un solo tipo di liquido (cold plate monofase). Nessuna fonte tratta il clima padano: i numeri vanno usati come intervalli di scenario [S], non come valori milanesi.

### 3.3 Acqua di falda

**Versione migliore dell'uso della falda.** L'ordinamento lombardo prevede espressamente l'uso delle acque sotterranee per scambio termico e per recupero energetico con pompe di calore, con reimmissione in falda come regola e concessioni soggette a obblighi di riciclo [D] [F130]; le piccole derivazioni sono rilasciate a livello metropolitano sotto i 100 l/s [F121].

**Versione migliore della cautela.** A Milano tutta l'acqua potabile viene dalla stessa falda [D] [F118]; le acque restituite non devono alterare i parametri chimico-fisici del ricettore [F130], ma nessuna fonte letta fissa limiti di temperatura; il deflusso ecologico copre solo i prelievi superficiali [F131]. I comitati chiedono studi di dispersione termica per ogni insediamento [O via stampa] [F017].

**Valutazione.** Nessuna fonte schedata riporta un data center lombardo raffreddato con acqua di falda, né posizioni dirette di operatori o comitati su questo punto: entrambe le versioni sono ricostruite dall'impianto normativo e restano da attribuire. Il punto decisivo (limiti termici allo scarico in falda) è **non verificato** (A033).

### 3.4 Recupero del calore

**Versione migliore della tesi favorevole.** Il calore dei data center è continuo e può coprire circa il 20% in più del calore della rete milanese in un solo accordo [O] [F133]; Avalon 3 è presentato come primo caso italiano [O] [F122]; IDA lo propone come beneficio locale [O] [F009]; la letteratura riporta utilizzo del calore nel 95-99% delle ore in un caso [F123].

**Versione migliore della tesi scettica.** Le temperature di uscita (25-47 °C ad aria, circa 38 °C in F057) sono sotto la mandata delle reti (45-55 °C) [F123, F057]: servono pompe di calore, che consumano elettricità (72 MW di pompe nel caso Equinix, natura della potenza non chiarita) [F133]. Le quote di recupero variano dal 20% al 96% secondo lo studio [F123], spesso senza denominatore. Le cifre milanesi sono previsioni con clausola di cautela [F133].

**Valutazione.** Il recupero è tecnicamente documentato [F123] e ha due iniziative milanesi con soggetti identificati [F122, F133]. Nessuna cifra misurata; Avalon 3 non risulta in esercizio nelle fonti lette (A034). Le energie (GWh) e le potenze (MWt) non vanno rapportate alla potenza elettrica dei centri finché la base non è definita.

## 4. Cosa la bozza può e non può affermare

**Può affermare:**
- Le definizioni operative di prelievo, input e consumo [F117] e la differenza tra WUE di consumo [F115] e WUE in ingresso del Reg. 2024/1364 [F008].
- Che il WUE diretto varia da circa 0 a 4 L/kWh IT secondo tecnologia e clima nelle fonti lette, con dati soprattutto USA o simulati [F128, F129, F117].
- Che i dati dei singoli centri non sono pubblici [F008].
- Il denominatore potabile lombardo e nazionale 2024 [F125], dichiarato come solo potabile.
- Che a Milano l'acqua potabile viene tutta dalla falda [F118].
- Le regole su concessioni, soglie e scambio termico [F121, F130, F131].
- Le temperature tipiche del recupero di calore [F123] e i due progetti milanesi come previsioni dei proponenti [F122, F133].

**Non può affermare:** quanta acqua consuma o consumerà un data center in Lombardia, a Milano o nel caso Cederna; un WUE o PUE "padano"; che la falda sia usata o vietata per raffreddare data center lombardi, né limiti termici allo scarico; quote dei data center sui prelievi lombardi per tutti gli usi; che Avalon 3 sia in esercizio o quanto calore recuperi; rapporti MWt/MW; cifre idriche da F019, F127, F017, F046, F048.

## 5. Proposta di scenari [S] sull'acqua (da impostare in `scenari/`, non calcolati)

**Acqua diretta (consumo in sito):** W_dir = P_IT × h × u × WUE, in m³/anno con WUE in L/kWh IT (1 L/kWh × 1 GWh = 1.000 m³).
- P_IT: potenza IT di riferimento per modulo (es. 10, 100 MW), dichiarata come ipotesi, non come dato di progetto (A031).
- h = 8.760 ore; u = utilizzo medio: 50% come ipotesi di LBNL per gli USA [F019], da trattare come parametro (intervallo da fissare, per esempio coerente con il capitolo 2).
- WUE, quattro classi: secco ≈ 0 [F128, F129]; ibrido 0,30-1,50 [F129]; liquido con torre a circuito chiuso 0,38-2,63 [F128]; evaporativo a torre 1,99-4,00 [F129]. Estremi USA 0,22-2,5 come controllo [F117].
- Prelievo (se servisse): W_prel = W_dir / r, con r rapporto di consumo 70-90% (evaporativo) o 40-70% (ibrido) [F129].
- Una tantum: riempimento 468.000-1,5 milioni di L per 100 MW IT [F117], tenuto separato dai flussi annui.

**Acqua indiretta (generazione elettrica):** W_ind = P_IT × h × u × PUE × EWIF_IT.
- PUE per classe: intervalli di F128 (solo raffreddamento) e F126 (sito, 2017), dichiarando il perimetro.
- EWIF per il mix italiano: **non disponibile** nelle fonti; F117 dà solo intervalli generali (consumo da 0 a meno di 5 L/kWh) e la dipendenza dalla convenzione sull'idroelettrico (84 contro 4,32 L/kWh). Lo scenario indiretto resta sospeso finché non c'è una fonte italiana.

**Regole di presentazione.** W_dir e W_ind in tabelle separate, mai sommate senza dichiararlo; confronto solo con prelievi della stessa base (consumo con consumo; il denominatore F125 è prelievo potabile e va detto accanto a ogni quota); confronto con la soglia di grande derivazione di 100 l/s [F121] solo per prelievi da corpo idrico, non per acqua di acquedotto.

## 6. Testi proposti per APERTI.md (non applicati)

**A029.** Stato: umano (tre tentativi falliti: pagina ISO bloccata, catalogo IEC senza definizioni, The Green Grid con registrazione). Serve: PDF di EN 50600-4-9 o ISO/IEC 30134-9 in `fonti/forniti/`. Assunzione provvisoria: definizioni di F117; WUE di consumo [F115] e WUE in ingresso [F008] tenuti distinti; la definizione di F127 non si usa.

**A030.** Stato: agente. Coperto in parte: PUE autodichiarati 2017 per tecnologia [F126]; WUE e PUE simulati [F128]; tabella WUE USA [F129]. Manca: clima padano (zona ASHRAE di Milano non verificata; F128 cita solo stazioni di Roma e Sicilia), dati idrici europei per tecnologia. Prossimo tentativo: tabelle per città di F128 e fonti europee recenti. Assunzione: quattro classi di WUE a intervallo (§ 5), nessun valore puntuale.

**A031.** Stato: agente, lunga latenza. Nessun fabbisogno dichiarato nelle fonti C4.2; F046 e F048 riportano solo contestazioni. Prossimo tentativo: documentazione di VIA o verifica dei progetti sui portali MASE e regionale (un allegato regionale ha dato 403). Assunzione: fabbisogno per progetto "non verificato"; scenari per moduli di potenza IT.

**A032.** Stato: agente. Il bilancio per tutti gli usi è nell'archivio "Elaborati PTUA 2025" (circa 342 MB) [F132]: scaricarlo con uno script fuori dal contesto ed estrarre solo l'Elaborato 5. Milano: volume senza anno [F118]; livello della falda non trovato. Assunzione: solo uso potabile [F125], sempre dichiarato.

**A033.** Stato: agente. Letti R.R. 2/2006 [F130] e la pagina sulla DGR 3768/2025 [F131]. Manca: limiti di temperatura per lo scarico in falda e in acque superficiali (D.lgs. 152/2006), la delibera di Giunta prevista dall'art. 3, c. 6, del R.R. 2/2006, versione vigente del regolamento, criteri idrici della L.R. 11/2026. Assunzione: competenze e soglie [F121] e principi del R.R. 2/2006 [F130], senza limiti termici.

**A034.** Stato: agente. Trovato l'accordo A2A-Equinix del 2/7/2026 [F133]; 3,2 MW di Avalon 3 descritti come elettrici solo dalla stampa [F134]. Stato di Avalon 3 nel 2026: non verificato dopo due ricerche. Prossimo tentativo: rapporti di sostenibilità A2A o Retelit 2026; al terzo esito negativo, "non verificato" nel testo. Assunzione: cifre come previsioni dei proponenti [O]; nessun rapporto MWt/MW.
