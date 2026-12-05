# Rassegna dei progetti di data center: schema di `progetti_data_center.csv`

Una riga per progetto o procedimento (voce A012, capitolo 10). La rassegna non è completa.

## Criterio di ricerca (R1, 2026-12-03)

Ricerca web su procedimenti regionali e ministeriali, comunicati e stampa per Lombardia e Milano, con tetto di 10 fonti nuove (F025-F033 registrate; una decima pagina, QuiComo, non leggibile e non registrata).

## Criterio di ricerca (R2, 2026-12-03)

Resto d'Italia e Lombardia rimasta fuori: 10 pagine aperte (9 nuove, F034-F042, più il comunicato F025 già schedato), tre sotto-agenti con ricerche web. Nessun progetto trovato per l'area di Como né per Campania, Sicilia, Abruzzo; nessuna pagina letta per progetti nominati in Veneto, Emilia-Romagna, Lazio, Toscana. L'assenza di righe non indica assenza di progetti.

## Criterio di ricerca (R3, 2026-12-03)

Fonti primarie e stato per le righe lombarde, aggiornamenti su altre regioni: 10 fonti nuove (F043-F052), tre sotto-agenti. Aggiunte P024-P027. Adriatic DC non aggiornato (pagina non leggibile); Trino 2026 non coperto. P024 e P027 sono parti dei programmi P014 e P013: non sommare.

## Righe di programma

P013-P016 sono programmi multi-sito: possono sovrapporsi alle righe dei singoli siti (per esempio P009, P010, P019). Gli investimenti non vanno sommati tra righe.

## Colonne

- `id_progetto` (P001...), `nome`, `proponente`, `comune`, `provincia`, `regione`.
- `potenza_it_mw`, `potenza_prelievo_mw`: le due grandezze della convenzione A002.
- `potenza_altra_valore`, `potenza_altra_definizione`: valore e definizione quando la fonte usa un'altra grandezza (MW termici dei generatori, MW non definiti). Non va sommato né convertito in potenza IT o di prelievo.
- `investimento_mld_eur`: investimento dichiarato dal proponente o da un ente (comunicato, atto), miliardi di euro. Le cifre citate da terzi (consiglieri, comitati) stanno solo nelle `note` (C10.4, P019). La definizione di investimento (perimetro, anni, apparecchiature) non è indicata dalle fonti (A046).
- `stato`: `ipotesi` (voci o trattative, senza atti), `annuncio`, `istanza`, `autorizzato`, `in costruzione`, `operativo`, `sospeso`, `ritirato`, `non verificato`.
- `data_stato`: AAAA-MM-GG a cui lo stato è attestato dalla fonte.
- `posizioni_enti_locali`, `posizioni_comitati_e_altri`: opinioni attribuite [O].
- `fonti`: ID di `fonti/registro.csv`, separati da `;`. `tipo_fonte`.
- `prova`: da dove viene lo stato della riga (non ogni cifra): `D` (fonte primaria letta; può essere un documento del proponente, le cui cifre nei capitoli sono [O]), `D (solo titolo)` (primaria non letta, solo titolo), `D via stampa`, `non verificato (lettera)`.
- `note`.

Valore mancante: `non verificato`.

## Criterio di ricerca (R5 = blocco C10.2, 2026-12-05)

Righe P028-P033 aggiunte da schede già esistenti (siti letti per altri capitoli, quindi non frutto di una ricerca sistematica). Nuove fonti F204, F205, F207, F208, F210-F212 (tre sotto-agenti; F206 e F209 erano duplicati di F013 e F195 e sono stati eliminati): stato di P003-P005 non trovato (fascicoli sul portale MASE non letto); Adriatic DC e Trino senza atti 2026. Possibili sovrapposizioni, non provate: P028/P013, P029-P030/P005, P032/P016. Il sito di Rho, area ATU4 [F163], non è una riga: proponente e potenza ignoti, può coincidere con P027.

## Controllo cifre (C10.4, 2026-12-05)

P019: investimento spostato nelle note (cifra di una consigliera di opposizione). P023: «fino a circa 30» MW IT e attribuzione dello stato corretta (F025, F051; non F038). Note aggiunte a P017 (date come previsioni [O, F036]), P027 (indizio F174), P031 (64 MWt dichiarati dal proponente). Dettaglio in `report/capitolo_10/controllo_cifre.md`.
