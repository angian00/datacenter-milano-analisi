# Capitolo 6: confronto tra fonti (blocco C6.2, 2026-12-04)

Base: solo schede (F017, F026, F028, F029, F068, F113, F135-F154), quasi tutte letture parziali. Etichette: **[D]** dato su fonte, **[S]** calcolo proprio, **[O]** posizione di un attore.

**ID.** Un disallineamento tra registro e schede (F148-F154), rilevato durante il confronto, è stato corretto nello stesso blocco: registro e schede ora coincidono.

## 1. Cosa risulta per domanda

**Q1. Quali emissioni.** Schema di lavoro [S]: dirette (combustione dei gruppi elettrogeni, perdite di refrigeranti), elettriche, incorporate (hardware, edificio). Il testo del GHG Protocol che definisce gli ambiti non è schedato. Scope 2: la revisione è ancora aperta; il 6/10/2026 nessuna decisione formale, orientamento favorevole al "Metodo 1", consultazione pubblica prevista nel secondo trimestre 2027 [D] [F148]. Rispetto al calendario del 2025 (testo dei requisiti "anticipated by mid-2026") [F139], i tempi sono slittati. Copertura: **parziale** ⟦DA CONFERMARE: A040⟧.

**Q2. Fattore del kWh italiano.** 192,6 gCO2/kWh sul consumato nel 2024, 199,6 nel 2025 (preliminare); 209,4 e 213,8 sulla produzione lorda; 215,6 e 220,1 sulla netta [D] [F135]. Solo CO2. Nessun fattore marginale. Copertura: **buona** per il fattore medio.

**Q3. Location-based, market-based, certificati, PPA.** Residual mix Italia 2025: 420,2 gCO2/kWh (Tabella 2, AIB) [D] [F151]. Due letture accademiche con conclusioni diverse e un'analisi di parte (§ 2). Nessun dato Scope 2 di operatori attivi in Lombardia (F141 non ne contiene). Copertura: **parziale** (prima scarsa) ⟦DA CONFERMARE: A041⟧.

**Q4. Gruppi di emergenza.**
- MIL03 (Microsoft, Settimo Milanese, bozza 2023): 10 gruppi, circa 25,26 MWe, 64 MWt; circa 37.000 litri di gasolio l'anno; NOx 64,65 g/s senza SCR e 2,03 g/s con SCR; PM 0,40 g/s; nessuna CO2, nessuna t/anno [O, dichiarazione del proponente] [F142].
- ML9 (Equinix, Settimo Milanese): 16 gruppi su 35 del sito; 226 h di manutenzione; NOx 7,25 t/anno senza SCR, 0,976 con SCR; PM 0,004 t/anno; CO 0,089 t/anno; nessuna CO2; limite di 500 h/anno dichiarato dal proponente, non autorizzato [O, dichiarazione del proponente] [F153].
- Segrate 132 MWt, Rozzano 270 MWt, Bornasco oltre 50 MWt: solo titoli di procedimento, potenza termica [D] [F026, F028, F029]; definizione di MWt in F068.
- Fattore del gasolio: 73,578 tCO2/TJ, 3,155 tCO2/t (voce "gasolio riscaldamento", media 2013-2015) [D] [F152]. Densità non disponibile.
- Copertura: **parziale** (prima scarsa) ⟦DA CONFERMARE: A039⟧.

**Q5. Incorporate e gas fluorurati.** TPU Google: incorporate circa 30% del ciclo di vita con market-based, circa 10% con location-based; costruzione del data center sotto il 5% [O, dati di prima parte dichiarati da Google, preprint non revisionato; etichetta rivista in C6.4] [F143]. Tesi Harvard, edificio e raffreddamento senza server, 50 MW: A1-A3 circa 154 tCO2e/MW (evaporativo) e 62 (immersione), [D, tesi non revisionata] [F154]; circa 0,6-0,7% del ciclo di vita a 60 anni [S, calcolo della scheda, non dell'autore]. Reg. 2024/573: azzeramento degli HFC entro il 2050, diritti di produzione dal 60% al 15% entro il 2036 [D] [F144]; obblighi per i refrigeratori non verificati. Copertura: **scarsa** ⟦DA CONFERMARE: A042⟧.

**Q6. Denominatori.**
- Lombardia 2023: 60,5 Mt CO2eq senza LULUCF, 57,3 con LULUCF; obiettivo PREAC -43,8% rispetto al 2005 (86,5 Mt) [D] [F145].
- Italia 2024: "poco più di 360" Mt CO2eq, perimetro non indicato [D, approssimato] [F146].
- Settore elettrico italiano 2024: 67,8 Mt CO2, di cui 56,4 per l'elettricità e 11,5 per il calore [D] [F135].
- Consumo elettrico: Lombardia 2023 63.123,9 GWh [D via stampa] [F147]; Italia 2025 311,3 TWh [D via stampa] [F137].
- Obiettivo PNIEC 2030: 63,4% di FER nei consumi elettrici [D, fonte secondaria] [F138].
- Copertura: **parziale** ⟦DA CONFERMARE: A038⟧.

**Q7. Posizioni.** Legambiente Lombardia: allacciamenti con fotovoltaico e accumulo, senza gruppi diesel [O] [F113]. Comitati: ricaduta degli inquinanti su 10 km, PM2.5, effetto cumulo [O via stampa] [F017]. Consultazione Scope 2: posizioni divergenti [O] [F148]. Operatori: nessuna posizione né dato schedato. Copertura: **squilibrata**.

## 2. PPA, certificati e market-based

**Versione migliore della tesi favorevole.** Il metodo market-based attribuisce legalmente gli attributi ambientali e segnala una domanda indipendente dai flussi fisici [O, partecipanti alla consultazione] [F148]. I PPA aziendali possono abilitare nuova capacità: negli USA 55-85 GW eolici e solari al 2030 in uno scenario modellistico [S degli autori] [F150]. Nel 2024 gli acquisti di PPA hanno superato 270 TWh a livello globale [D come riportato] [F140]. Anche la revisione critica riconosce che PPA con impianti nuovi, locali e abbinamento orario riducono in modo significativo le emissioni di sistema [D, risultato di modelli] [F149].

**Versione migliore della tesi critica.** Con le politiche recenti, l'acquisto di certificati con abbinamento annuale non produce riduzioni significative rispetto al controfattuale, perché finanzia progetti che si sarebbero realizzati comunque [D, risultato di modelli] [F149]. Senza addizionalità anche l'abbinamento orario al 90-100% ha effetti minimi o nulli [O] [F140]; la revisione Scope 2 non prevede il requisito di nuova costruzione [O] [F140]. Alcuni partecipanti temono che le modifiche riducano la distinzione tra i due metodi [O] [F148].

**Limiti della tesi favorevole.** F150 è un policy paper redatto da studenti, non revisionato, USA, dati fino al 2020; l'addizionalità è un'ipotesi, non una verifica; tra i sostenitori del centro c'è un acquirente di PPA citato nel testo [F150].

**Limiti della tesi critica.** F149 è una revisione di modelli, letta solo nella sintesi; il risultato dipende dalla politica modellata e l'area geografica non è indicata. F140 non è revisionata, è ospitata da un fornitore di dati sulle emissioni della rete e dichiara sostenitori del settore tecnologico.

**Valutazione.** Le due tesi convergono più di quanto appaia: entrambe le letture accademiche indicano che il certificato annuale da solo ha effetti modesti e che l'effetto dipende dalla nuova costruzione [F149, F140, F150]. Nessuna fonte riguarda l'Italia o le garanzie d'origine italiane. La convenzione delle due grandezze separate resta valida ⟦DA CONFERMARE: A040⟧.

## 3. Compatibilità tra grandezze

1. **CO2 e CO2eq.** CO2: F135, F151, F152. CO2eq: F143, F145, F146, F154. Un rapporto CO2 su CO2eq (elettricità su totale) è ammissibile solo come approssimazione dichiarata: il numeratore esclude CH4 e N2O.
2. **Fattori elettrici diversi.** Consumato 192,6 (2024); produzione lorda 209,4; netta 215,6 [F135]; residual mix 420,2, mix dei fornitori 276,57, mix di produzione AIB 225,04 (2025) [F151]; Google 366 gCO2e/kWh location-based, flotta globale 2023 [F143]. Il mix di produzione AIB (225,04) e il fattore ISPRA sulla produzione 2025 (213,8) hanno metodi diversi: non riconciliarli. Il residual mix vale solo per l'energia non coperta da garanzie d'origine.
3. **Anni.** Lombardia 2023 [F145, F147]; Italia 2024 [F135, F146] e 2025 [F137, F151]; fattore del gasolio 2013-2015 [F152]; MIL03 2023 [F142]. Ogni rapporto deve dichiarare l'anno di numeratore e denominatore.
4. **Perimetri.** Il settore elettrico ISPRA include 11,5 Mt di calore: per l'elettricità usare 56,4 Mt [F135]. Lombardia con e senza LULUCF [F145]; Italia perimetro ignoto [F146]. F143 esclude rack e rete; F154 esclude i server. ML9 copre 16 gruppi su 35 [F153].
5. **Potenze.** MWt (combustibile in ingresso, F068) contro MWe: in MIL03 64/25,26 ≈ 2,5 [S], coerente con un rendimento elettrico intorno al 40% ma su un testo con potenze incoerenti [F142]. I MWt di Segrate, Rozzano e Bornasco non sono potenze elettriche né IT.
6. **Quote FER.** 49,9% della produzione nel 2024 e 40,7% normalizzato sul consumo finale lordo [F135] contro 63,4% al 2030 [F138]: confrontabili solo se il 63,4% usa lo stesso metodo, non verificato ⟦DA CONFERMARE: A043⟧.

## 4. Calcoli [S] possibili e impossibili

**Possibili:**
- **Emissioni elettriche per localizzazione:** E = carico_IT × fu × 8.760 × PUE × FE. Parametri del capitolo 3 (`scenari/pilota_energia.json`) e FE 192,6-199,6 gCO2/kWh [F135]. Controllo: 144,5-1.888,7 GWh/anno, base 427,1, quindi circa 28-377 kt CO2/anno, base circa 82 kt [S]. Il carico del pilota deriva da potenze di prelievo usate come IT (nota del capitolo 3): l'estremo alto è sovrastimato.
- **Valore di mercato senza certificati:** stesso E con 420,2 gCO2/kWh [F151], solo come estremo; con copertura totale il valore dipende dal fattore attribuito allo strumento, che le schede non riportano (non verificato). Riportare i due valori senza sottrarli ⟦DA CONFERMARE: A041⟧.
- **Quote sui denominatori:** E / 60,5 Mt CO2eq (Lombardia 2023, avvertenza CO2/CO2eq e anni diversi) ⟦DA CONFERMARE: A038⟧; E / 56,4 Mt CO2 (elettricità italiana 2024) [F135].
- **Gruppi ML9:** 7,25 t NOx/anno a 226 h [F153], solo come dato del proponente; nessuna quota regionale (manca il totale NOx lombardo).

**Impossibili ora:**
- **CO2 di MIL03:** CO2 = V × ρ × 3,155 tCO2/t [F152], con V circa 37.000 L [F142]. La densità ρ non ha fonte: non calcolare ⟦DA CONFERMARE: A039⟧. Anche il fattore è per gasolio da riscaldamento 2013-2015.
- **NOx annui di MIL03:** t = g/s × 3.600 × h / 10⁶; le ore di prova non sono univoche (§ 5).
- **NOx di ML9 a 500 h:** la composizione (manutenzione o emergenza) non è nota.
- **Effetto marginale** di un nuovo carico: nessun fattore marginale.
- Incorporate per il caso Cederna: nessuno studio su server non TPU o su edifici italiani.

*Etichette unificate nel controllo cifre del 4/12/2026: le cifre dei proponenti (F142, F153) sono [O], come nella bozza.*

## 5. Incongruenze nelle schede

1. **Registro e schede** (F148-F154): disallineamento corretto nel blocco C6.2.
2. **F153.** Il limite di 500 h è solo dichiarato dal proponente (p. 35) e non coincide con le 226 h usate in Tabella 9. Scenari interni [S]: 1,026 t in 2 h e 12,317 t in 24 h valgono entrambi circa 0,51 t NOx/h, contro circa 0,032 t/h della manutenzione. Gli scenari di emergenza sembrano quindi tutti i gruppi a pieno carico, senza unità "/anno": interpretazione da verificare. Rapporto PM/NOx circa 0,0006, contro circa 0,006 in F142: differenza di un ordine di grandezza da verificare sul documento. Il dato di 2.112 h/anno a Magenta [F017] è stampa, non confrontabile.
3. **F142.** Prove: "5 h per generatore" contro prove trimestrali da 60 min più una annuale da 90 min (4,5 o 5,5 h): incoerente. MWt incoerenti per Admin e WTB.
4. **F154.** Unità m³ usate come m²; perimetro A1-C5 contro A1-A3 + B6. L'energia operativa (B6) dell'immersione è il 44% di quella evaporativa [S], mentre il rapporto dei PUE è 1,04/1,09 = 0,95 [S]: la differenza dipende da ipotesi non lette. Riduzione dichiarata "fino a circa il 50%" contro il 56% calcolato sui totali [S]. Non usare B6.
5. **F150.** La scheda dice "accademica" per un paper studentesco non revisionato e con sostenitori del settore: nel registro il tipo è ora "altro". Data "marzo 2021" dal percorso dell'URL; il nome del file ("012124") suggerisce un'altra data: non verificata.
6. **F149.** Risultati etichettati [D] ma sono esiti di modelli. La "versione migliore della tesi opposta" è scritta dalla scheda, non dagli autori: non attribuirla a loro.
7. **F151.** "Shifted Issuing Based" nella pagina contro "issuance-based" nel documento; per la nota 6 usare solo la Tabella 2.
8. **F146:** cifra approssimata. **F147:** stampa; anno della produzione non esplicito. **F152:** voce da riscaldamento, non per motori.

## 6. Cosa la bozza può e non può affermare

**Può:** i fattori ISPRA con anno e base [F135]; il residual mix come grandezza diversa [F151]; lo stato aperto della revisione Scope 2 [F148]; il totale lombardo 2023 [F145]; le cifre dei proponenti sui gruppi come dichiarazioni [F142, F153]; le due tesi sui certificati con i loro limiti; lo scenario per localizzazione in intervallo.

**Non può:** la CO2 dei gruppi elettrogeni; quote del NOx regionale; un fattore marginale; l'efficacia dei PPA in Italia; quote incorporate generali per i data center; dati Scope 2 di operatori lombardi; un totale italiano preciso.
