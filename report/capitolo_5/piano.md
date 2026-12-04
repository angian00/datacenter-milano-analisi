# Capitolo 5: territorio, suolo e urbanistica. Piano di lavoro (blocco C5.1, 2026-12-04)

Nessuna bozza in questo blocco. Le coperture si basano sulle schede, in gran parte letture parziali.

| Domanda | Fonti disponibili | Copertura | Cosa manca |
|---|---|---|---|
| Q1. Quanto suolo occupano i data center, rispetto al consumo di suolo totale (Italia, Lombardia, area milanese)? | F175, F176, F177 | parziale | dato della Città metropolitana e di Milano; rapporto SNPA completo; periodo dei 37 ha (A055) |
| Q2. Quanta superficie per MW (lotto, coperta, impermeabilizzata)? | F182 (solo lotto, per MWe), `dati/progetti_data_center.csv` | scarsa | MW IT e superfici per più siti (A056) |
| Q3. Aree agricole o aree dismesse? | F175-F177 (origine non indicata), F180, F181 | scarsa | classificazione per sito della rassegna (A056) |
| Q4. Quali regole urbanistiche valgono (destinazione d'uso, oneri, maggiorazioni su suolo agricolo)? | F173, F014, F178, F174, F043 | parziale | testo ufficiale L.R. 11/2026 (A005); approvazione della variante STTM 3 e tavola «aree idonee» (A057) |
| Q5. Rumore e impatti di prossimità | F183 (un sito) | scarsa | norma sui limiti; torri di raffreddamento; secondo caso (A058) |
| Q6. Calore locale | F184 (Phoenix) | scarsa | studi con misure dell'aria e climi comparabili (A058) |
| Q7. Infrastrutture elettriche (sottostazioni, linee) e suolo | F025, F046 (rassegna), capitolo 3 | scarsa | superfici di sottostazioni e linee per i progetti lombardi |
| Q8. Posizioni: operatori, enti locali, associazioni, comitati, agricoltori | F179, F180, F181, F015 | parziale | testo recente degli operatori; Coldiretti o CIA; Parco Agricolo Sud (A059) |

## Convenzioni provvisorie

- Consumo di suolo: tenere distinti lordo e netto; usare la sintesi SNPA (F175) per le cifre (15,6%, non il 16% del comunicato F176).
- I «37 ha» dei data center (F175-F177) sono gli interventi più significativi, non un censimento; confronto con 8.370 ha lordi nazionali solo con questa avvertenza.
- Superficie: dire sempre quale (lotto, coperta, impermeabilizzata, cantiere) e quale MW (IT, prelievo, termico). Nessun rapporto medio da un solo sito.
- Rapporto F182 (circa 1.930 m² di lotto per MWe): calcolo [S] non ancora versionato; in C5.3 va in `scenari/capitolo_5_calcoli.json` oppure non si usa.

## Avvertenze per la bozza

- F179 è del 2024: posizione datata, cifre IDA non verificate.
- F180: stampa locale; l'appello originale non è letto. Precede il voto: confrontare con il testo approvato (F173).
- F181: non è un lavoro sottoposto a revisione; l'affermazione sugli oneri va sostituita con l'art. 5 di F173.
- F184: temperatura di superficie, nessuna causalità, clima desertico.
- F182 e F183: documenti del proponente, con incongruenze interne.

## Blocchi successivi

- C5.2: al massimo 10 fonti (priorità: Q1 dato provinciale; Q2-Q3 siti della rassegna con superfici e MW; Q4 stato della STTM 3 e PTC del Parco Agricolo Sud; Q8 agricoltori, comitati, operatori 2026); confronto in `confronto.md`.
- C5.3: bozza. C5.4: controllo cifre e revisione.
