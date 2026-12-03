# Rassegna dei progetti di data center: schema di `progetti_data_center.csv`

Una riga per progetto o procedimento (voce A012, capitolo 10). La rassegna non è completa.

## Criterio di ricerca (R1, 2026-12-03)

Ricerca web su procedimenti regionali e ministeriali, comunicati e stampa per Lombardia e Milano, con tetto di 10 fonti nuove (F025-F033 registrate; una decima pagina, QuiComo, non leggibile e non registrata).

## Colonne

- `id_progetto` (P001...), `nome`, `proponente`, `comune`, `provincia`, `regione`.
- `potenza_it_mw`, `potenza_prelievo_mw`: le due grandezze della convenzione A002.
- `potenza_altra_valore`, `potenza_altra_definizione`: valore e definizione quando la fonte usa un'altra grandezza (MW termici dei generatori, MW non definiti). Non va sommato né convertito in potenza IT o di prelievo.
- `investimento_mld_eur`: investimento dichiarato, miliardi di euro.
- `stato`: `ipotesi` (voci o trattative, senza atti), `annuncio`, `istanza`, `autorizzato`, `in costruzione`, `operativo`, `sospeso`, `ritirato`, `non verificato`.
- `data_stato`: AAAA-MM-GG a cui lo stato è attestato dalla fonte.
- `posizioni_enti_locali`, `posizioni_comitati_e_altri`: opinioni attribuite [O].
- `fonti`: ID di `fonti/registro.csv`, separati da `;`. `tipo_fonte`.
- `prova`: `D` (fonte primaria letta), `D (solo titolo)` (primaria non letta, solo titolo), `D via stampa`.
- `note`.

Valore mancante: `non verificato`.
