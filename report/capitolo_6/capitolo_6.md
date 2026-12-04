# Capitolo 6. Emissioni e bilancio climatico

*Bozza del 4 dicembre 2026 (C6.3). Base: schede in `fonti/schede/` e `confronto.md`, quasi tutte da letture parziali. Calcoli [S] in `scenari/capitolo_6_calcoli.json` (`scripts/calcoli_emissioni.py`).*

Etichette: [D] dato su fonte (anche [D via stampa]); [S] calcolo nostro, con l'ID del calcolo; [O] posizione o previsione attribuita, comprese le cifre che i proponenti dichiarano nei propri documenti quando non sono verificate altrove. [Fxxx] rimanda a `fonti/registro.csv`, ⟦DA CONFERMARE: Axxx⟧ ad `APERTI.md`.

## 6.1 Le domande del capitolo

Quali emissioni si attribuiscono a un data center; con quale fattore si calcolano quelle elettriche e che cosa cambia tra il conto «per localizzazione» e quello «di mercato»; che cosa si sa dei gruppi elettrogeni e delle emissioni incorporate; rispetto a quali denominatori si leggono i numeri; come si confrontano le posizioni.

In sintesi: il sito ipotetico del capitolo 3 (75 MW IT, 427 GWh l'anno nel caso base) corrisponde, con il fattore medio italiano, a circa 82.000-85.000 t di CO2 l'anno, con un intervallo di calcolo tra circa 28.000 e 377.000 t [S, C6-localizzazione; F135]. Nel caso base è circa lo 0,15% delle emissioni dell'elettricità italiana del 2024 [S, C6-quote; F135]. Il fattore medio non misura l'effetto di un carico in più. Il conto «di mercato» è un'altra grandezza, legata ai contratti del gestore: senza contratti né garanzie d'origine il caso base varrebbe circa 179.000 t [S, C6-mercato-quota-non-coperta; F151]. Nessuna fonte letta permette di stimare la CO2 dei gruppi elettrogeni, né riporta dati di emissione di operatori attivi in Lombardia.

## 6.2 Che cosa si conta

Tre gruppi di emissioni; lo schema è nostro [S], perché il testo del GHG Protocol sugli ambiti (*scope*) non è stato letto:

- **dirette**: la combustione nei gruppi elettrogeni di emergenza e le perdite dei gas refrigeranti degli impianti di raffreddamento;
- **elettriche**: le emissioni delle centrali che producono l'elettricità consumata dal sito (nel GHG Protocol sono lo *Scope 2*);
- **incorporate**: quelle della produzione, del trasporto e dello smaltimento dei server e dei materiali dell'edificio.

Nell'unico studio letto sul ciclo di vita dei server la quota operativa, in gran parte elettrica, prevale: per la flotta di acceleratori TPU di Google le emissioni operative valgono circa il 90% del ciclo di vita se l'elettricità è contata per localizzazione, circa il 70% se è contata con il metodo di mercato [D, dati di prima parte, F143].

**CO2 o CO2 equivalente.** I fattori elettrici ISPRA [F135] e il fattore residuo europeo [F151] sono espressi in grammi di CO2 per kWh: comprendono la sola anidride carbonica, non metano e protossido di azoto. Inventari [F145, F146] e studi sul ciclo di vita [F143, F154] sono in CO2 equivalente. Gli scenari sono quindi in **t CO2**, e ogni rapporto con un totale in CO2eq è un'approssimazione dichiarata.

## 6.3 Quanto emette un kWh in Italia

Fattori di emissione del settore elettrico secondo ISPRA [D, F135]:

| Base del fattore | 2024 | 2025 (preliminare) |
|---|---|---|
| Energia consumata (include perdite di rete e quota importata) | 192,6 gCO2/kWh | 199,6 gCO2/kWh |
| Produzione lorda nazionale | 209,4 gCO2/kWh | 213,8 gCO2/kWh |
| Produzione netta (al netto dei servizi ausiliari) | 215,6 gCO2/kWh | 220,1 gCO2/kWh |
| Solo produzione termoelettrica lorda | 370,7 gCO2/kWh | 366,5 gCO2/kWh |

Per un consumatore allacciato alla rete la base pertinente è l'energia consumata: la usiamo negli scenari, con i valori 2024 e 2025 come estremi; le altre righe hanno denominatori diversi e non si mescolano. Nel 2024 il settore elettrico ha emesso 67,8 Mt di CO2, di cui 56,4 per l'elettricità e 11,5 per il calore [D, F135]. La produzione da fonti rinnovabili era il 49,9% del totale nel 2024 e circa il 48% nel 2025 (dato preliminare) [D, F135].

Tre limiti. Primo, il perimetro delle emissioni è la produzione nazionale: le importazioni sono attribuite al Paese che le produce [D, F135]. Secondo, circa il 60% del rapporto non è stato letto: metodologie di dettaglio e serie storiche non sono verificate. Terzo, e più importante: **un fattore medio annuo non è un fattore marginale**. Dice quanta CO2 il sistema ha emesso in media per kWh consumato, non quali centrali si accendono o quali impianti si costruiscono per servire un carico nuovo di decine di MW. ⟦DA CONFERMARE: A044⟧ Le fonti lette non contengono un fattore marginale per l'Italia: l'effetto di un nuovo data center sulle emissioni del sistema resta **non verificato**.

## 6.4 Due modi di contare l'elettricità

Il GHG Protocol, standard volontario per la contabilità aziendale delle emissioni, prevede per lo Scope 2 due metodi (descrizione nostra: il testo della guida non è stato letto, ⟦DA CONFERMARE: A040⟧):

- **per localizzazione** (*location-based*): l'energia consumata per il fattore medio della rete in cui il sito si trova;
- **di mercato** (*market-based*): l'energia per i fattori legati agli strumenti contrattuali che l'impresa acquista (garanzie d'origine, contratti di acquisto a lungo termine o PPA); per l'energia non coperta si usa il mix residuo [D, F151].

Il **mix residuo** (*residual mix*) è il fattore dell'energia che resta dopo aver tolto quella venduta con certificati. Per l'Italia 2025 l'associazione europea degli enti di emissione dei certificati (AIB) lo calcola in 420,2 gCO2/kWh, contro una media europea di 435 [D, F151]: più del doppio del fattore medio ISPRA sul consumato dello stesso anno (199,6, preliminare) [D, F135]. Non è una contraddizione: togliendo l'energia rinnovabile già «venduta» con le garanzie d'origine, resta un mix più ricco di fossili [S]. Gli altri valori italiani del documento AIB (mix dei fornitori 276,57, mix di produzione 225,04 gCO2/kWh) [D, F151] hanno metodi diversi da quelli ISPRA e non li riconciliamo con il §6.3.

**Lo stato delle regole.** Nel luglio 2025 il consiglio indipendente del GHG Protocol ha avviato la consultazione su una revisione dei due metodi, con criteri di abbinamento regionale e orario (quello orario obbligatorio solo per le dichiarazioni volontarie di energia pulita); il testo dei requisiti principali era atteso «entro la metà del 2026» [D, F139]. Il calendario è slittato: nella riunione del 6 ottobre 2026 non è stata presa una decisione formale, il consiglio ha espresso un orientamento favorevole (10 su 10) al cosiddetto «Metodo 1» e la nuova consultazione pubblica è prevista nel secondo trimestre 2027 [D, F148]. Restano aperti il ruolo del metodo di mercato negli acquisti volontari e il requisito di addizionalità, cioè che il contratto finanzi impianti che altrimenti non sarebbero costruiti [D, F148].

**La convenzione del capitolo.** Riportiamo le due grandezze separate, senza sottrarle ⟦DA CONFERMARE: A040⟧: la loro differenza è l'effetto di un'attribuzione contrattuale, non una riduzione di emissioni del sistema, che dipende dall'addizionalità (§6.9). Nelle fonti lette non ci sono dati Scope 2 di operatori attivi in Lombardia: la scheda informativa di AWS sull'Italia non riporta valori in nessuno dei due metodi [D, F141] ⟦DA CONFERMARE: A041⟧.

## 6.5 I gruppi elettrogeni di emergenza

I gruppi elettrogeni a gasolio entrano in funzione se manca la rete e vanno provati periodicamente. Le emissioni dipendono dalle ore di funzionamento, che nelle fonti lette sono dichiarate dai proponenti e non fissate da atti autorizzativi ⟦DA CONFERMARE: A039⟧.

**Potenze.** I procedimenti di valutazione ambientale lombardi citano i gruppi in potenza **termica**: 132 MWt a Segrate, 270 MWt a Rozzano, oltre 50 MWt a Bornasco [D, solo titoli dei procedimenti, F026, F028, F029]. La potenza termica nominale è il potere calorifico del combustibile per la portata massima bruciata [D, F068]: misura il combustibile in ingresso, non l'elettricità prodotta. Nel progetto MIL03 di Microsoft a Settimo Milanese i 10 gruppi hanno circa 25,26 MW elettrici e 64 MW termici [O, dichiarazione del proponente, F142]; il rapporto è circa 2,5 [S, C6-controlli], su una bozza con potenze termiche in parte incoerenti.

**Che cosa dichiarano due progetti a Settimo Milanese:**

- **MIL03** (Microsoft, bozza 2023): circa 37.000 litri di gasolio l'anno; prove descritte in modo incoerente (trimestrali da 60 minuti più una annuale da 90, oppure 5 ore annue per generatore); emergenza assunta non oltre 48 ore, senza limite annuo. Ossidi di azoto (NOx) 64,65 g/s per tutti i gruppi senza catalizzatore selettivo (SCR) e 2,03 g/s con SCR; particolato 0,40 g/s [O, dichiarazione del proponente, F142]. Sono tassi istantanei, non quantità annue; la CO2 non è riportata.
- **ML9** (Equinix): 16 gruppi su 35 del sito; 226 ore di manutenzione l'anno; NOx 7,25 t/anno senza SCR e 0,976 con SCR, cioè -86,5% [S, C6-controlli]; particolato 0,004 t/anno; monossido di carbonio 0,089 t/anno; limite di 500 ore annue dichiarato dal proponente, non da un atto [O, dichiarazione del proponente, F153]. Neppure qui la CO2 è riportata.

**Perché non stimiamo la CO2.** Servirebbero litri, densità e fattore di emissione. Il fattore nazionale c'è, 3,155 t CO2 per tonnellata [D, F152], ma per il «gasolio riscaldamento» e con coefficienti 2013-2015; la densità non ha fonte tra quelle lette: la CO2 dei gruppi resta **non verificata** ⟦DA CONFERMARE: A039⟧.

**Inquinanti locali.** Sono trattati nel capitolo 10. Per gli NOx manca un totale lombardo con cui confrontare le 7,25 t di ML9; le cifre di stampa su Magenta (141 generatori, 2.112 ore l'anno) sono attribuite a un esponente dei comitati e non verificate [O via stampa, F017].

## 6.6 Emissioni incorporate e gas fluorurati

**Hardware.** L'unico studio letto sul ciclo di vita dei server è un preprint di autori di Google sulle sue TPU [F143]. Per una macchina TPU v6e in sei anni riporta 692 kg CO2eq incorporati e 2.141 kg operativi con il metodo di mercato, 5.759 con quello per localizzazione [D, dati di prima parte, F143]: la quota incorporata è quindi circa il 24% o l'11% secondo il metodo [S, C6-controlli]. La costruzione del data center vale meno del 5% del ciclo di vita [D, F143]. Perimetro senza rack, rete e ausiliari; dati di un'unica impresa, non verificati da terzi, non estendibili a GPU o server generici.

**Edificio e raffreddamento.** Una tesi di laurea magistrale di Harvard, non revisionata, stima per un caso di 50 MW, senza server, circa 154 t CO2eq per MW nelle fasi di produzione dei materiali (A1-A3) con raffreddamento evaporativo e circa 62 con immersione in liquido [D, tesi non revisionata, F154]. Per il sito ipotetico del capitolo 3 sarebbero circa 4.650-11.550 t CO2eq, l'equivalente di 0,05-0,14 anni delle sue emissioni elettriche per localizzazione nel caso base [S, C6-incorporate-edificio; F154, F135], assumendo che i MW «di capacità di calcolo» della tesi siano MW IT. Con le incoerenze di unità e perimetro della tesi e un solo caso statunitense, è un ordine di grandezza, non una stima per Milano.

**Gas fluorurati.** Il Regolamento (UE) 2024/573, applicabile dall'11 marzo 2024, prevede l'eliminazione degli idrofluorocarburi (HFC) entro il 2050, con diritti di produzione dal 60% della media 2011-2013 nel 2025 al 15% entro il 2036, e regole più severe sulle perdite [D, F144]. Gli obblighi specifici per i refrigeratori dei data center non sono verificati, perché il testo giuridico non è stato letto ⟦DA CONFERMARE: A042⟧. Nessuna fonte riporta quantità di refrigeranti o perdite di data center italiani.

## 6.7 I denominatori

Termini di confronto con fonte:

| Denominatore | Valore | Gas e perimetro | Fonte |
|---|---|---|---|
| Elettricità italiana, 2024 | 56,4 Mt | CO2; produzione nazionale | [D, F135] |
| Gas serra della Lombardia, 2023 | 60,5 Mt (57,3 con LULUCF) | CO2eq, escluso uso del suolo (LULUCF) | [D, F145] |
| Gas serra dell'Italia, 2024 | «poco più di 360» Mt | CO2eq, perimetro non indicato | [D, approssimato, F146] |
| Consumo elettrico lombardo, 2023 | 63.123,9 GWh | perimetro non indicato | [D via stampa, F147] |

Il totale lombardo viene da un rapporto della Regione che cita dati ARPA (inventario INEMAR non letto); del totale italiano conosciamo solo la cifra arrotondata ⟦DA CONFERMARE: A038⟧. Il consumo lombardo viene da un quotidiano che cita Terna ⟦DA CONFERMARE: A009⟧. Non è verificato se l'inventario lombardo attribuisca le emissioni elettriche al luogo di produzione o a quello di consumo: la Lombardia produce in parte l'elettricità che consuma (34.458 GWh termoelettrici nella stessa fonte di stampa, anno non esplicito) [D via stampa, F147], e da questa scelta dipende quanto dell'elettricità di un data center lombardo entri nel denominatore regionale.

**Obiettivi.** Il programma regionale PREAC fissa al 2030 una riduzione del 43,8% rispetto al 2005, quando le emissioni erano 86,5 Mt CO2eq [D, F145]. Nel 2023 la riduzione era circa del 30%, e il livello obiettivo corrisponde a circa 48,6 Mt: la distanza da colmare è circa 11,9 Mt [S, C6-PREAC; F145], con le avvertenze di perimetro dette sopra. A livello nazionale il dossier della Camera riporta per il PNIEC 2024 un obiettivo del 63,4% di consumi elettrici coperti da rinnovabili al 2030 [D, fonte secondaria, F138]; non lo confrontiamo con il 49,9% del 2024 [F135] perché non è verificato che usino lo stesso metodo ⟦DA CONFERMARE: A043⟧.

## 6.8 Scenari di emissione [S]

**Impostazione.** Lo scenario riprende il sito ipotetico del capitolo 3: carico IT 50-75-140 MW, utilizzo 30-50-100%, PUE 1,10-1,30-1,54 [S, F002, F012, F019, F005]. Non è un progetto reale. Il carico deriva da potenze di prelievo richieste alla rete lette come potenza IT, quindi l'estremo alto è sovrastimato; riportiamo anche la lettura dei 75 MW come prelievo.

> CO2 per localizzazione (t/anno) = energia (GWh/anno) × fattore sul consumato (gCO2/kWh)

con fattore 192,6 (2024) e 199,6 (2025 preliminare) gCO2/kWh [D, F135]. Un GWh per un grammo per kWh fa una tonnellata.

| Scenario [S] | Energia | CO2 per localizzazione | Quota dell'elettricità italiana 2024 | Rapporto con i gas serra lombardi 2023 |
|---|---|---|---|---|
| Minimo | 145 GWh | 27.800-28.900 t | 0,05% | 0,05% |
| Base | 427 GWh | 82.300-85.200 t | 0,15% | 0,14% |
| Base, 75 MW letti come prelievo | 329 GWh | 63.300-65.600 t | 0,11-0,12% | 0,10-0,11% |
| Massimo | 1.889 GWh | 363.800-377.000 t | 0,67% | 0,62% |

Valori arrotondati [S, C6-energia, C6-localizzazione, C6-quote; F135, F145]. Minimo e massimo combinano tutti gli estremi: casi limite, senza probabilità. L'ultima colonna è un rapporto CO2 su CO2eq, con anni diversi (2024-2025 il fattore, 2023 il denominatore) ⟦DA CONFERMARE: A038⟧. Rispetto al totale nazionale di gas serra il caso base vale al più circa lo 0,024%, il massimo al più circa lo 0,11%, perché il denominatore è «poco più di 360» Mt [S, C6-quote; F146].

**Sensibilità.** Variando un parametro per volta rispetto al caso base, con i due fattori, l'utilizzo porta le emissioni tra circa 49.000 e 170.000 t, il carico IT tra 55.000 e 159.000 t, il PUE tra 70.000 e 101.000 t [S, C6-sensibilita; F135]. Come per l'energia nel capitolo 3, quanto è grande e quanto lavora l'impianto conta più dell'efficienza degli ausiliari; la differenza tra i fattori 2024 e 2025 sposta il risultato di circa il 3,6% [S, su F135].

**Altri confronti.**

- Il caso base equivale a circa lo 0,7% della distanza tra le emissioni lombarde del 2023 e l'obiettivo PREAC 2030 [S, C6-PREAC; F145, F135]. È un ordine di grandezza: CO2 su CO2eq, e criterio di attribuzione delle emissioni elettriche non verificato ⟦DA CONFERMARE: A038⟧.
- In energia, il caso base è lo 0,68% del consumo elettrico lombardo del 2023 (0,23-2,99% nell'intervallo) [S, C6-energia-Lombardia; D via stampa, F147] ⟦DA CONFERMARE: A009⟧.
- La previsione di Terna di 11 TWh di consumo dei data center italiani al 2030 [O, F003], moltiplicata per il fattore 2024-2025 invariato, darebbe circa 2,1-2,2 Mt di CO2, il 3,8-3,9% delle emissioni dell'elettricità italiana del 2024, pari a circa 26 siti come il caso base [S, C6-Terna-2030; F003, F135]. Il fattore al 2030 sarà diverso, in una direzione e misura che le fonti lette non stimano: è solo un ordine di grandezza.

**La grandezza di mercato, a parte.** Se il gestore non acquistasse garanzie d'origine né contratti, nel conto di mercato tutta l'energia prenderebbe il mix residuo: circa 179.000 t nel caso base, 61.000-794.000 t nell'intervallo [S, C6-mercato-quota-non-coperta; F151]. Se il 60% dell'energia fosse coperto da strumenti contrattuali, soglia che secondo la stampa compare nelle modifiche regionali del 30 novembre 2026 (con autoproduzione o garanzie d'origine) [D via stampa, F021] ⟦DA CONFERMARE: A005⟧, il restante 40% varrebbe circa 72.000 t nel caso base [S, C6-mercato-quota-non-coperta; F151]. A questa cifra va aggiunta la quota attribuita all'energia coperta, che dipende dallo strumento: il fattore da attribuirle non è nelle schede lette e non lo calcoliamo. Queste cifre non vanno confrontate con la colonna per localizzazione come se la differenza fosse CO2 evitata: sono due modi di attribuire le stesse emissioni di sistema ⟦DA CONFERMARE: A040⟧. Il mix residuo è del 2025; quello degli anni di esercizio non è noto.

## 6.9 Le tesi a confronto

Per ciascun tema presentiamo la tesi nella forma più solida ricostruibile dalle fonti (la ricostruzione è nostra, le frasi [O] sono attribuite), poi la valutazione. Nessun operatore attivo in Lombardia ha una posizione o un dato schedato sul tema; per i comitati dipendiamo dalla stampa ⟦DA CONFERMARE: A011⟧.

### Certificati e PPA: riducono le emissioni?

**La tesi favorevole, nella versione migliore.** Il metodo di mercato attribuisce in modo legalmente tracciabile gli attributi ambientali dell'energia e permette alle imprese di segnalare una domanda di energia pulita indipendente dai flussi fisici [O, partecipanti alla consultazione, F148]. I contratti di lungo periodo con impianti nuovi possono far costruire capacità che altrimenti non ci sarebbe: per gli Stati Uniti un policy paper stima 55-85 GW eolici e solari aggiuntivi al 2030 trainati dai PPA aziendali [S degli autori, F150]. Il mercato ha una scala misurabile: oltre 270 TWh di PPA acquistati nel mondo nel 2024 [D come riportato, F140]. Anche la revisione più critica riconosce che PPA con impianti nuovi e locali, abbinati su base oraria, producono riduzioni significative delle emissioni di sistema [D, risultato di modelli, F149].

**La tesi critica, nella versione migliore.** Una revisione di otto studi modellistici, pubblicata su rivista con revisione paritaria, conclude che con le politiche recenti l'acquisto di certificati con abbinamento annuale non produce riduzioni significative rispetto a un mondo senza quel mercato, perché gli investimenti si concentrano sulle risorse più economiche, che sarebbero state realizzate comunque [D, risultato di modelli, F149]. Una metanalisi conclude che senza requisiti di addizionalità anche l'abbinamento orario al 90-100% ha effetti minimi o nulli, e osserva che la revisione dello Scope 2 non prevede l'obbligo di nuova costruzione [O, autori, F140]. Nella consultazione alcuni partecipanti temono che le modifiche riducano la distinzione tra i due metodi [O, F148].

**Valutazione** [S]. Le due tesi convergono più di quanto sembri: le fonti che sostengono l'efficacia dei contratti la legano alla costruzione di impianti nuovi [F150, F149], e le fonti critiche ammettono un effetto proprio in quel caso [F149]. Il disaccordo è su quanto spesso i contratti reali soddisfino questa condizione, e nessuna fonte letta lo misura. Entrambe le parti hanno limiti. Il paper favorevole è redatto da studenti, non revisionato, con dati fino al 2020, e assume l'addizionalità senza verificarla; tra i sostenitori del centro c'è un acquirente di PPA citato nel testo [F150]. La revisione critica è stata letta solo nella sintesi e il suo risultato dipende dalla politica modellata [F149]; la metanalisi non è revisionata, è ospitata da un fornitore di dati sulle emissioni di rete e dichiara sostenitori del settore tecnologico [F140]. Nessuna fonte riguarda l'Italia o le garanzie d'origine italiane ⟦DA CONFERMARE: A041⟧. Una dichiarazione di «energia rinnovabile al 100%» di un gestore non basta quindi a dire se le emissioni del sistema siano diminuite: servono tipo di strumento, età e localizzazione degli impianti, abbinamento temporale.

### Gruppi diesel o alternative

**La tesi critica, nella versione migliore.** Legambiente Lombardia chiede che gli allacciamenti dei data center siano accompagnati da fotovoltaico e accumulo, senza gruppi diesel di continuità [O, F113]. Comitati tra Milano e Pavia chiedono studi di ricaduta degli inquinanti su almeno 10 km, l'inclusione del PM2.5 e la valutazione dell'effetto cumulo dei progetti [O via stampa, F017]. A sostegno: tre soli procedimenti lombardi sommano oltre 450 MW termici di gruppi [S, su F026, F028, F029], e il sito di ML9 conta 35 gruppi [O, F153].

**La tesi dei proponenti, nella versione migliore.** I gruppi funzionano solo per prove programmate e in emergenza. I proponenti dichiarano ore di manutenzione limitate (226 l'anno per ML9), un limite annuo (500 ore per ML9) e catalizzatori SCR che riducono gli NOx di circa l'86% [O, F153; S, C6-controlli]; MIL03 prevede come combustibile anche l'HVO, in alternativa al gasolio [O, F142]; il fattore di emissione dell'HVO non è nelle fonti lette.

**Valutazione** [S]. Le due posizioni non si possono confrontare in quantità con le fonti lette: le ore sono dichiarate dai proponenti e non fissate da atti letti, i due documenti non coincidono (226 ore di manutenzione contro un limite di 500; prove descritte in modo incoerente in MIL03), e la CO2 non è riportata né calcolabile ⟦DA CONFERMARE: A039⟧. Per questo non confrontiamo i gruppi con le emissioni elettriche. Nessuna fonte letta valuta se fotovoltaico e accumulo possano sostituire i gruppi in un sito di decine di MW, né a quale costo.

### Quanto pesa un data center sul bilancio climatico

**La tesi del peso contenuto, nella versione migliore.** Un singolo grande sito vale, nel caso base, circa lo 0,15% delle emissioni dell'elettricità italiana [S, C6-quote; F135], e nel 2024 circa metà della produzione elettrica italiana era rinnovabile (49,9%) [D, F135]. Le emissioni incorporate dell'edificio sono una frazione piccola del ciclo di vita [D, F143; D, tesi, F154].

**La tesi del peso rilevante, nella versione migliore.** Le richieste di allacciamento non riguardano un solo sito: la previsione di Terna al 2030 corrisponderebbe, a fattore costante, al 3,8-3,9% delle emissioni attuali dell'elettricità italiana [S, C6-Terna-2030; F003, F135]. La Lombardia deve ancora ridurre di circa 11,9 Mt CO2eq per l'obiettivo 2030 [S, C6-PREAC; F145], e un nuovo carico può rendere più lenta la riduzione delle emissioni del sistema, se la nuova produzione rinnovabile va in parte a coprirlo invece di sostituire le fonti fossili (argomento qualitativo, nostra ricostruzione: le fonti lette non lo quantificano).

**Valutazione** [S]. Come nel capitolo 3 per l'energia, entrambe sono corrette sui propri denominatori: un sito è piccolo rispetto al sistema; molti siti pesano qualche punto percentuale delle emissioni elettriche. Il punto più forte della seconda, l'effetto del nuovo carico sulla decarbonizzazione, è proprio quello che il fattore medio non misura e che nessuna fonte letta quantifica. Il punto più forte della prima, la quota rinnovabile già raggiunta, non dice come evolverà il fattore: tra il 2024 e il 2025 (dato preliminare) è salito da 192,6 a 199,6 gCO2/kWh [D, F135], e la traiettoria al 2030 dipende dal PNIEC, il cui obiettivo non è confrontabile con i dati ISPRA senza verifica ⟦DA CONFERMARE: A043⟧.

## 6.10 Che cosa non si sa

- **Effetto marginale** di un nuovo carico sul sistema elettrico italiano: nessuna fonte. È l'incertezza che pesa di più sulla lettura degli scenari.
- **Quanto emetterà un progetto lombardo**: nessun consumo dichiarato letto; gli scenari usano un sito ipotetico.
- **Denominatori**: totale italiano esatto e perimetro, inventario INEMAR, criterio di attribuzione delle emissioni elettriche in Lombardia (A038); consumo lombardo da fonte primaria (A009); metodo dell'obiettivo PNIEC (A043).
- **Gruppi elettrogeni**: ore autorizzate ed effettive, t/anno per sito, densità e fattore vigente del gasolio (A039).
- **Conto di mercato**: esito della revisione Scope 2 (A040); dati di operatori in Lombardia ed efficacia delle garanzie d'origine italiane (A041); testo delle modifiche regionali (A005).
- **Altre emissioni**: obblighi sui refrigeranti e perdite (A042); incorporate di server generici, GPU ed edifici italiani.
- **Posizioni**: documenti diretti dei comitati (A011); nessuna posizione di operatori.

## 6.11 In breve

- I fattori ISPRA misurano la sola CO2 e sono medi, non marginali.
- Sito ipotetico del capitolo 3: circa 82.000-85.000 t CO2/anno per localizzazione nel caso base (28.000-377.000 nell'intervallo), lo 0,15% delle emissioni dell'elettricità italiana 2024 [S, C6-localizzazione, C6-quote; F135].
- Il conto di mercato è un'altra grandezza: al mix residuo, senza strumenti contrattuali, il caso base vale circa 179.000 t [S; F151]; la differenza tra i due conti non è CO2 evitata.
- Le fonti lette sui certificati convergono: quelli annuali da soli hanno effetti modesti, i contratti con impianti nuovi e abbinamento orario possono averne; nessuna riguarda l'Italia.
- La CO2 dei gruppi elettrogeni non è calcolabile con le fonti lette; le cifre sugli NOx sono dichiarazioni dei proponenti.
