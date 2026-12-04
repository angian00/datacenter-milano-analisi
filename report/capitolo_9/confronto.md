# Capitolo 9: confronto tra fonti (Milano e Lombardia)

Base: solo schede in `fonti/schede/`, `dati/progetti_data_center.csv`, `report/capitolo_10/sintesi_progetti.md`, voci di `APERTI.md`. Nessuna fonte grezza, nessun accesso web. Redatto il 2026-12-04 da sotto-agente (modello `opus`, Opus 5.5).

Convenzione (A002, risolta): ogni potenza porta definizione e data; nessuna somma tra grandezze diverse. Sigle usate nelle tabelle: **IT** = potenza IT; **NOM** = «nominale» non definita; **RIC** = potenza in prelievo richiesta a Terna; **CON** = potenza connessa; **MWt** = potenza termica dei gruppi elettrogeni.

## 1. Riconciliazione delle cifre di potenza

| Grandezza | Valore | Perimetro | Data del dato | Fonte e tipo |
|---|---|---|---|---|
| IT | 513 MW | Italia | 2024 | [F155] accademica |
| IT | 238 MW | Città metropolitana | 2024 | [F155] |
| NOM | circa 414 MW (68% del nazionale) | Città metropolitana | comunicato 27/02/2026 | [F018] comunicato universitario |
| IT | 609 MW; Milano 414 MW (68%) | Italia; «Milano» | fine 2025 | [F091] accademica |
| CON | 800 MW «nominali connessi»; 14 grandi impianti sotto 1 GW | Lombardia | audizione, 03/11/2026 | [F007] Terna via stampa |
| RIC | 26,25 GW (188 pratiche); area Milano 12,93 GW | Lombardia | maggio 2025 | [F002] primaria |
| RIC | 48,6 GW (316 richieste) | Lombardia | novembre 2026 | [F007] Terna via stampa |
| MWt | 1010, 270, 132; oltre 50 | Lacchiarella, Rozzano, Segrate; Bornasco | titoli MASE, non datati | dataset P002-P005 [F026]-[F029] |

**Riconciliabile.** 414 MW «nominali» [F018] e 414 MW IT [F091] hanno la stessa cifra e la stessa quota (68%); 414/0,68 ≈ 609 MW, il totale nazionale di F091 [S]. Lettura più probabile: stesso database dell'Osservatorio, quindi «nominale» = IT, perimetro Città metropolitana, dato di fine 2025 [S]. Va scritto come ricostruzione, non come dato.

**Non riconciliabile su queste fonti.** Da 238 MW IT (2024, [F155]) a 414 MW IT (fine 2025, [F091]) la Città metropolitana crescerebbe di circa 176 MW in un anno, mentre l'Italia cresce di 96 MW (513 → 609) [S]: il resto d'Italia dovrebbe perdere circa 80 MW. Le due serie hanno basi diverse (186 infrastrutture in F155, oltre 300 mappate in F091) e metodo non dichiarato. Inoltre il «47%» senza denominatore di F155 coincide con 238/513 = 46% [S]: è probabilmente la quota della Città metropolitana, non della Lombardia, ma non è verificato. Nel capitolo: riportare le due serie separate, con data e perimetro, senza calcolare una crescita.

**Grandezze diverse, non confrontabili per somma o differenza.** I 800 MW connessi [F007] non sono 414 MW IT più qualcosa: misurano un'altra cosa (contratti di connessione, forse capacità di prelievo), su un altro perimetro (Lombardia). La coincidenza con «circa 0,8 GW con contratto firmato» di F002 è solo numerica: F002 è l'Italia a maggio 2025 (0,8 + 11,9 + 24,2 + 6,8 ≈ 44 GW nazionali) [S]. I MWt dei gruppi elettrogeni misurano la potenza termica di emergenza e servono solo per la competenza autorizzativa [F013] [F043]; non vanno convertiti in MW elettrici.

**Ordini di grandezza utilizzabili, con denominatore [S].** Area Milano: 12,93 GW richiesti (maggio 2025, [F002]) contro circa 414 MW IT installati (fine 2025, [F091]): rapporto circa 31 a 1, tra grandezze diverse, utile solo a mostrare la distanza tra richieste e impianti. Lombardia: 48,6 GW richiesti [F007] su circa 95-100 GW nazionali [F105] [F006], quindi circa metà ⟦DA CONFERMARE: A007⟧. Terna stessa giudica «non realistico» il totale delle richieste [O] [F002].

## 2. Domande Q1-Q8

### Q1. Quanto c'è già

[D] 33 data center attivi nella Città metropolitana su 49 in Lombardia [F018]; 14 «grandi» in esercizio in Lombardia [F007, via stampa]. I conteggi non sono confrontabili (soglia di «grande» non definita). F016 e F017 parlano di «circa 30» impianti, ma rispettivamente «in valutazione ambientale» e «realizzati o progettati» [O, comitati via stampa]: non sono lo stesso insieme dei 33 attivi. Potenza: vedi §1. Consumi in MWh per Milano: nessuna fonte (A009, non tra le voci di questo capitolo).

### Q2. Quanto è previsto e quanto è solo richiesta

Tre livelli da tenere separati:
1. **Richieste di connessione** (RIC): 26,25 GW a maggio 2025 [F002], 48,6 GW a novembre 2026 [F007]. Lo stato a livello nazionale (maggio 2025): 0,8 GW con contratto, 11,9 GW progetto approvato, 24,2 GW soluzione definita, 6,8 GW solo richiesti [F002]; in Lombardia (novembre 2026) 9 GW con corrispettivo accettato e 1,6 GW vicini alla connessione finale [F007, via stampa]. Date e perimetri diversi: non confrontare le fasi.
2. **Pipeline degli operatori** (IT): +318 MW con apertura nel 2028 e circa 600 MW «in valutazione» al 2030 nella Città metropolitana [F018]; 874 MW IT in costruzione o pipeline in Italia; scenario «best case» per Milano di 1.109 MW IT nel 2028 (75% del nazionale) [F091]; 477 MW IT nel 2026 nello scenario migliore di F155. Lo scenario di F091 implica circa +695 MW al 2028, più del doppio dei 318 MW di F018 [S]: definizioni di scenario diverse, non dichiarate. F091 avverte che il 30% degli investimenti in pipeline potrebbe slittare [D, stima della fonte].
3. **Progetti con nome** (dataset): 21 righe lombarde, solo una «in costruzione» (P010) e 2 potenze IT in tutto il dataset, entrambe dichiarate da operatori (P023 in Sardegna, P024 con 32 MW IT) ⟦DA CONFERMARE: A012⟧. Le altre potenze dei progetti (K2 «fino a circa 400 MW» [F025]; Apto 300 MW e Amazon Zibido 61,9 MW [F191]; Opera 60 MW [F041]; Travagliato 120 MW [F048]; Montirone 100 MW richiesti [F040]) hanno definizione non specificata e non si sommano tra loro né ai valori di §1. Per K2, F191 attribuisce i 400 MW a un decreto «del 5 agosto», mentre il comunicato MIMIT è del 4/8/2026 ⟦DA CONFERMARE: A050⟧.

### Q3. Dove

[D, conteggio del dataset] Righe lombarde per provincia: Milano 10, Lodi 5, Milano e Lodi (programmi) 2, Pavia 2, Brescia 2. Programmi e siti si sovrappongono: sono righe, non siti. Le richieste a Terna per provincia (maggio 2025) danno un quadro più ampio: Milano 12,93 GW, Lodi 2,94, Pavia 2,93, Bergamo 2,19, Monza 1,83 [F002]. Bergamo e Monza non hanno righe nel dataset, mentre la stampa cita Arcene [F188], Sorisole e Cividate [F193]: lacuna della rassegna, non assenza di progetti.

Suolo: posizioni e dati divergono. [O] IDA: 80% dei progetti (o delle superfici) su aree urbanizzate o dismesse [F007] [F194], senza campione dichiarato. [O] Ricercatori del Politecnico: gli impianti più grandi si installano su aree ancora verdi [F018]. I casi documentati vanno in entrambe le direzioni: aree agricole a Zibido [F047] [F171] e Tavazzano [F032], «greenfield» di circa 23 ha per Apto [F191], 23,3 ha agricoli ad Arcene [F188]; aree già industriali a Bertonico (ex raffineria) [F032], Travagliato [F048], Cederna (circa 30.000 m², stabilimento chiuso nel 2020) [F031]. I due giudizi non sono confrontabili: uno è una quota su un campione ignoto, l'altro un'osservazione qualitativa sui grandi impianti. La Città metropolitana prepara criteri localizzativi (aree produttive, dismesse, reti; tav. 16 «aree idonee») [F178] [F186], con atto non datato e approvazione non verificata.

### Q4. La Regione

Fatti [D]: legge approvata dal Consiglio il 26/05/2026 [F192] [F200], deliberazione XII/1532 [F173], datata 3/06/2026 [F013]; procedimento unico con soglia regionale 50-300 MWt e competenza statale sopra 300 MWt o per siti strategici [F013] [F043]; linee di indirizzo (bozza [F014], poi DGR XII/6646 del 3/8/2026 secondo fonti secondarie). Testo ufficiale sul BURL non letto ⟦DA CONFERMARE: A015⟧.

Modifiche di novembre: note solo da stampa [F021] [F104] (41 sì, 24 no, 2 astenuti; 60% di rinnovabili; contributo di costruzione al 300% su suolo agricolo e al 500% in aree protette; connessione a stazioni esistenti o autorizzate; 5 MW e 10 MW come soglie). Divergenze: data della seduta (30/11 per F021, non indicata in F104); IDA il 27/10 commenta modifiche «appena approvate» [F194], mentre F196 riferisce lo stop in Commissione il 5/11 e F030 attendeva il voto a metà novembre; F013 (aggiornata il 24/11) non cita modifiche ⟦DA CONFERMARE: A005⟧. Il confronto tra +100%/+200% della legge originaria [F015] [F173] e 300%/500% [F021] [F104] non è possibile: la base delle percentuali non è chiara. Il «100% → 60%» di rinnovabili è riferito dalla CGIL [F196]; F021 e F104 riportano solo il 60%; il 100% della proposta della Giunta non ha fonte primaria.

Le soglie usano grandezze diverse: 50 MWt dei generatori [F013] [F043] [F178], «potenza di connessione superiore a 10 MW» [F173], 5 MW [F015] [F104]. Il comunicato di Zibido cita una soglia regionale di «50 MW» senza unità termica [F047], e F013 contiene un passaggio con «50 MW» (integrazione C9.2): probabile confusione tra MW e MWt [S].

### Q5. Comune di Milano e Città metropolitana

Nessun atto o dichiarazione del Comune di Milano nelle fonti lette ⟦DA CONFERMARE: A061⟧. Sul caso Cederna parlano il presidente del Municipio 5 (preoccupazione, tema «prematuro») e un consigliere regionale (contrario) [O] [F030]. La Città metropolitana agisce con atti di pianificazione [F178] [F186] e, sul campus K2, non vede «motivi tecnici ostativi» all'avvio della variante [O] [F171] [F047]. F185, indicata nel piano, non contiene nulla sui data center: va tolta dalle fonti di Q5.

### Q6. I comuni interessati

Posizioni dirette (atti o comunicati): Zibido San Giacomo, nessun orientamento definitivo con richieste puntuali [F047] [F171]; Lacchiarella, «nessun motivo ostativo» [F171]; Rho, risposta procedurale senza valutazione [F174]. Tutte le altre via stampa: favorevoli Bertonico e Turano Lodigiano (recupero di un sito bonificato) [F032]; Casalpusterlengo, parere favorevole all'avvio del procedimento (novembre 2025) [F203]; prudenti Travagliato [F048] e Opera [F041]; contrari Tavazzano (atto di indirizzo del 9/10) [F032] e Borgarello [F033]. Incongruenza: per Casalpusterlengo F203 e F195 descrivono una verifica di assoggettabilità a VAS già in corso tra giugno e agosto 2026, mentre il dataset data lo stato al decreto del 2/11 [F032].

### Q7. Operatori e categorie economiche

Documenti diretti: Assolombarda [F015], IDA [F194] [F009], Confcommercio Lombardia [F200]. Via stampa: IDA [F007]. Nessuna posizione trovata di utility, Camera di commercio o singoli operatori, salvo K2 nel verbale dell'incontro regionale [F171]. Cifre di parte, da non usare come [D]: 36,9 miliardi di euro e circa 26.000 occupati al 2036 [F194]; +2 GW di domanda in 5 anni [F007] [F009]; 94% di micro e piccole imprese [F200].

### Q8. Comitati, ambientalisti, sindacati, agricoltori

Documenti diretti: Legambiente Lombardia [F113]; petizione Change.org di un privato per un anno di moratoria (2.075 firme dichiarate dalla piattaforma) [F201]; mozione di una lista civica di Zibido a sostegno della moratoria della Rete Stop Data Center [F202], pubblicata da un sito locale. Tutto il resto via stampa: comitati [F007] [F011] [F016] [F017] [F032] [F033] [F195] [F198], CGIL [F180] [F196] [F197], CIA [F192], Legambiente [F022] [F180] [F193], Parco Agricolo Sud [F187]. Coldiretti: nessuna posizione trovata. Il nome della rete varia («Rete No Data Center» [F007], «Stop Data Center» [F011] [F016] [F032], «Rete Nazionale dei Comitati Stop Data Center» [F202]): non è verificato che sia un solo soggetto ⟦DA CONFERMARE: A011⟧.

## 3. Posizioni nella versione migliore

**Regione Lombardia [O].** Una legge regionale dà «regole certe, procedure omogenee» a un settore già presente, orienta verso aree dismesse e recupero del calore, prevede compensazioni per i comuni e lascia allo Stato la pianificazione della rete [F199]; le modifiche alzano il costo dell'uso di suolo agricolo e fissano una quota di rinnovabili [F104]. Nei casi singoli la Giunta ha riconosciuto criticità (Certosa) [F033] e chiede di restituire suolo agricolo per almeno la stessa superficie [F171]. L'affermazione sul primato regionale «per numero e capacità» [F199] non ha dato: resta [O].

**Operatori e categorie [O].** Il settore recupera un ritardo («non un'invasione»), molte richieste sono speculative e non indicano la domanda reale [F007]; le imprese non chiedono deroghe ai controlli ma chiarezza su requisiti e tempi, in un quadro nazionale coordinato [F194]; localizzare vicino alle reti esistenti riduce le nuove opere [F015]; le compensazioni vanno usate per digitalizzare le piccole imprese [F200]. Terna aggiunge che gli impianti non assorbono subito la potenza richiesta [O] [F007].

**Comuni [O].** Valutano caso per caso: chi ospita aree bonificate vede un recupero senza consumo di suolo [F032]; chi ha aree agricole chiede garanzie, bilancio ecologico e aree da rinaturalizzare (8,5 ha a Zibido) [F047]; ANCI Lombardia ha riserve sui tempi concessi ai comuni [F022].

**Comitati [O].** L'argomento più forte non è il rifiuto dei data center ma il cumulo: la somma dei progetti in un territorio (calore, aria, rete) non viene valutata nei singoli procedimenti; serve una sospensione temporanea finché un piano nazionale non dice quanti impianti servono e dove [F016] [F202] [F201]. Chiedono studi di ricaduta degli inquinanti su 10 km e di dispersione termica [F017], VAS sui singoli casi [F032], e chiarezza su chi paga la rete [F011].

**Ambientalisti [O].** Legambiente sostiene piano attuativo e VAS per le aree libere, ma giudica insufficienti le misure: serve una norma nazionale sulla domanda, connessioni con fotovoltaico e accumuli, niente diesel di riserva, più partecipazione [F113] [F022]; non chiede una moratoria [F113].

**Sindacati [O].** «Non siamo contro gli investimenti» [F197]: servono programmazione pubblica sopra i singoli comuni, valutazione cumulata, garanzie su acqua, energia, calore e condizioni di lavoro nei subappalti, dashboard pubbliche per progetto [F196]; la CGIL Lombardia giudica le modifiche di novembre un arretramento [F104] [F196].

**Agricoltori [O].** CIA: la priorità alle aree dismesse non basta perché restano le opere accessorie (linee, cabine, centrali); i costi di rete non devono ricadere su cittadini e imprese agricole; niente compensazioni con alberi su nuovi terreni agricoli [F192].

## 4. Punti di disaccordo

**Fattuali (risolvibili con dati).**
- Quota di progetti su suolo agricolo: 80% su aree urbanizzate o dismesse [F194] contro «aree ancora verdi» per i grandi impianti [F018]. Serve un censimento con denominatore (A056).
- Quanta potenza verrà davvero richiesta: richieste in GW [F002] [F007] contro pipeline in centinaia di MW IT [F018] [F091]; Terna e IDA concordano che le richieste sovrastimano [F002] [F007].
- Contenuto delle modifiche di novembre: data, basi percentuali, quota di rinnovabili (A005).
- Impatti locali citati dai comitati (+2 °C a Siziano, +4 °C a Magenta, 1.300 generatori) [F011] [F017]: senza fonte verificata.
- Chi paga le reti [F192] [F011]: regola tariffaria verificabile (capitoli 3 e 8).

**Di valore (non risolvibili con dati).**
- Pianificare prima o autorizzare caso per caso: moratoria [F016] [F201] contro certezza delle regole [F194].
- Livello di governo: comune, Regione o Stato [F197] [F022] [F199].
- Peso del suolo agricolo rispetto agli investimenti: divieto [F180] [F192], maggiorazioni [F173] [F104], compensazioni [F200].
- Vicinanza alle case (Cederna): giudizio della redazione [F031] e del Municipio [F030], non un limite normativo trovato.

## 5. Squilibrio tra fonti

Operatori, associazioni d'impresa e istituzioni parlano con documenti propri (F013, F014, F015, F025, F043, F047, F171, F174, F178, F194, F199, F200). Comitati, sindacati e agricoltori quasi solo con la stampa: gli unici testi diretti contrari sono una petizione di un privato [F201] e una mozione di lista civica riportata da un sito locale [F202]; Legambiente ha un documento diretto [F113]. Le posizioni dei comitati sono quindi filtrate da giornalisti, che selezionano frasi e titoli (per esempio «guerra», «assalto», «rivolta» nei titoli di F195, F032, F048). Il capitolo deve dichiararlo e citare i titoli solo come titoli. L'assenza di una posizione trovata non indica che non esista ⟦DA CONFERMARE: A011⟧.

## 6. Proposta di struttura del capitolo 9

1. **Cosa c'è oggi** (Q1): tabella di §1 con definizioni e date; serie non riconciliate dichiarate.
2. **Richieste, pipeline, progetti** (Q2): tre livelli separati; rinvio al capitolo 10 per i singoli progetti.
3. **Geografia** (Q3): province, sud Milano e Lodigiano, suolo; criteri della Città metropolitana. Solo conteggi aggregati: l'elenco riga per riga resta nel capitolo 10.
4. **Regole regionali e metropolitane** (Q4, parte di Q5): legge, soglie con unità, modifiche «in attesa del testo» (rinvio al capitolo 8 per la norma).
5. **Gli attori** (Q5-Q8): versione migliore per ciascuno, nello stesso formato.
6. **Dove si dissente**: fattuale e di valore.
7. **Nota sulle fonti**: squilibrio e lacune.
8. **Riquadro Cederna**: cosa si sa, cosa no; dettagli di sito nel capitolo 10.

Confine: nel capitolo 9 gli aggregati, le regole e gli attori; nel capitolo 10 stato, potenza e fonti di ogni progetto. Le posizioni dei comuni su un solo progetto (Zibido, Opera, Tavazzano) vanno nel 10 con un rinvio dal 9.

## 7. Cosa resta non verificato

- Equivalenza tra «nominale» [F018] e IT [F091]; serie 2024-2025 non riconciliate; significato del «47%» [F155].
- Definizione e perimetro degli 800 MW connessi; testo originale dell'audizione [F007].
- Serie primaria Terna delle richieste, con quelle ritirate ⟦DA CONFERMARE: A007⟧.
- Stato di P002-P005; relazione tra P002 e il campus Apto [F191]; potenze dei progetti ⟦DA CONFERMARE: A012⟧; data e potenza di K2 ⟦DA CONFERMARE: A050⟧; atti dei programmi strategici ⟦DA CONFERMARE: A014⟧.
- Testo ufficiale della L.R. 11/2026 e delle soglie ⟦DA CONFERMARE: A015⟧; data e testo delle modifiche di novembre ⟦DA CONFERMARE: A005⟧.
- Data di adozione e approvazione della variante STTM 3 ⟦DA CONFERMARE: A057⟧.
- Posizione del Comune di Milano ⟦DA CONFERMARE: A061⟧; atti diretti di Tavazzano, Borgarello, Bertonico, Turano, Casalpusterlengo.
- Documenti diretti di comitati, CGIL, CIA; posizione di Coldiretti; identità della rete ⟦DA CONFERMARE: A011⟧.
- Quota di progetti su suolo agricolo ⟦DA CONFERMARE: A056⟧.
- Anno della data di F198 (testo troncato); esito della mozione di Zibido del 28/10 [F202].
