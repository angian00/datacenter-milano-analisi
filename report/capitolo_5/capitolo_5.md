# Capitolo 5. Territorio, suolo e urbanistica

*Bozza del 4 dicembre 2026 (C5.3), rivista dal controllo cifre (C5.4) e dalla revisione (C5.5). Base: schede in `fonti/schede/` e `confronto.md`, quasi tutte da letture parziali.*

Etichette: [D] dato su fonte (anche [D via stampa]); [S] calcolo nostro, con l'ID in `scenari/capitolo_5_calcoli.json`; [O] posizione attribuita. Sono [O] anche le cifre che un proponente o un'associazione di parte dichiara, se non confermate su atti. [Fxxx] rimanda a `fonti/registro.csv`, ⟦DA CONFERMARE: Axxx⟧ ad `APERTI.md`.

## 5.1 Le domande del capitolo

Quanto suolo occupano i data center rispetto al consumo di suolo totale; quanta superficie serve per unità di potenza; se i progetti lombardi sorgono su aree agricole o dismesse; quali regole urbanistiche valgono in Lombardia e nella Città metropolitana di Milano; quali impatti di prossimità (rumore, calore) sono documentati; che spazio occupano le opere di rete; che cosa sostengono operatori, enti, agricoltori, associazioni e comitati. Le risposte in breve sono in § 5.9, le lacune in § 5.8.

## 5.2 Quanto suolo: dati nazionali e regionali

**Il quadro.** Secondo la sintesi del Rapporto SNPA 2025, nel 2024 in Italia si sono consumati 8.370 ettari lordi di suolo, il 15,6% in più del 2023; tolti i ripristini («circa 5 km²» nella sintesi; 520 ettari come differenza tra lordo e netto [S, C5-ripristini-nazionali]), il consumo netto è di 7.850 ettari, il valore più alto in dodici anni [D, F175]. Il suolo consumato copre il 7,17% del territorio nazionale [D, F175] (il comunicato ISPRA arrotonda l'incremento al «16%» [F176]; qui si usa la sintesi).

La Lombardia ha consumato 834 ettari lordi e 768 netti, con 66 ettari di ripristino [D, F175, F177], circa il 10% del consumo lordo nazionale [S, C5-lombardia-su-nazionale]. Il suolo consumato vi copre il 12,22% del territorio regionale, il valore più alto tra le regioni [D, F175, F177].

**I data center.** La sintesi SNPA attribuisce ai data center oltre 37 ettari occupati nel 2024 negli interventi più significativi, soprattutto al Nord; il comunicato ISPRA parla di «oltre 37 ettari» [D, F175, F176]. La presentazione ISPRA mostra due esempi: un cantiere di circa 14 ettari a Noviglio (MI) e circa 6 ettari a Vellezzo Bellini (PV) [D, F177]. Rapportati agli 8.370 ettari lordi nazionali, i 37 ettari valgono circa lo 0,44% [S, C5-dc-su-consumo-nazionale].

Tre avvertenze. Primo, il numeratore è un minimo: «oltre» e «interventi più significativi» indicano una selezione, non un censimento, e il metodo di stima non è stato letto [F175, F176]; lo 0,44% è un limite inferiore di una quota non nota. Secondo, la sintesi dice «nel 2024», la presentazione «2023-2024» [F175, F177]; poiché la presentazione usa la stessa dicitura per gli 834 ettari lombardi che la sintesi attribuisce al 2024, le due diciture indicano probabilmente lo stesso anno ⟦DA CONFERMARE: A055⟧. Terzo, le fonti non dicono se Vellezzo Bellini, con immagini dal 2021, rientri nei 37 ettari.

**Che cosa non si può dire.** Dal dato nazionale non si ricava una quota lombarda o milanese dividendo per un denominatore regionale. Né si può confrontarlo con la logistica (+69 ettari in Lombardia nel 2024 [D, F175, F176]; poco più di 6.000 ettari nazionali dal 2006 [D, F176]): aree e periodi diversi. Il consumo di suolo della Città metropolitana e del comune di Milano non compare nelle fonti lette, comprese due pagine del rapporto BES 2025 della Città metropolitana [F175, F176, F177, F185]: **non verificato** ⟦DA CONFERMARE: A055⟧. Nessuna fonte ISPRA indica il suolo di origine (agricolo, naturale, già urbanizzato) dei 37 ettari.

## 5.3 Superfici dei siti e suolo di origine

**Perché serve una definizione.** «Superficie» può indicare il lotto, la superficie coperta o impermeabilizzata, la superficie lorda di pavimento (SLP) o l'area di cantiere; «MW» la potenza IT, quella di prelievo o la potenza termica dei gruppi elettrogeni (capitolo 3). Un rapporto m² per MW ha senso solo con le stesse definizioni in tutti i casi confrontati.

**I casi disponibili.** Le fonti lette danno superfici per sette siti lombardi.

| Sito | Superficie dichiarata | Potenza dichiarata | Fonte e tipo |
|---|---|---|---|
| Settimo Milanese (MIL03, Microsoft) | lotto circa 48.281 m²; cantiere circa 5.537 m² | 25 MWe più 25 MWe di riserva; 64 MWt | F182, documento del proponente |
| Segrate (ex CISE) | lotto 71.843 m²; SLP fase 1 24.188 m² | 132 MWt dei generatori (fase 1) | F189, blog contrario che cita atti |
| Bornasco (PV, Microsoft) | lotto circa 165.000 m², 1,3% del comune | non indicata | F188, stampa |
| Arcene (BG) | terreno circa 233.000 m², 5,5% del comune; circa 50.000 m² di superficie lorda | non indicata | F188, stampa |
| Rozzano (Noovle) | «circa 90.000 m²», tipo non specificato | non indicata per il sito | F190, proponente |
| Lacchiarella (Apto) | «quasi 23 ettari» | 300 MW, non attribuiti a un atto | F191, stampa |
| Noviglio | cantiere circa 14 ha | non indicata | F177, ente pubblico |

Nessuna coppia di righe ha le stesse definizioni. I 132 MWt di Segrate coincidono con il titolo del procedimento MASE 10977 [D, F189; rassegna P003], ma la superficie viene da un blog di parte. Per la convenzione del capitolo le cifre di Segrate, Rozzano e Settimo Milanese valgono come dichiarazioni di parte [O] finché non sono confermate su atti; Bornasco, Arcene e Lacchiarella sono dati di stampa, e le quote comunali di Bornasco e Arcene sono riferite da IrpiMedia [D via stampa, F188] ⟦DA CONFERMARE: A056⟧.

Per questo il capitolo non dà un valore medio di superficie per MW. L'unico rapporto calcolabile su un documento del proponente è quello di Settimo Milanese: 48.281 m² di lotto per 25 MWe, circa 1.930 m² per MWe [S, C5-F182-lotto-per-MWe], senza la linea di riserva, che la scheda descrive come riserva e non come potenza aggiuntiva. È una superficie di lotto (coperta e impermeabilizzata non sono riportate); i 25 MWe sono descritti come energia acquistata e la potenza IT non è indicata; il documento, letto per circa metà, è internamente incoerente (nove o dieci gruppi elettrogeni; «potenza termica» definita in kW e usata in MWt) [F182]. Mostra l'ordine di grandezza di un caso: non è un parametro e non si estende ad altri siti ⟦DA CONFERMARE: A056⟧.

Anche dentro un sito le cifre divergono: a Segrate l'autore di parte segnala che la SLP massima del piano di governo del territorio (79.028 m²) e quella della valutazione ambientale strategica (36.915 m²) differiscono di circa 42.000 m², senza spiegazione nelle fonti lette [O, F189, cifre attribuite ad atti non letti].

**Aree agricole o dismesse.** Nessun atto urbanistico letto (piano comunale, variante, studio ambientale) classifica il suolo di origine dei siti lombardi. Gli elementi disponibili sono questi:

- K2 (Zibido San Giacomo e Lacchiarella): un comunicato del Comune di Zibido, non datato nel testo, e il report dell'incontro in Regione del 26 maggio 2026, pubblicato dal Comune senza autore, descrivono l'area come a destinazione urbanistica agricola [D, F047, F171], che non dice di per sé se il suolo sia coltivato; secondo il report la Città metropolitana la colloca in ambiti agricoli strategici [O, F171]. Il Comune chiede di individuare 8,5 ettari di aree edificate o dismesse da bonificare e rinaturalizzare [O, F047], senza che le fonti diano la superficie del progetto; la Regione richiama, secondo le linee guida MASE, la restituzione «per almeno la stessa superficie» del suolo sottratto all'agricoltura [O, F171]. È il caso meglio documentato.
- Arcene: terreno agricolo; Bornasco: un secondo progetto in «zona verde coltivata», mentre l'area Microsoft è classificata «polifunzionale» dal piano del 2012 [D via stampa, F188].
- Lacchiarella (Apto) e K2: «area greenfield» secondo la stampa locale [D via stampa, F191].
- Su scala nazionale IDA, associazione degli operatori, afferma che l'80% delle superfici dei progetti analizzati riguarda aree già urbanizzate o dismesse [O, F194], senza indicare campione né denominatore.

Il dato IDA e i casi di stampa non si contraddicono necessariamente: un insieme nazionale non dichiarato contro pochi siti lombardi scelti perché controversi. Nessuno dei due è un censimento: la quota di suolo agricolo occupata dai data center in Lombardia è **non verificata** ⟦DA CONFERMARE: A056⟧.

## 5.4 Le regole urbanistiche

### Cronologia

| Data | Passaggio | Fonte |
|---|---|---|
| maggio 2025 (copertina) | Città metropolitana: album cartografico della variante STTM 3, decreto di adozione con numero e data in bianco | F186 |
| 11/05/2026 | Legambiente, CGIL e Ambiente e Lavoro chiedono emendamenti prima del voto «previsto per il 12 maggio» | F180, stampa |
| 26/05/2026 | approvazione in Consiglio regionale (deliberazione consiliare n. XII/1532 secondo la nota in calce alla copia non ufficiale; «martedì 26 maggio» secondo la stampa che riporta CIA) | F173, F192 |
| 03/06/2026 | L.R. Lombardia 11/2026; BURL n. 23 del 5/06/2026 secondo una fonte secondaria | F173 (copia non ufficiale), F054 |
| 03/08/2026 | delibere attuative DGR XII/6645 e XII/6646 (BURL n. 35 del 28/08/2026), secondo ANCE Lombardia, associazione dei costruttori; non verificate sul BURL | F102 |
| 27/10/2026 | IDA commenta modifiche «appena approvate» | F194, di parte |
| 30/11/2026 | il Consiglio regionale approva modifiche alla legge (41 sì, 24 no, 2 astenuti) | F021, stampa; F104 senza data |

Il voto, annunciato l'11 maggio per il 12 [F180], è avvenuto il 26 [F173, F192]; il motivo dello slittamento è **non verificato**. Le delibere attuative sono note solo da ANCE: gli articoli che indica come loro base corrispondono in gran parte a commi della copia che rinviano alla Giunta (non verificato per l'art. 4, c. 5), e i sessanta giorni fissati dalla legge sono compatibili con la data del 3 agosto [F102, F173].

### La legge regionale di giugno

Il testo letto è una copia non ufficiale su un sito privato (in calce: deliberazione consiliare n. XII/1532 del 26 maggio 2026); il BURL non è stato letto ⟦DA CONFERMARE: A015⟧. Secondo questa copia [D, F173]:

- i centri dati sono compresi tra gli insediamenti produttivi ai fini del contributo di costruzione, oneri di urbanizzazione inclusi (art. 5, c. 2);
- per gli insediamenti fuori dalle aree prioritarie che consumano suolo agricolo il contributo dovuto aumenta del 100%, del 200% nelle aree protette della l.r. 86/1983 (art. 5, c. 4); le misure compensative si concordano con il Comune;
- la componente rifiuti del contributo si riduce tra il 10% e il 30% e i parcheggi pertinenziali del 50%, fino al 75% (art. 3);
- oltre 10 MW di potenza di connessione l'intervento ha rilevanza sovracomunale (art. 5, c. 7);
- i criteri per perequazione e compensazione sono demandati alla Giunta (art. 5, c. 10).

La legge non contiene importi in euro: l'effetto dipende dal contributo di base di ciascun Comune, non riportato dalle fonti. Assolombarda, associazione di imprese, riporta gli stessi +100% e +200% e una soglia di 5 MW per la destinazione produttiva [O, F015]. Un commento legale dà soglie di 5, 10, 50 e 300 MW riferite alla potenza termica dei gruppi elettrogeni [O, F054], mentre la copia parla di potenza di connessione [F173]: quale grandezza misurino le soglie è **non verificato** ⟦DA CONFERMARE: A015⟧. Anche la numerazione degli articoli diverge tra la copia (art. 5) e un commento di terzi (artt. 2 e 4) [F173]. Gli oneri «raddoppiati o triplicati» di cui scrive un'autrice critica [O, F181] corrispondono nella sostanza a questi aumenti [F173].

### La Città metropolitana

La variante semplificata della STTM 3 (strategia tematico-territoriale metropolitana), adottata con decreto del Sindaco metropolitano, ammette i data center in aree a destinazione produttiva, alle condizioni fissate dai Comuni; oltre 50 MWt dei gruppi elettrogeni di emergenza applica le linee guida MASE per VIA e VAS; i Comuni chiedono mitigazione paesaggistica con attestazione di Terna, compatibilità acustica e parcheggi terziari ridotti al 20% [D, F178]. Nell'album cartografico la legenda della tavola «elementi per le aree idonee» elenca aree dismesse o da rigenerare, produttive o direzionali, infrastrutture di rete e comuni già interessati da insediamenti; aree agricole e Parco Agricolo Sud non compaiono tra i criteri esplicitati, e i perimetri non sono stati letti [D, F186].

Lo stato dell'atto è incerto: il decreto di adozione è in bianco nel numero e nella data, l'approvazione definitiva non è verificata e non è chiaro come i parcheggi ridotti al 20% della variante si coordinino con la riduzione del 50-75% della legge regionale [F178, F173] ⟦DA CONFERMARE: A057⟧. Le fonti lette non contengono norme del piano del Parco Agricolo Sud sui data center [F187].

### Le modifiche di novembre

Il testo approvato non è stato letto. Secondo due articoli di stampa, le modifiche porterebbero il contributo di costruzione «al 300%» su terreni agricoli e «al 500%» nelle aree protette; richiederebbero una variante al piano comunale per i data center oltre 5 MW di potenza di connessione incompatibili con la destinazione urbanistica, un piano attuativo sui terreni agricoli produttivi e, nella richiesta di connessione, una soluzione su stazioni elettriche esistenti o autorizzate [D via stampa, F021, F104]. «Al 300%» può indicare un contributo triplicato o aumentato del 300%: la base non è indicata, quindi non si può scrivere «triplicato» né confrontare la cifra con il +100% di giugno ⟦DA CONFERMARE: A005⟧.

IDA ha commentato il 27 ottobre 2026 modifiche «appena approvate» [O, F194], oltre un mese prima del voto consiliare: a quale passaggio si riferisca (proposta della Giunta, commissione, altro atto) è **non verificato** ⟦DA CONFERMARE: A005⟧.

## 5.5 Impatti di prossimità: rumore e calore

**Rumore.** Il solo caso letto è la valutazione previsionale di impatto acustico di un data center a Brescia, allegata a una variante urbanistica e predisposta per il proponente [F183]. Sorgenti: quattro gruppi elettrogeni da 75 dB(A) a 1 m, tre chiller da 73 dB(A) e unità minori; torri di raffreddamento non indicate [D, F183]. Al ricettore più vicino (85 o 87 m: il documento dà entrambe le distanze), con i gruppi elettrogeni accesi, l'immissione prevista è di 50,1 dB(A) di giorno e 44,7 di notte, contro limiti di classe IV di 65 e 55; il differenziale notturno a finestre aperte arriva a 2,4 dB(A) contro un limite di 3 [D, F183]. I margini sono di circa 15 e 10 dB(A) sull'immissione, ma di circa 0,6 dB(A) sul differenziale notturno [S, C5-margini-acustici-Brescia]. Per il tecnico i limiti sono rispettati per tutti i ricettori [O, F183].

Il caso dice poco oltre sé stesso: un sito di potenza non nota, una configurazione di sorgenti, la norma dei limiti non letta (il DPCM 14/11/1997 è un'ipotesi della scheda), il ricettore in una classe acustica diversa da quella del sito senza spiegazione [F183] ⟦DA CONFERMARE: A058⟧. Il margine ridotto sul differenziale notturno indica dove guardare in altri progetti, non un esito generale.

**Calore locale.** Uno studio esplorativo su 46 data center dell'area di Phoenix trova, in un'unica immagine satellitare serale del 10 luglio 2025, una temperatura di superficie entro 1 km dai data center di 39,74 °C contro una media dell'area di 39,26 °C, circa 0,5 °C in più [D, F184; S, C5-Phoenix-differenza-LST]. Gli autori presentano l'«isola di calore digitale» come ipotesi, escludono di aver dimostrato una causalità, indicano come possibili spiegazioni la zonizzazione industriale e i prezzi dei terreni e come confondenti suolo industriale, superfici impermeabili e trasporti [O, F184]. È una misura della superficie, non dell'aria, in clima desertico e senza confronto prima e dopo la costruzione: non si trasferisce a Milano senza studi su climi temperati, non ancora cercati in questo lavoro ⟦DA CONFERMARE: A058⟧.

## 5.6 Reti elettriche e suolo

Per i progetti lombardi le fonti lette non danno superfici di sottostazioni o linee: **non verificate**. Il tema compare in forma qualitativa:

- per K2 il report dell'incontro in Regione cita una sottostazione Terna al servizio di sei richieste di allacciamento di nuovi data center, tra cui K2 [D, F171]; la posizione non è indicata e il Comune di Zibido ne chiede lo spostamento [O, F047];
- la variante metropolitana chiede un'attestazione di Terna per la mitigazione paesaggistica [D, F178];
- le modifiche di novembre chiederebbero il collegamento a stazioni esistenti o autorizzate [D via stampa, F021, F104];
- Assolombarda sostiene che localizzare i siti vicino alle reti esistenti riduce le nuove opere [O, F015]; CIA Lombardia, che anche in area dismessa servono linee, cabine e connessioni [O, F192].

Le richieste di connessione e la loro distribuzione sono nel capitolo 3.

## 5.7 Le tesi a confronto

### Localizzazione: regolare o vietare il suolo agricolo

**La tesi degli operatori, nella versione migliore.** Il settore non chiede deroghe ai controlli ambientali, ma regole chiare, procedure prevedibili e un quadro nazionale coordinato [O, IDA, F194]. Già nel 2024 IDA proponeva di dare priorità alle aree dismesse e di obbligare a motivare la scelta solo per i siti greenfield [O, F179]; nel 2026 dichiara l'80% delle superfici su aree già urbanizzate o dismesse (§ 5.3) [O, F194]. Assolombarda ritiene che la legge di giugno concili sviluppo e sostenibilità e che la vicinanza alle reti riduca le opere nuove [O, F015]. Ne segue, in una nostra ricostruzione assente dalle fonti degli operatori (F194 non tratta il suolo agricolo), che le maggiorazioni scoraggiano il suolo agricolo senza escludere siti che la disponibilità di rete può rendere necessari.

**La tesi critica, nella versione migliore.** La priorità alle aree dismesse non basta senza un vincolo sulle trasformazioni agricole: anche un sito su area dismessa richiede linee, cabine e connessioni, e compensare con alberi piantati su altri terreni agricoli sposta il problema [O, CIA Lombardia, F192]. Legambiente, CGIL e Ambiente e Lavoro chiedevano di ammettere nuovi data center solo su aree e immobili dismessi e giudicavano i disincentivi «risibili» [O, F180]; Legambiente chiede rigenerazione prima delle espansioni e contrasto ai data center «in aperta campagna» [O, F193]. Il Parco Agricolo Sud esprime preoccupazione per la sottrazione di terreni agricoli [O, F187]. Dopo le modifiche di novembre, secondo la stampa, CGIL parla di «arretramento» rispetto alla proposta della Giunta e Legambiente di miglioramenti insufficienti [O, F104].

**Valutazione** [S]. Sul principio le due tesi coincidono tra loro e con la «priorità assoluta al riuso» di ISPRA, ente pubblico [O, F176]; per gli operatori la priorità sta nel documento IDA del 2024 [F179]. Divergono sullo strumento: un costo aggiuntivo o un divieto. Il testo di giugno sceglie il costo, non il divieto [F173]; se le modifiche di novembre cambino la scelta non si può dire senza il testo ⟦DA CONFERMARE: A005⟧. Sugli effetti le fonti non permettono di decidere: l'80% di IDA non ha campione, i casi critici sono pochi e di stampa, manca un censimento del suolo di origine. Sulle reti, gli argomenti di CIA (opere accessorie anche in aree dismesse) e di Assolombarda (vicinanza alle reti esistenti, ripresa dalle modifiche di novembre secondo la stampa) sono coerenti con le fonti (§ 5.6) e non quantificati. Gli originali di CIA, Legambiente e CGIL non sono stati letti; una posizione di Coldiretti non è stata trovata ⟦DA CONFERMARE: A059⟧.

### Valutazione dei singoli progetti o degli effetti cumulativi

**La tesi delle procedure per progetto, nella versione migliore.** Ogni sito ha la sua procedura (VIA, VAS, variante urbanistica), e il quadro contiene già strumenti che guardano oltre il singolo Comune: la legge di giugno dà rilevanza sovracomunale agli interventi oltre 10 MW di potenza di connessione [D, F173]; la variante metropolitana fissa criteri localizzativi comuni [D, F178] e tra gli elementi delle aree idonee elenca i comuni già interessati da insediamenti, con un ruolo che le fonti lette non precisano [D, F186]. Per K2 la Città metropolitana non ha visto, «allo stato», motivi tecnici ostativi all'avvio della variante, senza anticiparne l'esito [O, F171, F047]. Secondo IDA molte esigenze erano gestibili con gli strumenti esistenti [O, F194].

**La tesi della valutazione cumulativa, nella versione migliore.** Comitati locali elencati dall'autrice di F181 (tra gli altri Lacchiarella, Zibido San Giacomo, Opera, Magenta e Certosa di Pavia) chiedono di sospendere le autorizzazioni finché non siano valutati gli effetti cumulativi [O, F181]; comitati citati dalla stampa chiedono una moratoria in attesa di una pianificazione nazionale [O, F104]. A Segrate un autore contrario al progetto sostiene che la valutazione abbia riguardato la sola fase 1 di un sito con SLP residua di 54.840 m² [O, F189]. La sottostazione di K2, al servizio di sei richieste di connessione [D, F171], indica che una stessa opera di rete può servire più progetti.

**Valutazione** [S]. La richiesta di valutazione cumulativa poggia su elementi verificabili negli atti (fasi non valutate insieme secondo una fonte di parte, un'opera di rete al servizio di più richieste secondo un documento comunale), non ancora riscontrati sugli atti in questo lavoro; se i progetti serviti dalla stessa sottostazione siano valutati separatamente le fonti non lo dicono. Gli strumenti sovracomunali citati dalla tesi opposta esistono nei testi; se e come considerino più progetti insieme le fonti lette non lo dicono. Resta esclusa la lettura delle scelte di sito come rendita fondiaria [O, F181]: attribuisce un intento che le fonti non documentano. Quanti progetti insistano sullo stesso territorio, e con quali superfici, va ricostruito nella rassegna (capitolo 10).

## 5.8 Che cosa non si sa

- **Suolo:** consumo di suolo della Città metropolitana e del comune di Milano; metodo e periodo dei 37 ettari (A055).
- **Superfici:** superficie coperta e impermeabilizzata, potenza IT e uso precedente dei siti della rassegna, da atti (A056); a nostro giudizio la lacuna che pesa di più, perché senza di essa non si stimano né la superficie per MW né la quota agricola.
- **Regole:** testo ufficiale della L.R. 11/2026 e grandezza delle soglie (A015); testo delle modifiche di novembre e base del «300%» (A005); approvazione della variante STTM 3, perimetri delle aree idonee e norme del Parco Agricolo Sud (A057).
- **Prossimità:** norma sui limiti acustici, un secondo caso acustico, studi sul calore con misure dell'aria in clima temperato (A058).
- **Reti:** superfici di sottostazioni e linee per i progetti lombardi.
- **Posizioni:** testi originali di CIA, Legambiente e CGIL; Coldiretti (A059).

## 5.9 In breve

- Almeno 37 ettari occupati dai data center negli interventi più significativi individuati da ISPRA: circa lo 0,44% del consumo lordo nazionale 2024, un limite inferiore e non una quota [D, F175; S, C5-dc-su-consumo-nazionale] ⟦DA CONFERMARE: A055⟧. La Lombardia fa circa il 10% del consumo lordo nazionale e ha la quota di suolo consumato più alta (12,22%) [D, F175; S, C5-lombardia-su-nazionale]. Il dato milanese non è verificato.
- Le superfici dei siti hanno definizioni diverse e vengono in gran parte da stampa o da parti: nessun valore medio per MW; il caso di Settimo Milanese non è un parametro (§ 5.3) ⟦DA CONFERMARE: A056⟧.
- Il suolo di origine è documentato solo per K2 (destinazione agricola), su documenti comunali non deliberativi [D, F047, F171]; l'80% su aree urbanizzate o dismesse dichiarato da IDA non ha campione [O, F194].
- La legge regionale di giugno, nella copia letta, non vieta il suolo agricolo: fuori dalle aree prioritarie aumenta il contributo di costruzione del 100%, del 200% nelle aree protette [D, F173] ⟦DA CONFERMARE: A015⟧. Le modifiche di novembre («300%», «500%») sono note solo dalla stampa, con base non chiara [F021, F104] ⟦DA CONFERMARE: A005⟧. La variante metropolitana ammette i data center in aree produttive; la sua approvazione non è verificata [F178] ⟦DA CONFERMARE: A057⟧.
- Rumore e calore hanno un caso ciascuno, non generalizzabile: a Brescia limiti previsti rispettati, con circa 0,6 dB(A) di margine sul differenziale notturno [D, F183; S, C5-margini-acustici-Brescia]; a Phoenix circa 0,5 °C di temperatura di superficie in più entro 1 km dai data center, senza causalità dimostrata [D, F184; S, C5-Phoenix-differenza-LST] ⟦DA CONFERMARE: A058⟧.
- Operatori e critici concordano sulla priorità al riuso e divergono sullo strumento (maggiorazione o divieto); le fonti non dicono quale funzioni meglio, né se gli strumenti sovracomunali esistenti bastino per gli effetti cumulativi.
