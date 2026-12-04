# Capitolo 6: emissioni e bilancio climatico. Piano di lavoro (blocco C6.1, 2026-12-04)

Nessuna bozza in questo blocco. Le coperture si basano sulle schede, in gran parte letture parziali.

| Domanda | Fonti disponibili | Copertura | Cosa manca |
|---|---|---|---|
| Q1. Quali emissioni si contano: dirette (gruppi, gas fluorurati), elettriche, incorporate? | F139, F143, F144 | parziale | testo della guida Scope 2 vigente e del GHG Protocol sugli altri ambiti |
| Q2. Quanto emette il kWh in Italia e con quale fattore si calcola? | F135 | buona | quota non letta del rapporto; fattore marginale (non disponibile) |
| Q3. Location-based, market-based, certificati, PPA: che cosa cambia? | F139, F140, F135 | scarsa | stato 2026 della revisione Scope 2; posizione opposta o accademica sui PPA; residual mix italiano (A041) |
| Q4. Quanto emettono i gruppi di emergenza? | F142, F026, F028, F029, F068 | scarsa | ore effettive, t/anno di CO2 e NOx per sito (A039) |
| Q5. Emissioni incorporate e gas fluorurati | F143, F144 | scarsa | studi su edificio e su hardware non TPU; testo del Reg. 2024/573 (A042) |
| Q6. Rispetto a quale denominatore? Italia, Lombardia, obiettivi 2030 | F135, F136, F137, F138 | parziale | emissioni totali di Lombardia e Italia; consumo elettrico lombardo (A038, A009) |
| Q7. Posizioni di operatori, enti e critici | F140, F141, F113, F017 | squilibrata | dati Scope 2 di operatori presenti in Lombardia (A041); documenti diretti critici (A011) |

## Convenzioni provvisorie

- Emissioni elettriche (A040): riportare sempre due grandezze etichettate, **per localizzazione** (fattore medio ISPRA, F135) e **di mercato** (contratti e certificati), senza sottrarre l'una dall'altra.
- Fattore di base per scenari [S]: energia **consumata** (192,6 gCO2/kWh nel 2024; 199,6 nel 2025 preliminare) [F135], applicato al consumo del sito; il fattore sulla produzione lorda (209,4; 213,8) [F135] non va mescolato. Sono CO2, non CO2 equivalente: verificare nella bozza.
- Il fattore medio non misura l'effetto marginale di un nuovo carico: dichiararlo.
- Energia del sito: riusare il caso base e l'intervallo del capitolo 3 (`scenari/pilota_energia.json`), nessun nuovo parametro di consumo.

## Avvertenze per la bozza

- F142: bozza del proponente; NOx in g/s, non convertibile in t/anno senza ore; potenze termiche incoerenti nel testo. Un [S] sulla CO2 dai circa 37.000 litri annui richiede un fattore di emissione del gasolio con fonte.
- F143: solo TPU di Google; la quota incorporata cambia con il metodo elettrico.
- F140: posizione [O], non dato. F141: nessuna cifra utilizzabile.
- F137 è stampa: consumo nazionale come [D via stampa], da sostituire con la fonte Terna.
- F138 è un dossier che riporta il PNIEC: verificare il riferimento di ogni obiettivo.

## Blocchi successivi

- C6.2: al massimo 10 fonti (priorità: Q6 denominatori; Q3 PPA e Scope 2 2026; Q4 ore e t/anno; fattore del gasolio; Q5 edificio); confronto in `confronto.md`. Candidati visti nelle ricerche e non letti: sintesi feedback Scope 2 (25/8/2026), esiti workshop (30/10/2026), rapporto Brattle per GHG Protocol (2024), rapporto INEMAR 2023, documento MASE 1170476 (client_error: non aggirare).
- C6.3: bozza. C6.4: controllo cifre e revisione.
