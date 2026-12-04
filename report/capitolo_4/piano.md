# Capitolo 4: acqua, raffreddamento e calore di scarto. Piano di lavoro (blocco C4.1, 2026-12-04)

Nessuna bozza in questo blocco. Le coperture si basano sulle schede, in gran parte letture parziali.

| Domanda | Fonti disponibili | Copertura | Cosa manca |
|---|---|---|---|
| Q1. Che cosa si misura: prelievo, consumo, WUE, acqua diretta e indiretta? | F115, F117, F008 | parziale | testo ufficiale EN 50600-4-9 / ISO 30134-9; definizione normativa di prelievo (A029) |
| Q2. Quali tecnologie di raffreddamento e quale scambio tra elettricità e acqua? | F117, F057, F064 | scarsa | PUE e WUE per tecnologia a confronto, nel clima padano (A030) |
| Q3. Quanta acqua usa un data center, diretta e indiretta? | F117 (esempi USA 2030), F019 | scarsa | parte acqua del rapporto LBNL (F019 già schedata per l'energia); valori dichiarati dai progetti lombardi (A031) |
| Q4. Quale denominatore idrico per Lombardia e Milano? | F125, F118, F120 | parziale | prelievi per tutti gli usi in Lombardia; volume annuo e anno per Milano; livello della falda (A032) |
| Q5. Quali regole su derivazioni, falda, scarichi termici? | F119, F121, F097, F008 | scarsa | R.R. 2/2006, DGR 3768/2025, condizioni sul calore restituito, criteri della L.R. 11/2026 (A033) |
| Q6. Che cosa si può fare con il calore di scarto? | F122, F123 | parziale | stato di Avalon 3; altri accordi (A2A-Equinix); distanza e costi (A034) |
| Q7. Posizioni | F009, F017, F046, F048, F113 | squilibrata | documenti diretti critici sull'acqua (A011); posizioni dirette di operatori su acqua e calore |

## Convenzioni provvisorie (A029)

- **Prelievo**: acqua estratta da una fonte; **consumo**: acqua immessa meno acqua scaricata (F117, sez. 2). L'acqua di acquedotto in ingresso non coincide con il prelievo (perdite di rete).
- **WUE**: consumo idrico diviso energia IT (F115); sito soltanto, esclusa l'acqua indiretta dell'elettricità. Il Reg. delegato 2024/1364 usa l'acqua in ingresso (F008): grandezza diversa, da non mescolare.
- Denominatore: Lombardia, Italia come confronto (come A003). Il dato F125 è solo uso potabile: va detto accanto a ogni quota.

## Avvertenze per la bozza

- Non applicare a Milano i valori WUE ed EWIF statunitensi di F117 come dati: solo scenari [S] con intervalli.
- F118: il volume di Milano è senza anno; il totale di circa 202 Mm³ è un calcolo per differenza [S].
- F122: cifre previsionali del 2024; "2,5 MWt annui" è un'espressione impropria della fonte (potenza, non energia). Nessun rapporto MWt/MW nel testo finché la base dei 3,2 MW non è definita.
- F017 (con integrazione C4.1): solo posizioni; le cifre non si usano.
- F120: situazione di ottobre 2026, non una media annua.

## Blocchi successivi

- C4.2: al massimo 10 fonti (Q2, Q3, Q4, Q5; riscontro di Avalon 3 e A2A-Equinix); confronto delle posizioni in `confronto.md`. Candidate lette ma non registrate: JRC108354 (PUE per tecnologia, 2017), rapporto Univ. Padova per WWF Italia (luglio 2026, cifre incoerenti da verificare), comunicato A2A-Equinix (solo visto in ricerca). Deroga mirata da valutare: parte acqua di F019.
- C4.3: bozza. C4.4: controllo cifre e revisione.
