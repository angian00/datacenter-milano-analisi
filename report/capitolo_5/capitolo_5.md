# Capitolo 5. Territorio, suolo e urbanistica

## 5.1 Le domande del capitolo

Quanto suolo occupano i data center rispetto al consumo di suolo totale; quanta superficie serve per unità di potenza; se i progetti lombardi sorgono su aree agricole o dismesse; quali regole urbanistiche valgono in Lombardia e nella Città metropolitana di Milano; quali impatti di prossimità (rumore, calore) sono documentati; che spazio occupano le opere di rete; che cosa sostengono operatori, enti, agricoltori, associazioni e comitati. Le risposte in breve sono in § 5.9, le lacune in § 5.8.[^c5-letture]

## 5.2 Quanto suolo: dati nazionali e regionali

**Il quadro.** Secondo la sintesi del Rapporto SNPA 2025, nel 2024 in Italia si sono consumati 8.370 ettari lordi di suolo, il 15,6% in più del 2023;[^c5-ispra-16] tolti i ripristini (520 ettari come differenza tra lordo e netto [S, C5-ripristini-nazionali]),[^c5-ripristini] il consumo netto è di 7.850 ettari, il valore più alto in dodici anni [D, F175]. Il suolo consumato copre il 7,17% del territorio nazionale [D, F175].

La Lombardia ha consumato 834 ettari lordi e 768 netti, con 66 ettari di ripristino [D, F175, F177], circa il 10% del consumo lordo nazionale [S, C5-lombardia-su-nazionale]. Il suolo consumato vi copre il 12,22% del territorio regionale, il valore più alto tra le regioni [D, F175, F177].

**I data center.** La sintesi SNPA attribuisce ai data center oltre 37 ettari occupati nel 2024 negli interventi più significativi, soprattutto al Nord; il comunicato ISPRA parla di «oltre 37 ettari» [D, F175, F176].[^c5-37-anno] La presentazione ISPRA mostra due esempi: un cantiere di circa 14 ettari a Noviglio (MI) e circa 6 ettari a Vellezzo Bellini (PV) [D, F177].[^c5-vellezzo] Rapportati agli 8.370 ettari lordi nazionali, i 37 ettari valgono circa lo 0,44% [S, C5-dc-su-consumo-nazionale], un limite inferiore di una quota non nota.[^c5-37-minimo]

![Figura 5.1. Consumo di suolo lordo nel 2024 in Italia e in Lombardia e superficie minima dei data center negli interventi più significativi individuati da ISPRA, in ettari, con le quote sul consumo lordo nazionale. Ettari [D], quote [S] (C5-lombardia-su-nazionale, C5-dc-su-consumo-nazionale). La barra vuota con freccia è un limite inferiore. Fonti F175, F176, F177.](../grafici/cap5_suolo.png)

[^c5-fig51]

**Che cosa non si può dire.** Dal dato nazionale non si ricava una quota lombarda o milanese dividendo per un denominatore regionale. Né si può confrontarlo con il consumo di suolo della logistica.[^c5-logistica] Per avere un ordine di grandezza locale: nel 2024 la Città metropolitana di Milano ha 50.345 ettari di suolo consumato, il 32,0% del suo territorio, e nel 2023-2024 un incremento lordo di 161 ettari (netto 130,5); il comune di Milano ha 10.667 ettari consumati, il 58,7% del territorio, con un incremento lordo di 13,1 ettari e un saldo netto negativo di 7,8 ettari per i ripristini [D, F243]. La Città metropolitana fa circa il 19% dell'incremento lordo lombardo dello stesso periodo [S, C5-CMMI-quota-lordo-lombardo]. Quanta parte di questi ettari sia dovuta ai data center non è indicato.[^c5-bes] Nessuna fonte ISPRA indica il suolo di origine (agricolo, naturale, già urbanizzato) dei 37 ettari.

## 5.3 Superfici dei siti e suolo di origine

**Perché serve una definizione.** «Superficie» può indicare il lotto, la superficie coperta o impermeabilizzata, la superficie lorda di pavimento (SLP) o l'area di cantiere; «MW» la potenza IT, quella di prelievo o la potenza termica dei gruppi elettrogeni (capitolo 3). Un rapporto m² per MW ha senso solo con le stesse definizioni in tutti i casi confrontati.

**I casi disponibili.** Le fonti lette danno superfici per sette siti lombardi.

| Sito | Superficie dichiarata | Potenza dichiarata | Fonte e tipo |
|---|---|---|---|
| Settimo Milanese (MIL03, Microsoft) | lotto circa 48.281 m²; cantiere circa 5.537 m² | 25 MWe più 25 MWe di riserva; 64 MWt | F182, documento del proponente |
| Segrate (ex CISE) | lotto 71.843 m²; SLP fase 1 24.188 m² | 132 MWt dei generatori (fase 1) | F189, blog contrario che cita atti |
| Bornasco (PV, Microsoft) | lotto circa 165.000 m², 1,3% del comune | non indicata | F188, stampa |
| Arcene (BG) | terreno circa 233.000 m², 5,5% del comune; circa 50.000 m² di superficie lorda | non indicata | F188, stampa |
| Rozzano (Noovle) | «circa 90.000 m²»[^c5-rozzano] | non indicata per il sito | F190, proponente |
| Lacchiarella (Apto) | «quasi 23 ettari» | 300 MW[^c5-lacchiarella] | F191, stampa |
| Noviglio | cantiere circa 14 ha | non indicata | F177, ente pubblico |

Nessuna coppia di righe ha le stesse definizioni. I 132 MWt di Segrate coincidono con il titolo del procedimento MASE 10977 [D, F189].[^c5-segrate-blog] Le cifre di Segrate, Rozzano e Settimo Milanese sono dichiarazioni di parte [O];[^c5-convenzione-o] Bornasco, Arcene e Lacchiarella sono dati di stampa, e le quote comunali di Bornasco e Arcene sono riferite da IrpiMedia [D via stampa, F188] ⟦DA CONFERMARE: A056⟧.

![Figura 5.2. Quale superficie e quale potenza dichiarano le fonti per sette siti lombardi, e di che tipo è la fonte. Matrice qualitativa: nessuna grandezza è rappresentata. Proponenti e autore di parte [O] (F182, F189, F190); stampa [D via stampa] (F188, F191); ente pubblico [D] (F177).](../grafici/cap5_definizioni.png)

⟦DA CONFERMARE: A056⟧[^c5-fig52]

Per questo il capitolo non dà un valore medio di superficie per MW. L'unico rapporto calcolabile su un documento del proponente è quello di Settimo Milanese: 48.281 m² di lotto per 25 MWe, circa 1.931 m² per MWe [S, C5-F182-lotto-per-MWe].[^c5-settimo] Mostra l'ordine di grandezza di un caso: non è un parametro e non si estende ad altri siti ⟦DA CONFERMARE: A056⟧.

Anche dentro un sito le cifre divergono: a Segrate l'autore di parte segnala che la SLP massima del piano di governo del territorio (79.028 m²) e quella della valutazione ambientale strategica (36.915 m²) differiscono di circa 42.000 m² [O, F189].[^c5-segrate-slp]

**Aree agricole o dismesse.** Nessun atto urbanistico letto (piano comunale, variante, studio ambientale) classifica il suolo di origine dei siti lombardi. Gli elementi disponibili sono questi:

- K2 (Zibido San Giacomo e Lacchiarella): un comunicato del Comune di Zibido e il report dell'incontro in Regione del 26 maggio 2026, pubblicato dal Comune, descrivono l'area come a destinazione urbanistica agricola [D, F047, F171];[^c5-k2-documenti] secondo il report la Città metropolitana la colloca in ambiti agricoli strategici [O, F171]. Il Comune chiede di individuare 8,5 ettari di aree edificate o dismesse da bonificare e rinaturalizzare [O, F047];[^c5-k2-superficie] la Regione richiama, secondo le linee guida MASE, la restituzione «per almeno la stessa superficie» del suolo sottratto all'agricoltura [O, F171]. È il caso meglio documentato.
- Arcene: terreno agricolo; Bornasco: un secondo progetto in «zona verde coltivata», mentre l'area Microsoft è classificata «polifunzionale» dal piano del 2012 [D via stampa, F188].
- Lacchiarella (Apto) e K2: «area greenfield» secondo la stampa locale [D via stampa, F191].
- Su scala nazionale IDA, associazione degli operatori, afferma che l'80% delle superfici dei progetti analizzati riguarda aree già urbanizzate o dismesse [O, F194].[^c5-ida-80]

Il dato IDA e i casi di stampa non si contraddicono necessariamente: un insieme nazionale non dichiarato contro pochi siti lombardi scelti perché controversi. Nessuno dei due è un censimento: la quota di suolo agricolo occupata dai data center in Lombardia è **non verificata** ⟦DA CONFERMARE: A056⟧.

## 5.4 Le regole urbanistiche

### Cronologia

| Data | Passaggio | Fonte |
|---|---|---|
| maggio 2025[^c5-sttm-copertina] | Città metropolitana: album cartografico della variante STTM 3 | F186 |
| 11/05/2026 | Legambiente, CGIL e Ambiente e Lavoro chiedono emendamenti prima del voto previsto per il 12 maggio | F245, F180 |
| 26/05/2026 | approvazione in Consiglio regionale (deliberazione consiliare n. XII/1532)[^c5-voto-maggio] | F173, F192 |
| 03/06/2026 | L.R. Lombardia 11/2026; BURL n. 23 del 5/06/2026[^c5-burl-23] | F173, F054 |
| 03/08/2026 | delibere attuative DGR XII/6645 e XII/6646 (BURL n. 35 del 28/08/2026), secondo ANCE Lombardia, associazione dei costruttori[^c5-dgr-burl] | F102 |
| 27/10/2026 | IDA commenta modifiche «appena approvate» | F194, di parte |
| 30/11/2026 | il Consiglio regionale approva modifiche alla legge (41 sì, 24 no, 2 astenuti) | F021, stampa; F104[^c5-f104-data] |

Il voto, annunciato l'11 maggio per il 12 [F180], è avvenuto il 26 [F173, F192].[^c5-slittamento] Le delibere attuative del 3 agosto sono riportate da ANCE [F102].[^c5-delibere]

### La legge regionale di giugno

Secondo il testo della legge [D, F224]:[^c5-lr-copia]

- i centri dati sono compresi tra gli insediamenti produttivi ai fini del contributo di costruzione, oneri di urbanizzazione inclusi (art. 5, c. 2);
- per gli insediamenti fuori dalle aree prioritarie che consumano suolo agricolo il contributo dovuto aumenta del 100%, del 200% nelle aree protette della l.r. 86/1983 (art. 5, c. 4); le misure compensative si concordano con il Comune;
- la componente rifiuti del contributo si riduce tra il 10% e il 30% e i parcheggi pertinenziali del 50%, fino al 75% (art. 3);
- oltre 10 MW di potenza di connessione l'intervento ha rilevanza sovracomunale (art. 5, c. 7);
- i criteri per perequazione e compensazione sono demandati alla Giunta (art. 5, cc. 9-10).

La legge non contiene importi in euro: l'effetto dipende dal contributo di base di ciascun Comune, non riportato dalle fonti. Assolombarda, associazione di imprese, riporta gli stessi +100% e +200% e una soglia di 5 MW per la destinazione produttiva [O, F015]. Un commento legale dà soglie di 5, 10, 50 e 300 MW riferite alla potenza termica dei gruppi elettrogeni [O, F054]; il testo ufficiale riferisce invece le soglie di 5, 10 e 50 MW alla potenza richiesta di connessione e non contiene una soglia di 300 MW [D, F224].[^c5-soglie] Gli oneri «raddoppiati o triplicati» di cui scrive un'autrice critica [O, F181] corrispondono nella sostanza a questi aumenti [F224].[^c5-numerazione]

### La Città metropolitana

La variante semplificata della STTM 3 (strategia tematico-territoriale metropolitana), adottata con decreto del Sindaco metropolitano, ammette i data center in aree a destinazione produttiva, alle condizioni fissate dai Comuni; oltre 50 MWt dei gruppi elettrogeni di emergenza applica le linee guida MASE per VIA e VAS; i Comuni chiedono mitigazione paesaggistica con attestazione di Terna, compatibilità acustica e parcheggi terziari ridotti al 20% [D, F178].[^c5-sttm-stato] ⟦DA CONFERMARE: A057⟧ Nell'album cartografico la legenda della tavola «elementi per le aree idonee» elenca aree dismesse o da rigenerare, produttive o direzionali, infrastrutture di rete e comuni già interessati da insediamenti; aree agricole e Parco Agricolo Sud non compaiono tra i criteri esplicitati [D, F186].[^c5-perimetri]

Le fonti lette non contengono norme del piano del Parco Agricolo Sud sui data center [F187].

### Le modifiche di novembre

Il 30 novembre 2026 il Consiglio regionale ha approvato modifiche alla legge (cronologia); il loro contenuto, noto solo dalla stampa, è riportato in nota in attesa del testo.[^c5-novembre] ⟦DA CONFERMARE: A005⟧

IDA ha commentato il 27 ottobre 2026 modifiche «appena approvate» [O, F194].[^c5-ida-ottobre] ⟦DA CONFERMARE: A005⟧

**Tabella 5.1. Regole sulla localizzazione: stato dell'atto, contenuto su suolo e localizzazione, soglie e grandezza a cui si riferiscono.**[^c5-tab51]

| Atto | Stato | Suolo e localizzazione | Soglia e grandezza | Etichetta e fonte |
|---|---|---|---|---|
| L.R. 11/2026 (giugno) | testo ufficiale | contributo +100% per suolo agricolo fuori dalle aree prioritarie, +200% nelle aree protette; nessun divieto | oltre 10 MW di potenza di connessione: rilevanza sovracomunale | [D, F224] |
| Letture di terzi della stessa legge | commenti | +100% e +200% (Assolombarda) | 5 MW per la destinazione produttiva (Assolombarda); 5, 10, 50 e 300 MW di potenza termica dei gruppi elettrogeni (commento legale) | [O, F015, F054] |
| Variante STTM 3 | adottata, approvazione non verificata | data center in aree produttive; aree agricole non indicate tra i criteri delle aree idonee | oltre 50 MWt dei gruppi elettrogeni: linee guida MASE per VIA e VAS | [D, F178, F186] ⟦DA CONFERMARE: A057⟧ |
| Modifiche del 30/11/2026 | approvate; testo non letto | in attesa del testo | in attesa del testo | [D via stampa, F021, F104] ⟦DA CONFERMARE: A005⟧ |

## 5.5 Impatti di prossimità: rumore e calore

**Rumore.** Il solo caso letto è la valutazione previsionale di impatto acustico di un data center a Brescia, allegata a una variante urbanistica e predisposta per il proponente [F183]. Sorgenti: quattro gruppi elettrogeni da 75 dB(A) a 1 m, tre chiller da 73 dB(A) e unità minori; torri di raffreddamento non indicate [D, F183]. Al ricettore più vicino (85 o 87 m),[^c5-ricettore] con i gruppi elettrogeni accesi, l'immissione prevista è di 50,1 dB(A) di giorno e 44,7 di notte, contro limiti di classe IV di 65 e 55; il differenziale notturno a finestre aperte arriva a 2,4 dB(A) contro un limite di 3 [D, F183]. Sono i limiti nazionali per le aree «di intensa attività umana»: 65 e 55 dB(A) di immissione, 60 e 50 di emissione, e un differenziale di 5 dB di giorno e 3 di notte negli ambienti abitativi [D, F241]. I margini sono di circa 15 e 10 dB(A) sull'immissione, ma di circa 0,6 dB(A) sul differenziale notturno [S, C5-margini-acustici-Brescia]. Per il tecnico i limiti sono rispettati per tutti i ricettori [O, F183].

Il caso dice poco oltre sé stesso [F183].[^c5-brescia-limiti] Il margine ridotto sul differenziale notturno indica dove guardare in altri progetti, non un esito generale.

**Calore locale.** Le fonti lette non contengono misure del calore locale attorno ai data center in clima temperato; l'unico studio letto, su un'area desertica, è riportato in nota come ipotesi.[^c5-phoenix] Un preprint su scala mondiale, non ancora sottoposto a revisione, stima con misure satellitari che la temperatura di superficie attorno ai data center per l'IA cresca in media di 2 °C dopo l'entrata in esercizio [O, F242].[^c5-heat-island]

## 5.6 Reti elettriche e suolo

Per i progetti lombardi le fonti lette non danno superfici di sottostazioni o linee: **non verificate**. Il tema compare in forma qualitativa:

- per K2 il report dell'incontro in Regione cita una sottostazione Terna al servizio di sei richieste di allacciamento di nuovi data center, tra cui K2 [D, F171]; la posizione non è indicata e il Comune di Zibido ne chiede lo spostamento [O, F047];
- la variante metropolitana chiede un'attestazione di Terna per la mitigazione paesaggistica [D, F178];
- le modifiche di novembre, secondo la stampa, riguardano anche la connessione alla rete;[^c5-novembre-reti]
- Assolombarda sostiene che localizzare i siti vicino alle reti esistenti riduce le nuove opere [O, F015]; CIA Lombardia, che anche in area dismessa servono linee, cabine e connessioni [O, F192].

Le richieste di connessione e la loro distribuzione sono nel capitolo 3.

## 5.7 Le tesi a confronto

### Localizzazione: regolare o vietare il suolo agricolo

**La tesi degli operatori, nella formulazione più solida.** Secondo IDA, il settore non chiede deroghe ai controlli ambientali, ma regole chiare, procedure prevedibili e un quadro nazionale coordinato [O, F194]. Già nel 2024 IDA proponeva di dare priorità alle aree dismesse e di obbligare a motivare la scelta solo per i siti greenfield [O, F179]; nel 2026 dichiara l'80% delle superfici su aree già urbanizzate o dismesse (§ 5.3) [O, F194]. Assolombarda ritiene che la legge di giugno concili sviluppo e sostenibilità e che la vicinanza alle reti riduca le opere nuove [O, F015]. Ne segue che le maggiorazioni scoraggiano il suolo agricolo senza escludere siti che la disponibilità di rete può rendere necessari.[^c5-operatori-ricostruzione]

**La tesi critica, nella formulazione più solida.** La priorità alle aree dismesse non basta senza un vincolo sulle trasformazioni agricole: anche un sito su area dismessa richiede linee, cabine e connessioni, e compensare con alberi piantati su altri terreni agricoli sposta il problema, secondo CIA Lombardia [O, F192]. Legambiente, CGIL e Ambiente e Lavoro chiedevano emendamenti per «impedire che i nuovi data center vengano costruiti consumando ulteriore suolo», ammettendoli «esclusivamente attraverso il riutilizzo di aree e immobili dismessi», e per rimuovere gli ostacoli alle rinnovabili [O, F245]; secondo la stampa giudicavano i disincentivi «risibili» [O, F180]; dopo il voto la CGIL conferma un «giudizio negativo» e osserva che, superando quasi sempre i 5 MW, i data center saranno trattati come attività produttive, con un ruolo ridotto dei Comuni [O, F246]; Legambiente chiede rigenerazione prima delle espansioni e contrasto ai data center «in aperta campagna» [O, F193]. Il Parco Agricolo Sud esprime preoccupazione per la sottrazione di terreni agricoli [O, F187]. Dopo le modifiche di novembre, secondo la stampa, CGIL parla di «arretramento» rispetto alla proposta della Giunta e Legambiente di miglioramenti insufficienti [O, F104].

**Valutazione** [S]. Sul principio le due tesi coincidono tra loro e con la «priorità assoluta al riuso» di ISPRA, ente pubblico [O, F176]; per gli operatori la priorità sta nel documento IDA del 2024 [F179]. Divergono sullo strumento: un costo aggiuntivo o un divieto. Il testo di giugno sceglie il costo, non il divieto [F173]; se le modifiche di novembre cambino la scelta non si può dire senza il testo ⟦DA CONFERMARE: A005⟧. Sugli effetti le fonti non permettono di decidere: l'80% di IDA non ha campione, i casi critici sono pochi e di stampa, manca un censimento del suolo di origine. Sulle reti, gli argomenti di CIA (opere accessorie anche in aree dismesse) e di Assolombarda (vicinanza alle reti esistenti)[^c5-novembre-assolombarda] sono coerenti con le fonti (§ 5.6) e non quantificati.[^c5-originali]

### Valutazione dei singoli progetti o degli effetti cumulativi

**La tesi delle procedure per progetto, nella formulazione più solida.**[^c5-procedure-ricostruzione] Ogni sito ha la sua procedura (VIA, VAS, variante urbanistica), e il quadro contiene già strumenti che guardano oltre il singolo Comune: la legge di giugno dà rilevanza sovracomunale agli interventi oltre 10 MW di potenza di connessione [D, F173]; la variante metropolitana fissa criteri localizzativi comuni [D, F178] e tra gli elementi delle aree idonee elenca i comuni già interessati da insediamenti [D, F186].[^c5-ruolo-comuni] Per K2 la Città metropolitana non ha visto, «allo stato», motivi tecnici ostativi all'avvio della variante, senza anticiparne l'esito [O, F171, F047]. Secondo IDA molte esigenze erano gestibili con gli strumenti esistenti [O, F194].

**La tesi della valutazione cumulativa, nella formulazione più solida.** Comitati locali elencati dall'autrice di F181 (tra gli altri Lacchiarella, Zibido San Giacomo, Opera, Magenta e Certosa di Pavia) chiedono di sospendere le autorizzazioni finché non siano valutati gli effetti cumulativi [O, F181]; comitati citati dalla stampa chiedono una moratoria in attesa di una pianificazione nazionale [O, F104]. A Segrate un autore contrario al progetto sostiene che la valutazione abbia riguardato la sola fase 1 di un sito con SLP residua di 54.840 m² [O, F189]. La sottostazione di K2, al servizio di sei richieste di connessione [D, F171], indica che una stessa opera di rete può servire più progetti.

**Valutazione** [S]. La richiesta di valutazione cumulativa poggia su elementi verificabili negli atti (fasi non valutate insieme secondo una fonte di parte, un'opera di rete al servizio di più richieste secondo un documento comunale).[^c5-non-riscontrati] Gli strumenti sovracomunali citati dalla tesi opposta esistono nei testi; se e come considerino più progetti insieme le fonti lette non lo dicono. Resta esclusa la lettura delle scelte di sito come rendita fondiaria [O, F181]: attribuisce un intento che le fonti non documentano. Quanti progetti insistano sullo stesso territorio, e con quali superfici, va ricostruito nella rassegna (capitolo 10).

## 5.8 Che cosa non si sa

- **Suolo:** metodo con cui ISPRA individua i 37 ettari dei data center e quota dei data center nel consumo milanese (non indicati).
- **Superfici:** superficie coperta e impermeabilizzata, potenza IT e uso precedente dei siti della rassegna, da atti (A056); a nostro giudizio la lacuna che pesa di più, perché senza di essa non si stimano né la superficie per MW né la quota agricola.
- **Regole:** testo delle modifiche di novembre e base del «300%» (A005); approvazione della variante STTM 3, perimetri delle aree idonee e norme del Parco Agricolo Sud (A057).
- **Prossimità:** un secondo caso acustico e studi sul calore con misure dell'aria in clima temperato, non trovati.
- **Reti:** superfici di sottostazioni e linee per i progetti lombardi.
- **Posizioni:** testi originali di CIA e di Legambiente da sola; una posizione di Coldiretti (non trovati).

## 5.9 In breve

- Almeno 37 ettari occupati dai data center negli interventi più significativi individuati da ISPRA: circa lo 0,44% del consumo lordo nazionale 2024 [D, F175; S, C5-dc-su-consumo-nazionale].[^c5-sintesi-minimo] La Lombardia fa circa il 10% del consumo lordo nazionale e ha la quota di suolo consumato più alta (12,22%) [D, F175; S, C5-lombardia-su-nazionale]. La Città metropolitana di Milano ha consumato il 32,0% del suo territorio e fa circa il 19% dell'incremento lordo lombardo 2023-2024 [D, F243; S, C5-CMMI-quota-lordo-lombardo].
- Le superfici dei siti hanno definizioni diverse e vengono in gran parte da stampa o da parti: nessun valore medio per MW; il caso di Settimo Milanese non è un parametro (§ 5.3) ⟦DA CONFERMARE: A056⟧.
- Il suolo di origine è documentato solo per K2 (destinazione agricola) [D, F047, F171];[^c5-sintesi-k2] l'80% su aree urbanizzate o dismesse è dichiarato da IDA [O, F194].[^c5-sintesi-ida]
- La legge regionale di giugno non vieta il suolo agricolo: fuori dalle aree prioritarie aumenta il contributo di costruzione del 100%, del 200% nelle aree protette [D, F224].[^c5-sintesi-copia] Le modifiche di novembre sono in attesa del testo.[^c5-sintesi-novembre] ⟦DA CONFERMARE: A005⟧ La variante metropolitana ammette i data center in aree produttive [F178].[^c5-sintesi-sttm] ⟦DA CONFERMARE: A057⟧
- Il rumore ha un caso, non generalizzabile: a Brescia limiti previsti rispettati, con circa 0,6 dB(A) di margine sul differenziale notturno [D, F183; S, C5-margini-acustici-Brescia]. Per il calore ci sono uno studio esplorativo in clima desertico e un preprint mondiale, entrambi sulla temperatura di superficie e non dell'aria.[^c5-sintesi-phoenix]
- Operatori e critici concordano sulla priorità al riuso e divergono sullo strumento (maggiorazione o divieto); le fonti non dicono quale funzioni meglio, né se gli strumenti sovracomunali esistenti bastino per gli effetti cumulativi.

[^c5-letture]: Le schede vengono quasi tutte da letture parziali delle fonti.
[^c5-ispra-16]: Il comunicato ISPRA arrotonda l'incremento al «16%» [F176]; qui si usa la sintesi.
[^c5-ripristini]: La sintesi indica i ripristini come «circa 5 km²»; i 520 ettari sono la differenza tra lordo e netto, calcolata da noi.
[^c5-37-anno]: La sintesi dice «nel 2024», la presentazione «2023-2024» [F175, F177]. Nel foglio dati SNPA dello stesso rapporto gli incrementi annuali sono etichettati «2023-2024» e corrispondono ai valori «2024» della sintesi (8.369,95 ettari lordi per l'Italia, 834,1 per la Lombardia) [F243]: le due diciture indicano lo stesso periodo. Il metodo con cui sono stati individuati i 37 ettari non è descritto nelle fonti lette.
[^c5-vellezzo]: Le fonti non dicono se Vellezzo Bellini, con immagini dal 2021, rientri nei 37 ettari.
[^c5-37-minimo]: Il numeratore è un minimo: «oltre» e «interventi più significativi» indicano una selezione, non un censimento, e il metodo di stima non è stato letto [F175, F176]. Per questo lo 0,44% è un limite inferiore e non una quota.
[^c5-logistica]: La logistica ha consumato +69 ettari in Lombardia nel 2024 [D, F175, F176] e poco più di 6.000 ettari nazionali dal 2006 [D, F176]: aree e periodi diversi da quelli dei 37 ettari dei data center, quindi non confrontabili.
[^c5-bes]: Valori dal foglio dati del rapporto SNPA 2025 [F243], coerenti con i 12,22% lombardi della sintesi [F175]. Un'edizione 2026 con i dati 2025 è pubblicata e non è stata letta. Tra le fonti lette ci sono anche due pagine del rapporto BES 2025 della Città metropolitana [F185].
[^c5-rozzano]: Il tipo di superficie non è specificato.
[^c5-lacchiarella]: La potenza di 300 MW non è attribuita a un atto.
[^c5-segrate-blog]: La superficie di Segrate viene invece da un blog di parte [F189]. Il procedimento compare anche nella rassegna dei progetti del capitolo 10 (P003).
[^c5-convenzione-o]: Per la convenzione del capitolo, le cifre di un proponente o di un autore di parte valgono come dichiarazioni [O] finché non sono confermate su atti. Rozzano e Settimo Milanese vengono da documenti dei proponenti [F190, F182]; Segrate da un blog contrario che cita atti [F189].
[^c5-settimo]: È un caso singolo, con questi limiti [F182]. Il calcolo esclude la linea di riserva da 25 MWe, che la scheda descrive come riserva e non come potenza aggiuntiva. È una superficie di lotto: superficie coperta e impermeabilizzata non sono riportate. I 25 MWe sono descritti come energia acquistata e la potenza IT non è indicata. Il documento, letto per circa metà, è internamente incoerente (nove o dieci gruppi elettrogeni; «potenza termica» definita in kW e usata in MWt).
[^c5-segrate-slp]: Le cifre sono attribuite dall'autore ad atti non letti in questo lavoro; le fonti lette non spiegano la differenza.
[^c5-k2-documenti]: Il comunicato del Comune di Zibido non è datato nel testo; il report dell'incontro è pubblicato dal Comune senza autore. La destinazione urbanistica agricola non dice di per sé se il suolo sia coltivato.
[^c5-k2-superficie]: Le fonti non danno la superficie del progetto K2.
[^c5-ida-80]: IDA non indica campione né denominatore.
[^c5-sttm-copertina]: La data è quella della copertina dell'album; il decreto di adozione vi compare con numero e data in bianco [F186].
[^c5-voto-maggio]: Il numero della deliberazione viene dalla nota in calce alla copia non ufficiale della legge [F173]; la data «martedì 26 maggio» dalla stampa che riporta CIA [F192].
[^c5-burl-23]: Il testo letto è una copia non ufficiale [F173]; numero e data del BURL vengono da una fonte secondaria [F054].
[^c5-dgr-burl]: Le delibere non sono state verificate sul BURL.
[^c5-f104-data]: L'articolo F104 è senza data.
[^c5-slittamento]: Il motivo dello slittamento è non verificato.
[^c5-delibere]: Le delibere attuative sono note solo da ANCE. Gli articoli che ANCE indica come loro base corrispondono in gran parte a commi della copia della legge che rinviano alla Giunta (non verificato per l'art. 4, c. 5), e i sessanta giorni fissati dalla legge sono compatibili con la data del 3 agosto [F102, F173].
[^c5-lr-copia]: Testo letto sul Bollettino ufficiale della Regione, Supplemento n. 23 del 5 giugno 2026 [F224]; in calce alla copia non ufficiale letta in precedenza [F173] è indicata la deliberazione consiliare n. XII/1532 del 26 maggio 2026.
[^c5-soglie]: La potenza termica dei gruppi elettrogeni compare nella legge solo come parametro da indicare «con valenza indicativa» (art. 5, c. 5) [F224]; i 50-300 MWt della competenza regionale per l'AIA vengono dal Codice dell'ambiente [F043].
[^c5-numerazione]: La numerazione è quella del testo ufficiale [F224]; un commento di terzi colloca le stesse norme negli artt. 2 e 4.
[^c5-sttm-stato]: Lo stato dell'atto è incerto: il decreto di adozione è in bianco nel numero e nella data, l'approvazione definitiva non è verificata e non è chiaro come i parcheggi ridotti al 20% della variante si coordinino con la riduzione del 50-75% della legge regionale [F178, F173].
[^c5-perimetri]: I perimetri delle aree idonee non sono stati letti.
[^c5-novembre]: In attesa del testo: il testo approvato non è stato letto. Secondo due articoli di stampa, le modifiche porterebbero il contributo di costruzione «al 300%» su terreni agricoli e «al 500%» nelle aree protette; richiederebbero una variante al piano comunale per i data center oltre 5 MW di potenza di connessione incompatibili con la destinazione urbanistica, un piano attuativo sui terreni agricoli produttivi e, nella richiesta di connessione, una soluzione su stazioni elettriche esistenti o autorizzate [D via stampa, F021, F104]. «Al 300%» può indicare un contributo triplicato o aumentato del 300%: la base non è indicata, quindi non si può scrivere «triplicato» né confrontare la cifra con il +100% di giugno (punto aperto A005).
[^c5-ida-ottobre]: Il commento è di oltre un mese prima del voto consiliare: a quale passaggio si riferisca (proposta della Giunta, commissione, altro atto) è non verificato.
[^c5-ricettore]: Il documento dà entrambe le distanze.
[^c5-brescia-limiti]: Il sito ha potenza non nota e il caso riguarda una sola configurazione di sorgenti; i valori della valutazione coincidono con le tabelle B e C e con l'art. 4 del DPCM 14/11/1997 [F241], ma la valutazione letta non cita la norma; non è stato trovato un secondo caso acustico; il ricettore è in una classe acustica diversa da quella del sito, senza spiegazione.
[^c5-phoenix]: Lo studio, esplorativo, riguarda 46 data center dell'area di Phoenix e trova, in un'unica immagine satellitare serale del 10 luglio 2025, una temperatura di superficie entro 1 km dai data center di 39,74 °C contro una media dell'area di 39,26 °C, circa 0,5 °C in più [D, F184; S, C5-Phoenix-differenza-LST]. Gli autori presentano l'«isola di calore digitale» come ipotesi, escludono di aver dimostrato una causalità, indicano come possibili spiegazioni la zonizzazione industriale e i prezzi dei terreni e come confondenti suolo industriale, superfici impermeabili e trasporti [O, F184]. È una misura della superficie, non dell'aria, in clima desertico e senza confronto prima e dopo la costruzione: resta un'ipotesi e non si trasferisce a Milano senza studi su climi temperati, non ancora cercati in questo lavoro.
[^c5-novembre-reti]: Secondo la stampa le modifiche chiederebbero il collegamento a stazioni esistenti o autorizzate [D via stampa, F021, F104]; il testo non è stato letto.
[^c5-operatori-ricostruzione]: È una nostra ricostruzione, assente dalle fonti degli operatori: F194 non tratta il suolo agricolo.
[^c5-novembre-assolombarda]: Secondo la stampa la vicinanza alle reti esistenti è ripresa dalle modifiche di novembre [F021, F104].
[^c5-originali]: Letti sul sito della CGIL Lombardia il comunicato congiunto dell'11 maggio [F245] e quello del 28 maggio [F246], che data per refuso il voto al «26 gennaio». Gli originali di CIA e di Legambiente da sola non sono stati trovati (il sito di Legambiente Lombardia non risponde da qui); una posizione di Coldiretti non è stata trovata.
[^c5-procedure-ricostruzione]: Questa versione della tesi è una nostra ricostruzione sugli strumenti normativi (rilevanza sovracomunale oltre 10 MW, criteri della STTM) e va distinta dalle posizioni dichiarate: tra le fonti lette, solo la Città metropolitana su K2 [F171, F047] e IDA [F194] si esprimono in questo senso.
[^c5-ruolo-comuni]: Le fonti lette non precisano il ruolo di questo elemento.
[^c5-non-riscontrati]: Questi elementi non sono ancora stati riscontrati sugli atti in questo lavoro; se i progetti serviti dalla stessa sottostazione siano valutati separatamente le fonti non lo dicono.
[^c5-sintesi-minimo]: È un limite inferiore e non una quota: i 37 ettari sono una selezione degli interventi più significativi.
[^c5-sintesi-k2]: I documenti sono comunali e non deliberativi.
[^c5-sintesi-ida]: IDA non indica il campione.
[^c5-sintesi-copia]: Art. 5, c. 4 della legge [F224].
[^c5-sintesi-novembre]: Le modifiche («300%», «500%») sono note solo dalla stampa, con base non chiara [F021, F104].
[^c5-sintesi-sttm]: L'approvazione della variante non è verificata.
[^c5-sintesi-phoenix]: A Phoenix circa 0,5 °C di temperatura di superficie in più entro 1 km dai data center, senza causalità dimostrata [D, F184; S, C5-Phoenix-differenza-LST]; è un'ipotesi fino a studi in clima temperato.
[^c5-fig51]: I 37 ettari sono una selezione («oltre», «interventi più significativi») stimata con un metodo non letto e riferita al 2024 o al 2023-2024; non se ne conosce la parte lombarda, quindi la loro barra non va letta come contenuta in quella della Lombardia. La freccia indica che il valore è un minimo, non un intervallo.
[^c5-fig52]: La matrice riporta ciò che le fonti dichiarano, non definizioni verificate sugli atti; la «superficie lorda» di Arcene, riferita dalla stampa, può non coincidere con la SLP, e il documento di Settimo Milanese usa la potenza termica in modo incoerente [F182, F188].
[^c5-tab51]: Le soglie misurano grandezze diverse o non dichiarate allo stesso modo (potenza di connessione, potenza termica dei gruppi elettrogeni) e non si confrontano tra loro. La variante STTM 3 non è una legge regionale: è un atto della Città metropolitana. L'assenza delle aree agricole riguarda la legenda della tavola letta, non un divieto [F186]. Per le modifiche di novembre il contenuto noto dalla stampa è nella nota sulle modifiche, in questa stessa sezione.
[^c5-heat-island]: Preprint del marzo 2026 [F242], letto nella sola sintesi: la cifra è una stima degli autori, non un dato verificato; misura la temperatura della superficie, non dell'aria, e non distingue i climi. Gli autori stimano anche oltre 340 milioni di persone potenzialmente interessate. Non è stato trovato uno studio con misure dell'aria in clima temperato.
