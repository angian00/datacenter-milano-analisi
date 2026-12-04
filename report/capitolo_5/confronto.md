# Capitolo 5: confronto tra le fonti (blocco C5.2, 2026-12-04)

Base: schede F173-F194; per contesto F014, F015, F021, F025, F043, F046, F054, F104 e `dati/progetti_data_center.csv`. Nessuna fonte grezza letta e nessuna ricerca nuova. Etichette: [D] dato su fonte, [S] calcolo proprio, [O] posizione attribuita.

**Fonti di parte o di stampa (valgono per le posizioni, non per i dati):** F188 (IrpiMedia, stampa), F189 (Segrate Libera, advocacy contro), F190 (Noovle, comunicazione del proponente: advocacy a favore nel registro e, dal controllo C5.4, nella scheda), F191 (Il Sud Milano, stampa), F193 (Legambiente via stampa locale). Valgono allo stesso modo F179 e F194 (IDA, advocacy a favore), F180 e F192 (stampa che riporta associazioni), F187 (stampa), F104 e F021 (stampa). Le cifre di queste fonti si possono citare solo come «riferite da», in attesa di conferma su atti.

## Cronologia normativa e il problema di F194

Cosa dicono le schede, in ordine di data:

1. 11/05/2026: Legambiente, CGIL e Ambiente e Lavoro chiedono emendamenti prima del voto, «previsto per il 12 maggio» [F180].
2. 26/05/2026: approvazione in Consiglio regionale, secondo la stampa che riporta CIA [F192] e la nota in calce alla copia della legge (deliberazione consiliare n. XII/1532) [F173]. Controllo C5.4: entrambe le date (12 e 26 maggio) confermate sugli articoli; la causa dello slittamento non è indicata.
3. 03/06/2026: L.R. 11/2026 [F173, copia non ufficiale]; BURL n. 23 del 5/06/2026 secondo una fonte secondaria [F054].
4. 03/08/2026: delibere attuative DGR XII/6645 e XII/6646 secondo ANCE [F102]. Controllo C5.4: la «DGR 6332/2026» della scheda F173 non compare nella copia della legge (riscontro mirato): era un errore della scheda.
5. 27/10/2026: IDA commenta «modifiche appena approvate» [F194]; il comunicato non elenca articoli.
6. 30/11/2026: il Consiglio approva modifiche alla L.R. 11/2026 (41 sì, 24 no, 2 astenuti), secondo F021 (stampa); F104 (stampa, 1/12) riporta lo stesso voto senza data e parla di «proposta della Giunta».

Conclusione: F194 precede di oltre un mese l'approvazione consiliare riferita da F021 e F104. Dalle schede non si può stabilire se IDA commenti la proposta approvata dalla Giunta, un passaggio in commissione, un altro atto, oppure se la data della pagina sia errata. F194 non commenta la L.R. 11/2026 di giugno (cinque mesi prima) né, in modo verificato, le modifiche del 30/11. In bozza: «IDA ha commentato a fine ottobre 2026 modifiche alla legge regionale che descrive come appena approvate; a quale passaggio si riferisca non è verificato» ⟦DA CONFERMARE: A005⟧.

## Q1. Suolo occupato dai data center rispetto al consumo totale

**Fonti.** Consumo lordo Italia 2024: 8.370 ha; netto 7.850 ha; suolo consumato 7,17% del territorio nazionale [D, F175]. Lombardia 2024: 834 ha lordi, 768 ha netti, 66 ha di ripristino; 12,22% del territorio regionale, il valore più alto tra le regioni [D, F175, F177]. Data center: «oltre 37 ha» negli «interventi più significativi», concentrati al Nord [D, F175, F176]. Esempi: Noviglio (MI) cantiere di circa 14 ha, Vellezzo Bellini (PV) circa 6 ha [D, F177].

**Concordanze.** F175, F176 e F177 danno gli stessi valori, salvo arrotondamenti (+15,6% in F175, «16%» in F176; si usa F175).

**Divergenze apparenti.** Periodo dei 37 ha: «nel 2024» (F175) o «2023-2024» (F177). Le stesse schede mostrano che F177 etichetta «2023-2024» anche gli 834 ha lombardi che F175 chiama «2024»: le due diciture indicano probabilmente lo stesso intervallo annuale. È una lettura delle schede, non una verifica sul rapporto ⟦DA CONFERMARE: A055⟧.

**Non verificato.** Dato della Città metropolitana e del comune di Milano: assente in F175, F176, F177 e nelle pagine lette di F185. Metodo di stima dei 37 ha e suolo di origine. Se Vellezzo Bellini (immagini 2021-2024) rientri nei 37 ha.

**In bozza.** Si può scrivere: rapporto [S] 37 ha / 8.370 ha ≈ 0,4% del consumo lordo nazionale 2024, solo con formula in `scenari/capitolo_5_calcoli.json` e con l'avvertenza che il numeratore è un minimo («oltre», «interventi più significativi»), non un censimento. Non si può scrivere: quota lombarda o milanese dei data center (numeratore nazionale e denominatore regionale non sono confrontabili); confronto con la logistica (+69 ha in Lombardia [F175] contro 37 ha nazionali: aree geografiche diverse).

## Q2. Superficie per MW

**Casi disponibili e definizioni:**

| Sito | Superficie | Potenza | Fonte e tipo |
|---|---|---|---|
| Settimo Milanese (MIL03) | lotto circa 48.281 m²; cantiere circa 5.537 m² | 25 MWe + 25 MWe di riserva; 64 MWt | F182, proponente |
| Segrate (ex CISE) | lotto 71.843 m²; SLP fase 1 24.188 m² | 132 MWt (fase 1) | F189, advocacy contro (cita atti) |
| Bornasco (Microsoft) | lotto circa 165.000 m² (1,3% del comune) | non indicata | F188, stampa |
| Arcene | terreno circa 233.000 m² (5,5% del comune); circa 50.000 m² di superficie lorda | non indicata | F188, stampa |
| Rozzano (Noovle) | «circa 90.000 m²», tipo non specificato | non indicata per il sito | F190, proponente |
| Lacchiarella (Apto) | «quasi 23 ettari» | 300 MW, non attribuiti | F191, stampa |
| Noviglio | cantiere circa 14 ha | non indicata | F177, primaria |

**Concordanze.** I 132 MWt di Segrate in F189 coincidono con il titolo del procedimento MASE 10977 (P003 in `dati/progetti_data_center.csv`).

**Divergenze.** Nessuna coppia ha la stessa definizione di superficie e di potenza. In F182 i 25 MWe sono descritti come «energia acquistata» (unità di potenza usata per un'energia) e MWt è incoerente con il glossario. In F189 la SLP massima del PGT (79.028 m²) e la SLP della VAS (36.915 m²) differiscono di circa 42.113 m², segnalato dall'autore.

**In bozza.** Nessun rapporto medio m²/MW [A056]. Il calcolo di F182 (circa 1.930 m² di lotto per MWe) è [S] su documento del proponente con unità ambigua: va escluso, oppure riportato come caso singolo con formula versionata e con la doppia avvertenza (lotto, non coperto; MWe dichiarati, non MW IT). Il calcolo di F191 (circa 770 m²/MW) si basa su stampa senza atto: non usare. Le quote comunali di F188 (1,3% e 5,5%) si citano come «riferite da IrpiMedia» ⟦DA CONFERMARE: A056⟧.

## Q3. Aree agricole o dismesse

**Fonti.** ISPRA non indica il suolo di origine [F175, F176, F177]. Casi: Arcene su terreno agricolo; secondo progetto di Bornasco in «zona verde coltivata»; area Microsoft di Bornasco classificata «polifunzionale» dal PGT 2012 [F188, stampa]. Apto e K2 su area «greenfield» [F191, stampa]. A Zibido il Comune chiede di individuare 8,5 ha di aree edificate o dismesse da bonificare [O, F047]; due documenti comunali non deliberativi danno all'area di K2 destinazione urbanistica agricola [F047, F171]. IDA: l'80% delle superfici dei progetti analizzati è su aree già urbanizzate o dismesse [O/cifra di parte, F194], senza campione né denominatore.

**Divergenze.** Il dato IDA (80% su base nazionale, campione ignoto) e i casi di stampa (pochi siti lombardi, scelti perché controversi) non si contraddicono necessariamente: misurano insiemi diversi. Nessuno dei due è un censimento.

**In bozza.** Si può dire che per i siti della rassegna l'origine è documentata solo da stampa o da parte, e che manca una classificazione primaria. Non si può dare una quota di suolo agricolo ⟦DA CONFERMARE: A056⟧.

## Q4. Regole urbanistiche

**L.R. 11/2026 (testo di giugno, copia non ufficiale F173).** Centri dati compresi tra gli insediamenti produttivi ai fini del contributo di costruzione (art. 5, c. 2); fuori dalle aree prioritarie, su suolo agricolo, incremento del contributo del 100%, in aree della l.r. 86/1983 del 200% (art. 5, c. 4); riduzione della componente rifiuti tra 10% e 30% e dei parcheggi pertinenziali del 50%, fino al 75% (art. 3); oltre 10 MW di potenza di connessione rilevanza sovracomunale (art. 5, c. 7) [D da copia non ufficiale]. Nessun importo in euro.

**Concordanze.** Assolombarda dà gli stessi +100% e +200% e la soglia di 5 MW per la destinazione produttiva [F015, di parte]. Gli oneri «raddoppiati o triplicati» di F181 coincidono con un incremento del 100% e del 200% sul contributo: l'avvertenza del piano su F181 si attenua (la formula resta dell'autrice). Soglie 5/10/50/300 MW secondo un commento legale [F054].

**Divergenze.** Numerazione degli articoli: F173 (art. 5, c. 4 e c. 7) contro il commento RPLT (art. 2 e art. 4) [F173]. Grandezza delle soglie: potenza termica dei gruppi [F054] o potenza di connessione [F071, F173] ⟦DA CONFERMARE: A015⟧. Modifiche di novembre: contributo «al 300%» su terreni agricoli e «al 500%» in aree protette, variante al PGT oltre 5 MW se incompatibile, piano attuativo su terreni agricoli produttivi [F021, F104, stampa]. «Al 300%» può voler dire contributo triplicato o aumentato del 300%: la base non è indicata, quindi non si può scrivere «triplicato» né confrontarlo con il +100% di giugno ⟦DA CONFERMARE: A005⟧.

**Città metropolitana.** Variante STTM 3 adottata: data center ammessi in aree a destinazione produttiva; soglia di 50 MWt dei gruppi elettrogeni per le linee guida MASE; parcheggi terziari ridotti al 20%; compatibilità acustica; mitigazione con attestazione Terna [D, F178]. Album cartografico di maggio 2025 con tavola 16 «aree idonee» (aree dismesse, rigenerazione, produttive, reti, comuni già interessati); decreto di adozione con numero e data in bianco; le aree agricole e il Parco Sud non compaiono tra i criteri esplicitati [D, F186]. Approvazione non verificata. Il coordinamento tra parcheggi al 20% (STTM) e riduzione del 50-75% (legge) non è chiarito ⟦DA CONFERMARE: A057⟧.

**Parco Agricolo Sud.** Nessuna norma del PTC sui data center nelle schede (F187 non ne cita).

**In bozza.** Si possono descrivere le regole di giugno con l'avvertenza «copia non ufficiale» e le modifiche di novembre come «riferite dalla stampa». Non si possono dare effetti in euro.

## Q5. Rumore

Un solo caso (Brescia, F183, documento per il proponente): al ricettore più vicino (85-87 m) immissione 50,1 / 44,7 dBA diurno/notturno con gruppi elettrogeni, contro limiti di classe IV di 65 / 55 dBA; differenziale notturno fino a 2,4 dBA contro 3 dBA [D]. Il margine notturno sul differenziale è quindi di circa 0,6 dBA [S, 3 − 2,4]. Norma dei limiti non letta; distanza incoerente; potenza del sito non nota. In bozza: caso singolo, conclusione del tecnico come [O] ⟦DA CONFERMARE: A058⟧.

## Q6. Calore locale

Un solo studio (Phoenix, F184): temperatura di superficie entro 1 km dai data center circa 0,5 °C sopra la media dell'area, da un'unica immagine serale; gli autori escludono la causalità e citano confondenti (suolo industriale, superfici impermeabili) [D, F184]. Clima desertico, misura non dell'aria: non trasferibile a Milano senza altri studi. In bozza: solo come ipotesi di ricerca ⟦DA CONFERMARE: A058⟧.

## Q7. Infrastrutture elettriche e suolo

Nessuna superficie di sottostazioni o linee nelle schede. Elementi qualitativi: le modifiche di novembre chiederebbero il collegamento a stazioni esistenti o autorizzate [F021, F104, stampa]; Assolombarda sostiene la localizzazione vicino alle reti esistenti [O, F015]; CIA osserva che anche in aree dismesse restano linee, cabine e connessioni [O, F192]; il Comune di Zibido chiede lo spostamento della sottostazione Terna (P001); la variante STTM richiede un'attestazione Terna [F178]. Le linee di indirizzo regionali escludono dall'autorizzazione unica le opere di rete indicate da Terna o dal distributore [F014, bozza]. In bozza: tema da segnalare, senza cifre; rinvio al capitolo 3.

## Q8. Posizioni

Versione migliore di ciascuna, poi valutazione.

- **Operatori.** IDA (2024): priorità alle aree brownfield; obbligo di motivare la scelta solo per i siti greenfield [O, F179]. IDA (ottobre 2026): accoglie «con cauto ottimismo» le modifiche; il settore usa sempre più raffreddamento a circuito chiuso o a secco; non chiede deroghe ma regole e tempi prevedibili; molte esigenze erano gestibili con gli strumenti esistenti [O, F194]. Assolombarda: la legge concilia sviluppo e sostenibilità; localizzare vicino alle reti riduce le nuove opere [O, F015]. Noovle presenta Rozzano come modello di recupero di calore [O, F190]. *Valutazione:* la posizione è coerente nel chiedere priorità al brownfield, ma l'unica cifra a sostegno (80%) non ha campione; F194 non tratta in modo esplicito il suolo agricolo.
- **Agricoltori.** CIA Lombardia: la priorità alle aree dismesse non basta senza un vincolo sulle trasformazioni agricole; restano le opere accessorie; no a compensazioni con alberi su nuovi terreni agricoli; i costi di rete vanno a carico degli operatori [O, F192]. *Valutazione:* argomento sulle opere accessorie pertinente e coerente con Q7; nessuna cifra. Coldiretti: nessuna posizione trovata (non verificato).
- **Associazioni e sindacati.** Legambiente, CGIL, Ambiente e Lavoro: chiedevano di ammettere nuovi data center solo su aree e immobili dismessi; definivano i disincentivi «risibili» [O, F180]. Il testo di giugno non contiene un divieto ma maggiorazioni [F173], quindi la richiesta non risulta accolta in quella versione. Legambiente (maggio): rigenerazione prima delle espansioni, contrasto ai data center «in aperta campagna» [O, F193]. Dopo le modifiche, CGIL parla di «arretramento» rispetto alla proposta della Giunta, Legambiente di miglioramenti insufficienti [O, F104]. *Valutazione:* posizione coerente nel tempo; le cifre sulle rinnovabili di F180 non sono verificate e non vanno usate.
- **Enti.** ISPRA: passare dall'espansione alla rigenerazione, «priorità assoluta al riuso» [O, F176]. Parco Agricolo Sud: preoccupazione per la sottrazione di terreni agricoli; sostegno alle aziende agricole [O, F187]. Città metropolitana: criteri localizzativi su aree produttive e dismesse (F178, F186, atti). Comune di Rho: risposta procedurale senza valutazioni [F174].
- **Comitati e voci critiche.** Comitati del sud Milano e del Pavese chiedono la sospensione delle autorizzazioni fino a una valutazione degli impatti cumulativi [O, F181]; comitati citati da F104 chiedono una moratoria; Segrate Libera chiede di valutare insieme tutte le fasi del progetto [O, F189]. Elena Franco legge le scelte di sito come rendita fondiaria [O, F181]. *Valutazione:* la richiesta di valutazione cumulativa è verificabile (Segrate: fase 2 non valutata secondo F189), l'attribuzione di intenti speculativi no.

Mancano ancora i testi originali di Legambiente, CGIL e CIA ⟦DA CONFERMARE: A059⟧.

## Priorità per la bozza C5.3

1. Q4 come asse del capitolo: regole di giugno (copia non ufficiale), variante STTM adottata, modifiche di novembre riferite dalla stampa; cronologia esplicita con F194 non attribuito.
2. Q1 con il solo rapporto [S] 37/8.370 versionato e con le avvertenze; dato milanese dichiarato mancante.
3. Q2-Q3 come tabella di casi con definizioni e tipo di fonte, senza medie.
4. Q8 a posizioni affiancate, con valutazione limitata a ciò che le schede verificano.
5. Q5-Q7 brevi, come casi singoli e rinvii.
6. Calcoli da versionare in `scenari/capitolo_5_calcoli.json`: 37/8.370; margine differenziale 3 − 2,4 dBA. Il calcolo di F182 solo se si decide di tenerlo.

## Proposte per APERTI.md (applicate nel controllo C5.4)

- **A005:** aggiungere data 30/11 da F021 (stampa); F194 del 27/10 commenta «modifiche appena approvate» con passaggio non identificato; base del «300%/500%» non chiara. Il titolo resta valido.
- **A015:** segnalare che la scheda F173 cita la DGR 6332/2026 mentre F102 dà le DGR XII/6645 e 6646.
- **A055:** la questione del periodo dei 37 ha è probabilmente un problema di dicitura (vedi Q1); resta aperto il dato milanese (F185 negativo, 1 tentativo).
- **A056:** registrare i casi di F188-F191 come piste da confermare sui fascicoli VIA (MASE 10977, 11715, 11503 non accessibili); dato IDA 80% senza campione.
- **A057:** aggiungere F186 (adozione con data in bianco, maggio 2025) e la questione parcheggi 20% contro 50-75%.
- **A059:** CIA trovata (F192), IDA 2026 trovata (F194), Parco Sud (F187); Coldiretti non trovata; restano gli originali di Legambiente, CGIL e CIA.
- **Rassegna (`dati/progetti_data_center.csv`, nota su P001-P002) o A056:** F191 collega il procedimento MASE 11503 al campus Apto, distinto da K2: indizio di stampa sulla relazione P001-P002.
