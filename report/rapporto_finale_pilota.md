# Rapporto finale del pilota (capitolo 3, Energia)

Data: 2026-12-03. Blocco P7. Fonti del rapporto: `STATO.md`, `report/avanzamento/`, storia git, configurazione dell'attività pianificata. Nessuna fonte nuova.

## In sintesi
- Il pilota è concluso: P1-P7 in 8 esecuzioni pianificate tra il 2 e il 3 dicembre, senza errori di limite.
- Il ciclo stato nel repository, un blocco per lancio, push ha funzionato.
- Il consumo in percentuale del piano **non è stato misurato**: le colonne del registro sono tutte n.d. Per questo non si può dire quanto costa il libro in quota di abbonamento.

## Prodotti rispetto a PROGETTO.md
| Richiesto | Ottenuto | Esito |
|---|---|---|
| Almeno 12 fonti schedate | 24 (tutte citate nel capitolo e presenti nel registro) | raggiunto |
| Per lo più primarie | 10 primarie, 1 accademica, 3 secondarie, 8 stampa, 2 advocacy a favore | **non raggiunto** (10 su 24) |
| Parametri con fonte | `scenari/pilota_energia.json`; l'intervallo del fattore di utilizzo è una scelta propria | raggiunto con riserva |
| Script e due grafici | rieseguiti in P7: CSV e grafici identici a quelli versionati | raggiunto |
| Capitolo di 2.500-3.500 parole con tesi a confronto | circa 4.000 con tabelle e note | **sopra il tetto** |
| Rapporto finale | questo file | raggiunto, senza percentuali di consumo |

Le posizioni dei comitati vengono da stampa: non c'è una fonte «advocacy contro» diretta.

Risultato del capitolo: sito ipotetico, caso base 427 GWh/anno, intervallo 145-1.889 GWh [S] (`scenari/pilota_energia.json`).

## Consumo misurato
| Blocco | Durata tra i due commit | Sotto-agenti (token, circa) | Fonti nuove |
|---|---|---|---|
| P1 (1/2) | 2 min | nessuno | 7 |
| P1 (2/2) | 1,5 min | nessuno | 5 |
| P2 | 1 min | nessuno | 0 |
| P3 | 1 min | nessuno | 0 |
| P4 | 4 min | 178k | 10 |
| P5 | 3,5 min | 67k | 0 |
| P6 | 7 min | 327k | 2 |

- Sotto-agenti: circa 572k token in tutto. Token del coordinatore: non misurati.
- La durata è il tempo tra il commit del marcatore e quello finale: esclude l'avvio. Gli orari di fine scritti in alcuni rapporti e in `STATO.md` (per esempio 20:50 per P1) non coincidono con i commit (20:37): valgono i commit.
- Per fonte: in P1 circa 2 chiamate web; in P4 circa 18k token di sotto-agente [S] (178k / 10, ricerca compresa).
- La revisione (P6) è il blocco con più token di sotto-agente.

## Problemi incontrati
- Accesso alle fonti: anti-bot (studio Duke, non aggirato), pagine illeggibili (CEPR, StartupItalia, Borsa Italiana, Qualenergia), EUR-Lex e IEA con soli metadati (letti i PDF o una copia ufficiale), una pagina errata.
- WebFetch restituisce estratti sintetizzati: le letture non sono integrali e diverse fonti sono lette solo in parte.
- Git: HEAD staccato a ogni avvio; in P3 un push rifiutato. Rimedio: `git fetch` e `git checkout -B main origin/main`.
- Tetto di fonti: in P4 aperte 11 pagine nuove contro 10. P6 ha riletto fonti già schedate, in deroga mirata.
- Qualità: le schede dei sotto-agenti contenevano punti da correggere, emersi in P6. Il controllo delle cifre va tenuto in ogni capitolo.

## Verifiche aperte: esito
| Domanda | Esito |
|---|---|
| Le sessioni pianificate vedono il repository e fanno push? | Sì, in tutte le esecuzioni. |
| Cosa succede se un lancio scatta a budget esaurito? | **Non verificato**: non è mai successo. |
| Si può scegliere il modello dei sotto-agenti? | Il parametro è accettato (haiku, sonnet, opus). Il modello effettivo non è verificabile. |
| L'attività può essere collegata a un Project? | **Non verificato.** |
| Quante esecuzioni consente il piano Pro? | **Massimo non verificato.** Osservate 8 in circa 14 ore senza rifiuti. |
| Consumo per fonte e per capitolo | Parziale: vedi sopra. Manca la percentuale del piano. |

## Stima per il libro intero [S]
Parametri e formule in `scenari/stima_libro.json`. Si basa su un solo capitolo: trattarla come ordine di grandezza.

| | minimo | base | massimo |
|---|---|---|---|
| Esecuzioni (11 capitoli più assemblaggio e revisione) | 63 | 88 | 103 |
| Token dei sotto-agenti (11 capitoli, milioni) | 4,4 | 6,3 | 9,9 |

La pianificazione attuale offre 18 lanci al giorno: sul solo calendario sarebbero circa 4-6 giorni, ma il limite reale è la quota del piano, non misurata. I capitoli 11 e 12 e il caso Cederna (10) hanno natura diversa dal pilota.

## Punti aperti del capitolo (non bloccanti per il pilota)
- Testo delle modifiche regionali del 30/11/2026 non trovato sul BURL.
- Punta annuale 2026 non usata (c'è quella di luglio); Lombardia 46 o 49 GW ad agosto 2026; 95 GW senza fonte primaria.
- Approvazione delle linee di indirizzo regionali [F014] non verificata.
- Mancano consumo reale italiano e denominatore elettrico per Milano e Lombardia; definizioni di potenza non omogenee.
- Mancano flessibilità, atti ARERA/MASE, documenti diretti dei comitati, sito Cederna.
- `report/posizioni_energia.md` superato dal capitolo.

## Raccomandazioni prima di proseguire
1. Leggere ora Impostazioni > Utilizzo e, per il prossimo capitolo, annotarlo prima e dopo: è il dato che manca.
2. Fissare per ogni capitolo una quota minima di fonti primarie e un controllo di lunghezza nel blocco di bozza.
3. Tenere un unico elenco dei punti aperti, separando quelli che richiedono un intervento umano.
4. Per Cederna raccogliere per tempo documenti e parametri.
