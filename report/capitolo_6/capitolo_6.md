# Capitolo 6. Emissioni e bilancio climatico

## 6.1 Le domande del capitolo

Quali emissioni si attribuiscono a un data center; con quale fattore si calcolano quelle elettriche e con quale metodo di conto; che cosa si sa di gruppi elettrogeni ed emissioni incorporate; con quali denominatori si leggono i numeri; come si confrontano le posizioni.[^c6-letture]

In sintesi: il sito ipotetico del capitolo 3 (75 MW IT, 427 GWh l'anno nel caso base) corrisponde, con il fattore medio italiano, a circa 82.000-85.000 t di CO2 l'anno (intervallo di calcolo 28.000-377.000 t), circa lo 0,15% delle emissioni dell'elettricità italiana del 2024 [S, C6-localizzazione, C6-quote; D, F135]. Il fattore medio non misura l'effetto di un carico in più. Il conto «di mercato» è un'altra grandezza, legata ai contratti del gestore. Per i gruppi elettrogeni le fonti lette permettono solo un limite superiore della CO2 delle prove di manutenzione, al più qualche centinaio di tonnellate l'anno per sito [S, C6-gruppi-CO2-limite]; nessuna riporta dati di emissione di operatori attivi in Lombardia.

## 6.2 Che cosa si conta

Tre gruppi di emissioni; lo schema è nostro [S]:[^c6-ghg-scope]

- **dirette**: la combustione nei gruppi elettrogeni di emergenza e le perdite dei gas refrigeranti degli impianti di raffreddamento;
- **elettriche**: quelle delle centrali che producono l'elettricità consumata dal sito (nel GHG Protocol, lo *Scope 2*);
- **incorporate**: quelle della produzione, del trasporto e dello smaltimento dei server e dei materiali dell'edificio.

L'unico studio letto sul ciclo di vita dei server è di autori di Google sui propri acceleratori per l'intelligenza artificiale (TPU): le emissioni operative, in gran parte elettriche, varrebbero circa il 90% del ciclo di vita con l'elettricità contata per localizzazione, circa il 70% con il metodo di mercato [O, F143].[^c6-google-quote]

**CO2 o CO2 equivalente.** I fattori elettrici ISPRA [F135] comprendono la sola anidride carbonica, non metano e protossido di azoto; anche il mix residuo calcolato da AIB [F151] è in gCO2/kWh.[^c6-aib-gas] Inventari [F145, F146] e studi sul ciclo di vita [F143, F154] sono in CO2 equivalente. Gli scenari sono in **t CO2**; ogni rapporto con un totale in CO2eq è un'approssimazione dichiarata.

![Figura 6.1. Quali emissioni di un data center le fonti lette permettono di quantificare, con quale unità e quale gas. Matrice qualitativa: nessuna grandezza è rappresentata. Calcoli [S] su dati [D] (F135, F151, F154), dichiarazioni [O] (F142, F143, F153), norma [D] (F144).](../grafici/cap6_conti.png)

⟦DA CONFERMARE: A039⟧[^c6-fig61]

## 6.3 Quanto emette un kWh in Italia

Fattori di emissione del settore elettrico secondo ISPRA [D, F135]:

| Base del fattore | 2024 | 2025 (preliminare) |
|---|---|---|
| Energia consumata (include perdite di rete e quota importata) | 192,6 gCO2/kWh | 199,6 gCO2/kWh |
| Produzione lorda nazionale | 209,4 gCO2/kWh | 213,8 gCO2/kWh |
| Produzione netta (al netto dei servizi ausiliari) | 215,6 gCO2/kWh | 220,1 gCO2/kWh |
| Solo produzione termoelettrica lorda | 370,7 gCO2/kWh | 366,5 gCO2/kWh |

Per un consumatore allacciato alla rete usiamo l'energia consumata, con i valori 2024 e 2025 come estremi [S]; le altre righe hanno denominatori diversi e non si mescolano. Nel 2024 il settore elettrico ha emesso 67,8 Mt di CO2, di cui 56,4 per l'elettricità e 11,5 per il calore [D, F135]. Le rinnovabili erano il 49,9% della produzione nel 2024 e circa il 48% nel 2025 (preliminare) [D, F135].

Due limiti.[^c6-ispra-lettura] Le importazioni sono attribuite al Paese che le produce [D, F135]. Soprattutto, **un fattore medio annuo non è un fattore marginale**: dice quanta CO2 il sistema ha emesso in media per kWh, non quali centrali si accendono o quali impianti si costruiscono per servire un carico nuovo di decine di MW. L'unica stima del fattore marginale per l'Italia trovata è accademica e su dati del 2018: 0,392 tCO2/MWh per l'Italia e 0,202 per la zona di mercato Nord, che comprende la Lombardia, con valori trimestrali al Nord tra 0,274 e 0,394 [D, F218]; le stime che consideravano solo le centrali fossili davano 0,5-0,65 [D, F218].[^c6-marginale] È un solo anno e misura la risposta di breve periodo del mercato del giorno prima, non quali impianti si costruiscono per servire un carico nuovo: l'effetto di un nuovo data center sulle emissioni del sistema resta **non verificato** [S].

## 6.4 Due modi di contare l'elettricità

Il GHG Protocol, standard volontario di contabilità aziendale delle emissioni, prevede per lo Scope 2 due metodi:[^c6-guida-scope2]

- **per localizzazione** (*location-based*): l'energia consumata per il fattore medio della rete in cui il sito si trova;
- **di mercato** (*market-based*): l'energia per i fattori degli strumenti contrattuali acquistati (garanzie d'origine, contratti di acquisto a lungo termine o PPA); per l'energia non coperta si usa il mix residuo [D, F151].

Il **mix residuo** è il fattore dell'energia che resta dopo aver tolto quella venduta con certificati. Per l'Italia 2025 l'associazione europea degli enti di emissione dei certificati (AIB) lo calcola in 420,2 gCO2/kWh, contro una media europea di 435 [D, F151]: più del doppio del fattore medio ISPRA sul consumato dello stesso anno (199,6, preliminare) [D, F135]. Non è una contraddizione: tolta l'energia rinnovabile già «venduta» con le garanzie d'origine, resta un mix più ricco di fossili [S].

![Figura 6.2. Fattore medio dell'energia elettrica consumata in Italia (ISPRA, 2024 e 2025 preliminare) e mix residuo dell'energia non coperta da garanzie d'origine (AIB, Italia e media europea 2025), in grammi di CO2 per kWh. Due grandezze diverse, non due stime della stessa. [D], fonti F135, F151.](../grafici/cap6_fattori.png)

[^c6-fig62]

**Lo stato delle regole.** Nel luglio 2025 il consiglio indipendente del GHG Protocol ha avviato la consultazione su una revisione dei due metodi, con criteri di abbinamento regionale e orario (quello orario obbligatorio solo per le dichiarazioni volontarie di energia pulita); il testo era atteso «entro la metà del 2026» [D, F139]. Il 6 ottobre 2026 il consiglio non ha preso una decisione formale, ha espresso un orientamento favorevole (10 su 10) al cosiddetto «Metodo 1» e ha previsto la nuova consultazione nel secondo trimestre 2027 [D, F148]. Restano aperti il ruolo del metodo di mercato negli acquisti volontari e il requisito di addizionalità, cioè che il contratto finanzi impianti che altrimenti non sarebbero costruiti [D, F148]. A dicembre 2026 il GHG Protocol non ha pubblicato un testo rivisto: la revisione riguarda la guida del 2015 [D, F253].

**La convenzione del capitolo.** La guida del 2015 chiede alle aziende che operano in mercati con strumenti contrattuali di rendicontare le emissioni indirette dell'elettricità in due modi, per localizzazione e di mercato, etichettando ciascun risultato, e di dichiarare quale metodo usano per i propri obiettivi [D, F253]. Riportiamo quindi le due grandezze separate, senza sottrarle: la loro differenza è un'attribuzione contrattuale, non una riduzione delle emissioni del sistema, che dipende dall'addizionalità (§6.9). Le fonti lette non contengono dati Scope 2 di operatori attivi in Lombardia: la scheda di AWS sull'Italia non riporta valori in nessuno dei due metodi [F141].[^c6-aws] Un gestore dichiara invece da dove viene l'energia di un sito milanese: nel 2025 il data center MILESG1 di Microsoft ha consumato 62,1 GWh, di cui 61,9 GWh dichiarati rinnovabili tramite contratti di acquisto (PPA), nessuno tramite garanzie d'origine e 8.259 kWh da impianti in sito [D, F256]: il 99,7% del totale coperto da PPA [S, C6-MILESG1-quote].[^c6-milesg1] La dichiarazione non riporta le emissioni ⟦DA CONFERMARE: A041⟧.

## 6.5 I gruppi elettrogeni di emergenza

I gruppi a gasolio entrano in funzione se manca la rete e vanno provati periodicamente. Le emissioni dipendono dalle ore di funzionamento, che nelle fonti lette sono dichiarate dai proponenti, non fissate da atti autorizzativi ⟦DA CONFERMARE: A039⟧.

**Le regole regionali.** Le linee di indirizzo del 2026 non fissano ore annue per sito né emissioni in tonnellate. Contano insieme tutti i gruppi del sito per due soglie: 150 ore l'anno per l'autorizzazione di carattere generale e 500 ore per la classificazione come impianti «di emergenza». Sotto i 50 MW termici e le 150 ore basta l'autorizzazione generale; con 150 ore o più serve l'autorizzazione unica ambientale (AUA); da 50 MW termici si va in AIA, qualunque sia il numero di ore [D, F225]. Indicano, «a livello indicativo», prove brevi di 10-20 minuti a vuoto, di solito mensili, e prove lunghe di 1-4 ore, di solito annuali; l'emergenza ha durata non determinabile [D, F225]. Per i gruppi nuovi in AUA o AIA fissano limiti di concentrazione (ossidi di azoto 190 mg/Nm³, polveri 20, al 15% di ossigeno) e chiedono sistemi di abbattimento degli NOx come l'SCR [D, F225]: sono concentrazioni nei fumi, non quantità annue.[^c6-linee-gruppi]

**Potenze.** I procedimenti di valutazione ambientale lombardi indicano i gruppi in potenza **termica**: 132 MWt a Segrate, 270 MWt a Rozzano, «superiore a 50» MWt a Bornasco [D, F026, F028, F029].[^c6-titoli-via] La potenza termica nominale è il potere calorifico del combustibile per la portata massima bruciata [D, F068]: misura il combustibile in ingresso, non l'elettricità prodotta. Nel progetto MIL03 di Microsoft a Settimo Milanese i 10 gruppi hanno circa 25,26 MW elettrici e 64 MW termici [O, F142]: il rapporto è circa 2,5 [S, C6-controlli].[^c6-mil03-bozza]

**Che cosa dichiarano i progetti:**

- **MIL03** (Microsoft, Settimo Milanese, bozza 2023): circa 37.000 litri di gasolio l'anno; prove periodiche;[^c6-mil03-prove] emergenza assunta non oltre 48 ore, senza limite annuo. Ossidi di azoto (NOx) 64,65 g/s per tutti i gruppi senza catalizzatore selettivo (SCR) e 2,03 g/s con SCR; particolato 0,40 g/s [O, F142].[^c6-mil03-tassi] CO2 non riportata.
- **ML9** (Equinix, Settimo Milanese): 16 gruppi su 35 del sito; 226 ore di manutenzione l'anno; NOx 7,25 t/anno senza SCR e 0,976 con SCR; particolato 0,004 t/anno; monossido di carbonio 0,089 t/anno; limite di 500 ore annue dichiarato dal proponente[^c6-ml9-limite] [O, F153]. Un altro documento dello stesso procedimento indica 176 ore l'anno a pieno carico per la manutenzione e, a 671 litri l'ora, 118,1 m³ di gasolio l'anno, senza le emergenze [O, F260].[^c6-ml9-ore] Con SCR gli NOx calano dell'86,5% [S, C6-controlli]. CO2 non riportata.
- **MIL04** (Microsoft, Peschiera Borromeo, 2023): 16 gruppi da 3 MW elettrici (7,5 MWt ciascuno) per le sale server, fino a 126 MWt in totale; circa 97.000 litri di gasolio l'anno con il piano di manutenzione standard, il 4% in più con olio vegetale idrotrattato (HVO) [O, F259]. CO2 non riportata.

Un dato misurato viene da un sito in esercizio a Milano: nel 2025 i gruppi elettrogeni di MILESG1 (Microsoft) hanno prodotto 151.907 kWh, lo 0,25% dell'energia del sito; ore e numero dei gruppi non sono dichiarati [D, F256; S, C6-MILESG1-quote].

**Un limite superiore per la CO2.** Servono litri, densità e fattore di emissione. Il fattore nazionale è 3,155 t CO2 per tonnellata di «gasolio riscaldamento» [D, F152];[^c6-gasolio] per la densità le fonti lette danno solo il massimo del diesel conforme alla norma europea, 845 kg/m³ [D, F261]. Con i litri dichiarati per la sola manutenzione, la CO2 dei gruppi è al più di circa 99 t l'anno per MIL03, 259 t per MIL04 e 315 t per ML9 [S, C6-gruppi-CO2-limite]. Anche il valore più alto è circa lo 0,4% delle 82.250 t del caso base del sito ipotetico [S, C6-gruppi-CO2-limite]: un ordine di grandezza, perché mette a confronto un sito reale e uno ipotetico. Restano escluse le emergenze, di durata non prevedibile, e l'HVO, il cui fattore non è nelle fonti lette.

**Inquinanti locali** (capitolo 10). Per gli NOx manca un totale lombardo con cui confrontare le 7,25 t di ML9; le cifre di stampa su Magenta (141 generatori, 2.112 ore l'anno) sono attribuite a un esponente dei comitati [O via stampa, F017].[^c6-magenta]

## 6.6 Emissioni incorporate e gas fluorurati

**Hardware.** Il preprint degli autori di Google [F143] riporta per una macchina TPU v6e, in sei anni, 692 kg CO2eq incorporati e 2.141 kg operativi con il metodo di mercato, 5.759 con quello per localizzazione [O, F143]:[^c6-google-tpu] la quota incorporata sarebbe circa il 24% o l'11% secondo il metodo [S, C6-controlli]. La costruzione del data center varrebbe meno del 5% del ciclo di vita [O, F143].[^c6-tpu-perimetro]

**Edificio e raffreddamento.** Una tesi di laurea magistrale di Harvard stima per un caso statunitense di 50 MW, senza server, circa 154 t CO2eq per MW nelle fasi di produzione dei materiali (A1-A3) con raffreddamento evaporativo e circa 62 con immersione in liquido [D, F154].[^c6-tesi-harvard] Per il sito ipotetico sarebbero circa 4.650-11.550 t CO2eq, pari a 0,05-0,14 anni delle sue emissioni elettriche per localizzazione nel caso base [S, C6-incorporate-edificio; D, F154, F135], leggendo i MW «di capacità di calcolo» della tesi come MW IT.[^c6-tesi-mw] È un ordine di grandezza, non una stima per Milano.[^c6-tesi-unita]

**Gas fluorurati.** Il Regolamento (UE) 2024/573, applicabile dall'11 marzo 2024, prevede l'eliminazione degli idrofluorocarburi (HFC) entro il 2050, con diritti di produzione dal 60% della media 2011-2013 nel 2025 al 15% entro il 2036, e regole più severe sulle perdite [D, F144]. Per i refrigeratori fissi («chiller»), la categoria che comprende quelli dei data center, dal 1° gennaio 2027 sono vietate le nuove immissioni sul mercato di apparecchi oltre 12 kW con gas fluorurati di GWP pari o superiore a 750, e di apparecchi fino a 12 kW con GWP pari o superiore a 150, salvo requisiti di sicurezza; dal 2032 i secondi non potranno più contenere gas fluorurati [D, F250].[^c6-fgas] Nessuna fonte riporta quantità di refrigeranti o perdite di data center italiani.

## 6.7 I denominatori

| Denominatore | Valore | Gas e perimetro | Fonte |
|---|---|---|---|
| Elettricità italiana, 2024 | 56,4 Mt | CO2; produzione nazionale | [D, F135] |
| Gas serra della Lombardia, 2023 | 60,5 Mt (57,3 con LULUCF) | CO2eq, escluso uso del suolo (LULUCF) | [D, F145] |
| Gas serra dell'Italia, 2024 | 363,5 Mt (299,4 con LULUCF) | CO2eq, escluso uso del suolo (LULUCF)[^c6-tab-italia] | [D, F252] |
| Consumo elettrico lombardo, 2023 | 63.123,9 GWh | energia elettrica[^c6-tab-consumo] | [D, F223] |

Il totale lombardo viene da un rapporto regionale su dati ARPA;[^c6-inemar] il totale italiano dall'inventario nazionale ISPRA, 363.490 kt CO2eq nel 2024 senza LULUCF [D, F252]. Il consumo lombardo è il dato Terna per categoria di utilizzazione [D, F223]. Dal criterio con cui l'inventario lombardo attribuisce le emissioni elettriche, al luogo di produzione o di consumo, dipende quanto dell'elettricità di un data center lombardo entri nel denominatore regionale. Il totale lombardo le attribuisce al consumo: una voce «emissioni indirette - energia elettrica», 14,4 Mt CO2eq nel 2023 su 60,5, accanto a un settore industriale limitato agli impianti fuori dal sistema europeo ETS [D, F145]. L'elettricità consumata da un data center lombardo entra quindi nel denominatore regionale.[^c6-attribuzione]

**Obiettivi.** Il programma regionale PREAC fissa al 2030 una riduzione del 43,8% rispetto alle 86,5 Mt CO2eq del 2005 [D, F145]. Nel 2023 la riduzione era circa del 30%; l'obiettivo corrisponde a circa 48,6 Mt, la distanza da colmare a circa 11,9 Mt [S, C6-PREAC; D, F145].[^c6-preac] Per l'Italia il dossier della Camera riporta per il PNIEC 2024 un obiettivo del 63,4% di consumi elettrici coperti da rinnovabili al 2030 [D, F138];[^c6-pniec] nel Piano la quota è calcolata con le regole europee, con produzione idroelettrica ed eolica normalizzate, sul consumo interno lordo di elettricità (227,8 TWh su 359,3 al 2030), e nel 2022 valeva il 37,1% [D, F251]. Per questo non la confrontiamo con il 49,9% del 2024, che è una quota della produzione [F135].[^c6-pniec-metodo]

## 6.8 Scenari di emissione [S]

**Impostazione.** Lo scenario riprende il sito ipotetico del capitolo 3: carico IT 50-75-140 MW, utilizzo 30-50-100%, PUE (rapporto tra energia totale del sito ed energia dei server) 1,10-1,30-1,54 [S; D, F002, F012, F019; D via fonte secondaria, F005]. Non è un progetto reale. Riportiamo anche i 75 MW letti come prelievo.[^c6-carico]

> CO2 per localizzazione (t/anno) = energia (GWh/anno) × fattore sul consumato (gCO2/kWh)

con fattore 192,6 (2024) e 199,6 (2025 preliminare) gCO2/kWh [D, F135]. Un GWh per un grammo per kWh fa una tonnellata.

| Scenario [S] | Energia | CO2 per localizzazione | Quota dell'elettricità italiana 2024 | Rapporto con i gas serra lombardi 2023 |
|---|---|---|---|---|
| Minimo | 145 GWh | 27.800-28.900 t | 0,05% | 0,05% |
| Base | 427 GWh | 82.200-85.200 t | 0,15% | 0,14% |
| Base, 75 MW letti come prelievo | 328,5 GWh | 63.300-65.600 t | 0,11-0,12% | 0,10-0,11% |
| Massimo | 1.889 GWh | 363.800-377.000 t | 0,65-0,67% | 0,60-0,62% |

Valori arrotondati [S, C6-energia, C6-localizzazione, C6-quote; D, F135, F145]. Minimo e massimo combinano tutti gli estremi: casi limite senza probabilità. L'ultima colonna è un'approssimazione.[^c6-col-lombardia] Rispetto al totale nazionale di gas serra del 2024 (363.490 kt CO2eq) il caso base vale lo 0,023%, il massimo lo 0,10% [S, C6-quote; D, F252].[^c6-quota-italia]

**Sensibilità.** Variando un parametro per volta rispetto al caso base, con i due fattori, l'utilizzo porta le emissioni tra circa 49.000 e 170.000 t, il carico IT tra 55.000 e 159.000 t, il PUE tra 70.000 e 101.000 t [S, C6-sensibilita; D, F135]. Come per l'energia nel capitolo 3, dimensione e utilizzo dell'impianto contano più dell'efficienza degli ausiliari; il passaggio dal fattore 2024 al 2025 sposta il risultato del 3,6% [S; D, F135].

**Altri confronti.**

- Il caso base equivale a circa lo 0,7% della distanza tra le emissioni lombarde del 2023 e l'obiettivo PREAC 2030 [S, C6-PREAC; D, F145, F135]: un ordine di grandezza.[^c6-preac-quota]
- In energia, il caso base è lo 0,68% del consumo elettrico lombardo del 2023 (0,23-2,99% nell'intervallo) [S, C6-energia-Lombardia; D, F223].
- La previsione di Terna di 11 TWh di consumo dei data center italiani al 2030 [D, proiezione della fonte, F003],[^c6-previsione-terna] con il fattore 2024-2025 invariato, darebbe circa 2,1-2,2 Mt di CO2: il 3,8-3,9% delle emissioni dell'elettricità italiana del 2024, pari a circa 26 siti come il caso base [S, C6-Terna-2030; D, proiezione della fonte, F003; D, F135]. È un ordine di grandezza.[^c6-fattore-2030]

![Figura 6.3. Emissioni elettriche per localizzazione del sito ipotetico e dei consumi dei data center previsti da Terna al 2030, in percentuale delle emissioni dell'elettricità italiana 2024 (56,4 Mt CO2). Intervalli tra fattore 2024 e 2025 preliminare; minimo e massimo sono casi limite senza probabilità. [S] (C6-quote, C6-Terna-2030) su dati [D] (F135) e previsione del gestore [D, proiezione della fonte] (F003).](../grafici/cap6_quote.png)

[^c6-fig63]

**La grandezza di mercato, a parte.** Se il gestore non acquistasse garanzie d'origine né contratti, nel conto di mercato tutta l'energia prenderebbe il mix residuo: circa 179.000 t nel caso base, 61.000-794.000 t nell'intervallo [S, C6-mercato-quota-non-coperta; D, F151]. Come ipotesi di scenario [S] usiamo una copertura del 60% dell'energia con garanzie d'origine o autoproduzione rinnovabile: è la soglia minima che compare nelle modifiche regionali del 30 novembre 2026 [D via stampa, F021] ⟦DA CONFERMARE: A005⟧.[^c6-soglia-60] Con questa ipotesi il restante 40% varrebbe circa 72.000 t nel caso base [S, C6-mercato-quota-non-coperta; D, F151], più la quota attribuita all'energia coperta, che dipende dallo strumento e non calcoliamo.[^c6-fattore-coperta] Queste cifre non vanno confrontate con la colonna per localizzazione come se la differenza fosse CO2 evitata: sono due modi di attribuire le stesse emissioni di sistema.[^c6-mix-anno]

## 6.9 Le tesi a confronto

Per ogni tema, prima la versione più solida di ciascuna tesi (ricostruzione nostra, frasi [O] attribuite), poi la valutazione. Nessun operatore attivo in Lombardia ha una posizione o un dato schedato sul tema; per i comitati dipendiamo dalla stampa ⟦DA CONFERMARE: A011⟧.

### Certificati e PPA: riducono le emissioni?

**La tesi favorevole, nella formulazione più solida.** Secondo alcuni partecipanti alla consultazione, il metodo di mercato attribuisce in modo tracciabile gli attributi ambientali dell'energia e permette di segnalare una domanda di energia pulita indipendente dai flussi fisici [O, F148]. I contratti di lungo periodo con impianti nuovi possono far costruire capacità che altrimenti non ci sarebbe: per gli Stati Uniti un policy paper stima che i PPA aziendali possano sostenere 55-85 GW di nuova capacità eolica e solare nel 2021-2030 [O, F150], attribuendo ai PPA l'addizionalità per ipotesi.[^c6-ppa-scala] Anche la revisione di studi modellistici citata sotto trova che i PPA con impianti nuovi e locali, abbinati su base oraria, riducono in modo significativo le emissioni di sistema [D, F149].[^c6-f149-modelli]

**La tesi critica, nella formulazione più solida.** La stessa revisione di otto studi, pubblicata su rivista con revisione paritaria, conclude che con le politiche recenti l'acquisto di certificati con abbinamento annuale non produce riduzioni significative rispetto a un mondo senza quel mercato, perché gli investimenti vanno alle risorse più economiche, che sarebbero state realizzate comunque [D, F149]. Una metanalisi conclude che senza requisiti di addizionalità anche l'abbinamento orario al 90-100% ha effetti minimi o nulli, e osserva che la revisione dello Scope 2 non prevede l'obbligo di nuova costruzione [O, F140]. Nella consultazione alcuni partecipanti temono che le modifiche riducano la distinzione tra i due metodi [O, F148].

**Valutazione** [S]. Le due tesi coincidono su un punto: l'effetto dipende dalla costruzione di impianti nuovi, che le fonti favorevoli presuppongono [F150] e quelle critiche riconoscono [F149]. Il disaccordo è su quanto spesso i contratti reali soddisfino questa condizione, e nessuna fonte letta lo misura. Il paper favorevole è redatto da studenti, non revisionato, con dati fino al 2020, e assume l'addizionalità senza verificarla; tra i sostenitori del centro c'è un acquirente di PPA citato nel testo [F150]. Il risultato della revisione critica dipende dalla politica modellata [F149];[^c6-f149-sintesi] la metanalisi non è revisionata, è ospitata da un fornitore di dati sulle emissioni di rete e dichiara sostenitori del settore tecnologico [F140]. Nessuna fonte riguarda l'Italia o le garanzie d'origine italiane ⟦DA CONFERMARE: A041⟧. Una dichiarazione di «energia rinnovabile al 100%» non basta quindi a dire se le emissioni del sistema siano diminuite: servono tipo di strumento, età e localizzazione degli impianti, abbinamento temporale.

### Gruppi diesel o alternative

**La tesi critica, nella formulazione più solida.** Legambiente Lombardia chiede che gli allacciamenti dei data center siano accompagnati da fotovoltaico e accumulo, senza gruppi diesel di continuità [O, F113]. Comitati tra Milano e Pavia chiedono studi di ricaduta degli inquinanti su almeno 10 km, l'inclusione del PM2.5 e la valutazione dell'effetto cumulo dei progetti [O via stampa, F017]. A sostegno: i titoli di tre procedimenti lombardi indicano in tutto più di 452 MW termici di gruppi [S; D, F026, F028, F029];[^c6-somma-452] il solo sito di ML9 conta 35 gruppi [O, F153].

**La tesi dei proponenti, nella formulazione più solida.** I gruppi funzionano solo per prove programmate e in emergenza; le ore di manutenzione dichiarate sono limitate (226 l'anno per ML9), c'è un limite annuo (500 ore per ML9) e i catalizzatori SCR riducono gli NOx di circa l'86% [O, F153; S, C6-controlli]; MIL03 prevede come combustibile alternativo al gasolio anche l'HVO, un olio vegetale idrotrattato [O, F142].[^c6-hvo]

**Valutazione** [S]. Le due posizioni non si possono confrontare in quantità: le ore sono dichiarate dai proponenti e non fissate da atti letti, i due documenti non coincidono (226 ore di manutenzione contro un limite di 500; prove incoerenti in MIL03), e la CO2 non è riportata né calcolabile ⟦DA CONFERMARE: A039⟧. Per questo non li confrontiamo con le emissioni elettriche. Nessuna fonte letta valuta se fotovoltaico e accumulo possano sostituire i gruppi in un sito di decine di MW, né a quale costo.

### Quanto pesa un data center sul bilancio climatico

**La tesi del peso contenuto, nella formulazione più solida.** Un singolo grande sito vale, nel caso base, circa lo 0,15% delle emissioni dell'elettricità italiana [S, C6-quote; D, F135], e nel 2024 circa metà della produzione elettrica italiana era rinnovabile (49,9%) [D, F135]. Le emissioni incorporate dell'edificio pesano poco sul ciclo di vita: la costruzione del data center varrebbe meno del 5% per le TPU di Google [O, F143],[^c6-google-ciclo] le fasi A1-A3 circa lo 0,6-0,7% su 60 anni nella tesi di Harvard [S, C6-incorporate-edificio; D, F154].

**La tesi del peso rilevante, nella formulazione più solida.** Non si tratta di un solo sito: la previsione di Terna al 2030 corrisponderebbe, a fattore costante, al 3,8-3,9% delle emissioni attuali dell'elettricità italiana [S, C6-Terna-2030; D, proiezione della fonte, F003; D, F135]. La Lombardia deve ancora ridurre di circa 11,9 Mt CO2eq per l'obiettivo 2030 [S, C6-PREAC; D, F145], e un nuovo carico può rallentare la riduzione delle emissioni del sistema se la nuova produzione rinnovabile va in parte a coprirlo invece di sostituire le fonti fossili.[^c6-carico-qualitativo]

**Valutazione** [S]. Come per l'energia nel capitolo 3, entrambe sono corrette sui propri denominatori: un sito è piccolo rispetto al sistema, l'insieme previsto da Terna non lo è. Il punto più forte della seconda tesi, l'effetto del nuovo carico sulla decarbonizzazione, è proprio quello che il fattore medio non misura e che nessuna fonte letta quantifica. Il punto più forte della prima, la quota rinnovabile già raggiunta, non dice come evolverà il fattore: tra il 2024 e il 2025 è passato da 192,6 a 199,6 gCO2/kWh (+3,6%, 2025 preliminare) [D, F135], una sola variazione annua che non indica una tendenza;[^c6-serie-ispra] la traiettoria al 2030 dipende dal PNIEC, il cui obiettivo usa un metodo diverso dalla quota di produzione dei dati ISPRA [F251].

## 6.10 Che cosa non si sa

- **Effetto marginale** di un nuovo carico sul sistema elettrico italiano: una sola stima accademica, per zona di mercato e su dati del 2018 [F218]. È, a nostro giudizio, l'incertezza che pesa di più sulla lettura degli scenari.
- **Consumi di progetti lombardi**: nessuno dichiarato tra le fonti lette; gli scenari usano un sito ipotetico.
- **Denominatori**: inventario INEMAR non letto direttamente e fattore con cui il totale lombardo converte i consumi elettrici in emissioni (non indicato nella fonte); consumo lombardo dopo il 2023 (l'ultimo anno letto su fonte primaria è il 2023 [F223]).
- **Gruppi elettrogeni**: ore autorizzate ed effettive, t/anno per sito, densità e fattore vigente del gasolio (A039).
- **Conto di mercato**: esito della revisione Scope 2, ancora senza testo rivisto a dicembre 2026 [F253]; dati di operatori in Lombardia ed efficacia delle garanzie d'origine italiane (A041); testo delle modifiche regionali (A005).
- **Altre emissioni**: controlli delle perdite dei refrigeranti (non verificati); incorporate di server generici, GPU ed edifici italiani, con dati verificati da terzi.
- **Posizioni**: documenti diretti dei comitati (A011); nessuna posizione di operatori.

## 6.11 In breve

- I fattori ISPRA misurano la sola CO2 e sono medi, non marginali [D, F135].
- Sito ipotetico del capitolo 3: circa 82.000-85.000 t CO2/anno per localizzazione nel caso base (28.000-377.000 nell'intervallo), lo 0,15% delle emissioni dell'elettricità italiana 2024 [S, C6-localizzazione, C6-quote; D, F135]. I consumi previsti da Terna per tutti i data center al 2030 varrebbero, a fattore costante, il 3,8-3,9% [S, C6-Terna-2030; D, proiezione della fonte, F003; D, F135].
- Il conto di mercato è un'altra grandezza: al mix residuo, senza strumenti contrattuali, il caso base vale circa 179.000 t [S, C6-mercato-quota-non-coperta; D, F151]; la differenza tra i due conti non è CO2 evitata.
- Sui certificati, la revisione letta trova effetti non significativi per quelli ad abbinamento annuale e riduzioni con contratti per impianti nuovi abbinati su base oraria [F149]; l'efficacia dipende dall'addizionalità, che nessuna fonte misura e nessuna studia per l'Italia [F140, F150].
- Per la CO2 dei gruppi elettrogeni c'è solo un limite superiore per la manutenzione, senza le emergenze [S, C6-gruppi-CO2-limite]; le cifre sugli NOx sono dichiarazioni dei proponenti [O, F142, F153].

[^c6-letture]: Quasi tutte le schede vengono da letture parziali delle fonti.
[^c6-ghg-scope]: Il testo del GHG Protocol sugli ambiti (*scope*) non è stato letto: lo schema in tre gruppi è una nostra ricostruzione.
[^c6-google-quote]: Sono dati di prima parte: autori di Google li dichiarano sui propri acceleratori, in un preprint, e non sono verificati da terzi. Per questo l'etichetta è [O] e non [D]. Le quote si riferiscono alla flotta di TPU; la quota incorporata del §6.6 (circa 24%) riguarda invece una singola macchina TPU v6e: i perimetri sono diversi e le cifre non si confrontano direttamente.
[^c6-aib-gas]: Il perimetro dei gas del mix residuo non è verificato sul metodo AIB: è possibile che non coincida con quello dei fattori ISPRA.
[^c6-ispra-lettura]: Circa il 60% del rapporto ISPRA, con metodologie e serie storiche, non è stato letto [F135].
[^c6-guida-scope2]: La descrizione dei due metodi è nostra: la guida del GHG Protocol sullo Scope 2 non è stata letta.
[^c6-aws]: Il risultato vale per la lettura fatta della scheda: il documento letto non contiene la tabella Scope 2 attesa, che potrebbe trovarsi in un altro documento AWS non letto [F141].
[^c6-titoli-via]: Le potenze sono lette solo nei titoli dei procedimenti. Per Bornasco «superiore a 50» è una soglia indicata nel titolo, non un valore; per Rozzano non è chiaro se i 270 MWt siano il totale dei gruppi o quelli dell'ampliamento.
[^c6-mil03-bozza]: Il documento è una bozza del proponente, del 2023, con potenze termiche in parte incoerenti; la versione definitiva non è stata letta.
[^c6-mil03-prove]: La bozza descrive le prove in due modi non coerenti: trimestrali da 60 minuti più una annuale da 90, oppure 5 ore annue per generatore [O, F142].
[^c6-mil03-tassi]: I valori in g/s sono tassi istantanei di emissione, non quantità annue: non si confrontano con le t/anno di ML9.
[^c6-ml9-limite]: Il limite è dichiarato dal proponente; coincide con la soglia di 500 ore che le linee di indirizzo regionali usano per classificare i gruppi come impianti di emergenza [D, F225]. Un atto autorizzativo del sito con questo limite non è stato letto.
[^c6-gasolio]: Il fattore usa coefficienti 2013-2015; non è verificato che valga per il gasolio dei gruppi elettrogeni. La densità massima viene dalla direttiva europea sulla qualità dei combustibili, letta in una copia non ufficiale [F261]: usarla dà un limite superiore, non una stima centrale. I litri sono dichiarazioni dei proponenti [O, F142, F259, F260].
[^c6-magenta]: Le cifre non sono verificate su altre fonti.
[^c6-google-tpu]: Dati di prima parte dichiarati da Google, non verificati da terzi: per questo l'etichetta è [O]. La quota incorporata (24% o 11%) è un nostro calcolo [S] su queste cifre dichiarate.
[^c6-tpu-perimetro]: Il perimetro dello studio esclude rack, rete e ausiliari; i dati non sono estendibili a GPU o server generici. La quota incorporata riguarda una singola macchina, mentre le quote operative del §6.2 (circa 90% e 70%) si riferiscono alla flotta di TPU: i perimetri sono diversi.
[^c6-tesi-harvard]: La tesi non è revisionata.
[^c6-tesi-mw]: La lettura dei MW come MW IT è un'ipotesi nostra. Se fossero MW dell'intero sito, con i PUE della tesi (1,04-1,09), le cifre salirebbero del 4-9% [S].
[^c6-tesi-unita]: Il confronto mette insieme CO2eq (tesi) e CO2 (emissioni elettriche); unità e perimetro della tesi sono in parte incoerenti.
[^c6-fgas]: Sintesi della Commissione europea dei divieti dell'allegato IV, pagina aggiornata a luglio 2026 [F250]; il testo del regolamento su EUR-Lex non è stato leggibile. I divieti riguardano gli apparecchi nuovi, non quelli già installati. La pagina non nomina i data center; le soglie per i controlli delle perdite non sono state verificate.
[^c6-tab-italia]: Totale con CO2 indiretta, potenziali di riscaldamento a 100 anni del quinto rapporto IPCC [D, F252]. Il comunicato ISPRA riportava la cifra arrotondata «poco più di 360» Mt [D, F146].
[^c6-tab-consumo]: Consumo per categoria di utilizzazione di Terna, nella tavola riprodotta dall'Annuario statistico della Valle d'Aosta [F223]; conferma la cifra riferita dalla stampa [F147]. Non comprende le perdite di rete e non è la domanda nazionale di 312 TWh [F003]: sullo stesso perimetro l'Italia vale 287.372,0 GWh nel 2023 [F223]. Il dato per Milano non è disponibile.
[^c6-inemar]: L'inventario INEMAR non è stato letto: i valori sono quelli della tabella 1 del report di monitoraggio PREAC [F145].
[^c6-attribuzione]: Il report non indica il fattore di emissione applicato ai consumi elettrici né come tratti le emissioni dirette delle centrali lombarde soggette a ETS [F145]. La Lombardia produce parte dell'elettricità che consuma: 34.458 GWh termoelettrici nella stessa fonte di stampa, con anno non esplicito [D via stampa, F147].
[^c6-preac]: Il calcolo è un'approssimazione: il totale lombardo è letto nel report di monitoraggio, non nell'inventario INEMAR, e non dichiara il fattore con cui converte i consumi elettrici in emissioni indirette [F145].
[^c6-pniec]: Cifra riportata dal dossier della Camera [F138] e confermata sul testo del Piano [F251].
[^c6-pniec-metodo]: Il dato ISPRA del 40,7% sul consumo finale lordo [F135] è più vicino al metodo del Piano, ma non è verificato che usi la normalizzazione di idroelettrico ed eolico; la traiettoria intermedia del Piano non è un dato osservato.
[^c6-carico]: Il carico deriva da potenze di prelievo richieste alla rete lette come potenza IT: l'estremo alto è quindi sovrastimato.
[^c6-col-lombardia]: L'ultima colonna rapporta t di CO2 (scenari) a un totale in CO2eq (gas serra lombardi), con anni diversi: 2024-2025 per il fattore, 2023 per il denominatore. Il totale lombardo conta l'elettricità consumata in regione (emissioni indirette) e l'industria solo fuori dall'ETS [D, F145]; il fattore usato per l'elettricità non è indicato, e può differire dal fattore ISPRA degli scenari.
[^c6-quota-italia]: Anche questo è un rapporto tra CO2 e CO2eq. L'inventario nazionale segue le categorie IPCC, in cui la produzione di elettricità sta tra le industrie energetiche (categoria 1.A.1) [D, F252]: il confronto dice quanto pesa il sito sul totale del Paese, non in quale settore dell'inventario cadono le sue emissioni.
[^c6-preac-quota]: Il rapporto mette insieme CO2 (caso base) e CO2eq (obiettivo PREAC); il totale lombardo conta l'elettricità ai consumi con un fattore non dichiarato [F145].
[^c6-fattore-2030]: Il fattore al 2030 non è noto e le fonti lette non lo stimano: il calcolo lo tiene invariato.
[^c6-soglia-60]: L'ipotesi del 60% si basa su un solo articolo di stampa, di una testata minore [F021]; il testo approvato dal Consiglio regionale non è stato letto.
[^c6-fattore-coperta]: Il fattore da attribuire all'energia coperta non è nelle schede lette.
[^c6-mix-anno]: Il mix residuo usato è del 2025; quello degli anni di esercizio non è noto.
[^c6-ppa-scala]: Per la scala del mercato, una metanalisi riporta acquisti mondiali di PPA nel 2024 per «oltre 270 TWh» [O, F140]. Manca un denominatore con fonte (per esempio la domanda elettrica mondiale), «oltre» non ha una base esplicita e la cifra viene da un documento non revisionato: per questo resta fuori dal testo.
[^c6-f149-sintesi]: La revisione è stata letta solo nella sintesi.
[^c6-f149-modelli]: Sono risultati di modelli, non misure; vale anche per la conclusione della stessa revisione riportata nella tesi critica.
[^c6-somma-452]: La somma è 132 + 270 + «superiore a 50» MWt: potenza termica del combustibile in ingresso, non elettrica. Per Bornasco «superiore a 50» è una soglia nel titolo, non un valore; per Rozzano non è chiaro se i 270 MWt siano il totale o l'ampliamento. Nessun totale regionale con fonte permette un confronto.
[^c6-hvo]: Il fattore di emissione dell'HVO non è nelle fonti lette.
[^c6-google-ciclo]: Dati di prima parte dichiarati da Google, non verificati da terzi: per questo l'etichetta è [O].
[^c6-carico-qualitativo]: L'argomento è qualitativo e la formulazione è una nostra ricostruzione: le fonti lette non lo quantificano.
[^c6-serie-ispra]: La serie storica del rapporto ISPRA non è stata letta.
[^c6-fig61]: La matrice riassume ciò che contengono le fonti lette, non ciò che esiste: «nessuna quantità» vuol dire non trovata. CO2 e CO2eq non sono sommabili tra le righe. Per il conto di mercato si calcola solo la quota non coperta da strumenti contrattuali, al mix residuo.
[^c6-fig62]: Il fattore medio attribuisce al consumatore la media del sistema; il mix residuo vale solo per l'energia senza certificati nel conto di mercato. La distanza tra i punti non è una riduzione di emissioni. Il perimetro dei gas AIB non è verificato; nessuno dei due è un fattore marginale (§6.3).
[^c6-fig63]: Fattore medio, non marginale; il fattore al 2030 non è noto e nel calcolo resta invariato. Il denominatore esclude le importazioni, mentre il fattore sul consumato le include. Il carico del massimo deriva da potenze di prelievo lette come IT ed è sovrastimato.
[^c6-previsione-terna]: È una previsione del gestore della rete pubblicata nel Piano di sviluppo 2025, con dati a marzo 2025: verificata come previsione, non come misura [F003].
[^c6-marginale]: Letto il manoscritto accettato, non la versione pubblicata su Environmental and Resource Economics (2022) [F218]. In tCO2/MWh, che equivalgono a kgCO2/kWh: 0,392 tCO2/MWh sono 392 gCO2/kWh, da confrontare con i 192,6 gCO2/kWh del fattore medio dei consumi 2024 [F135], che però è di un altro anno e misura un'altra cosa.
[^c6-linee-gruppi]: Testo letto nella copia del Bollettino ufficiale riprodotta dall'associazione dei costruttori [F103]. Per i gruppi esistenti restano i limiti delle autorizzazioni precedenti [D, F225].
[^c6-milesg1]: Dati autodichiarati nella comunicazione prevista dalla direttiva europea sull'efficienza energetica; il sito è a Milano secondo il codice territoriale [F257]. Che l'energia sia attribuita a contratti di acquisto dice come il gestore la conterebbe con il metodo di mercato, non da quali impianti provenga fisicamente né se quegli impianti siano addizionali (§6.9). Nello stesso anno i gruppi elettrogeni del sito hanno prodotto 151.907 kWh, lo 0,25% dell'energia totale [D, F256; S, C6-MILESG1-quote].
[^c6-ml9-ore]: Le 176 ore della tabella del proponente si confrontano con le 226 ore di manutenzione di F153, che includono le prove sugli UPS; le due cifre non sono state riconciliate. Il calcolo del gasolio moltiplica il consumo orario di un generatore per le ore totali delle prove in sequenza [O, F260].
