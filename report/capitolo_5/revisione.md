# Capitolo 5: revisione (blocco C5.5, 2026-12-04)

*Modello: Opus 5.5 (`claude-opus-5-5`), sotto-agente di revisione. Base: `capitolo_5.md` dopo il controllo cifre, `controllo_cifre.md`, `piano.md`, `confronto.md`, `scenari/capitolo_5_calcoli.json`, `APERTI.md`. Nessuna fonte nuova, nessuna cifra nuova, nessun accesso web.*

| # | Punto | Problema | Intervento |
|---|---|---|---|
| 1 | §5.7 Localizzazione, tesi critica | ISPRA (ente pubblico) elencata tra i critici, mentre la valutazione dice che sul riuso le due tesi coincidono: squilibrio di schieramento | ISPRA spostata nella valutazione come principio condiviso [O, F176]; precisato che per gli operatori la priorità al riuso sta in IDA 2024 [F179], non nel testo 2026 |
| 2 | §5.7 Localizzazione, valutazione | Solo l'argomento di CIA sulle reti era giudicato «coerente ma non quantificato»; quello opposto di Assolombarda no | Valutati insieme, con lo stesso metro: entrambi coerenti con § 5.6, entrambi non quantificati |
| 3 | §5.7 Cumulativi, tesi per progetto | Versione debole (due frasi) contro una tesi cumulativa articolata; «Il quadro esiste e va applicato con tempi certi» più forte di F194 | Aggiunti strumenti sovracomunali già nel capitolo: rilevanza sovracomunale oltre 10 MW [F173], criteri STTM [F178], «comuni già interessati» nella legenda delle aree idonee, con ruolo non precisato [F186]. F194 riportato com'è («molte esigenze gestibili con gli strumenti esistenti»). Valutazione: gli strumenti esistono nei testi, il loro effetto sui progetti insieme non è documentato |
| 4 | §5.9 | «interventi più significativi censiti da ISPRA»: contraddice l'avvertenza «non un censimento» | «individuati» |
| 5 | §5.9 | «aumenta il contributo del 100% o del 200%» senza condizioni | «fuori dalle aree prioritarie… del 200% nelle aree protette», come § 5.4 |
| 6 | §5.4 | Assolombarda «[D via fonte di parte]» (etichetta non in legenda) e commento legale F054 senza etichetta | [O, F015] e [O, F054], secondo la convenzione del capitolo |
| 7 | §5.4 Cronologia | Frase sulla «DGR 6332/2026»: correzione di un errore di scheda, già in `controllo_cifre.md` (punto 2) e in APERTI; elenco degli articoli ANCE | Tolta la frase; articoli ANCE ridotti a un rinvio (dettaglio in `controllo_cifre.md`) |
| 8 | §5.4 Città metropolitana | Due frasi consecutive con lo stesso marcatore A057 | Unite in una; marcatore unico (la dipendenza resta marcata) |
| 9 | §5.1 e §5.9 | Il paragrafo «In sintesi» di §5.1 ripeteva §5.9 | §5.1 ridotto alle domande, con rinvio a §5.9 e §5.8 |
| 10 | §5.7 Cumulativi, valutazione | Esclusione della lettura «rendita fondiaria» ripetuta e lunga | Compressa; resta esclusa perché attribuisce un intento non documentato [O, F181] |
| 11 | §5.8 | Norme del Parco Agricolo Sud senza ID | Ricondotte ad A057 (che le elenca in «Serve») |
| 12 | Artifici retorici | Nessun aggettivo valutativo, «fino a»/«oltre» senza base o appello emotivo trovato. «Oltre 37 ettari» è citazione della fonte con l'avvertenza del minimo | Nessuno |
| 13 | Copertura del piano | Q1-Q8 coperte. Non riprese dal confronto: F014 (opere di rete escluse dall'autorizzazione unica, scheda di una bozza) e F174 (Comune di Rho, risposta procedurale): marginali | Nessuno; segnalate qui |
| 14 | Etichette e [S] | Tutti gli ID [S] presenti nel JSON; aggiunto l'ID `C5-Phoenix-differenza-LST` in §5.9, dove mancava | Nessun altro intervento |
| 15 | Lunghezza | Ripetizioni in testata, §5.1, §5.2, §5.3 (Settimo Milanese, K2), §5.4, §5.5, §5.7, §5.9 | Compresse senza togliere cautele, cifre usate o fonti |

**Parole:** testo senza tabelle e titoli, con testata e legenda, 3.503 (prima 3.909); senza testata e legenda 3.431. File intero con `wc -w` 3.909 (prima 4.302). **Marcatori:** da 21 a 20 (punto 8), tutti di voci aperte (A005, A015, A055-A059); nessuno di voci risolte. Copia del capitolo prima della revisione solo nello scratchpad della sessione; la differenza si vede con `git diff`.

## Scelte editoriali per l'utente (in ordine di impatto)

1. **Legge regionale 11/2026 da copia non ufficiale come [D].** Tutta § 5.4 e la tesi «costo, non divieto» poggiano su F173, `altro` nel registro, con marcatore A015. Tenerla così, o etichettarla [D via copia non ufficiale] e ridurre il dettaglio degli articoli finché non si legge il BURL?
2. **Modifiche di novembre note solo dalla stampa** («300%», «500%», variante oltre 5 MW). Tenerle nel corpo con A005 (scelta attuale) o spostarle in un riquadro «in attesa del testo», visto che possono cambiare la conclusione centrale di § 5.7?
3. **Rapporto di Settimo Milanese (circa 1.930 m² di lotto per MWe).** Tenerlo in § 5.3 come caso singolo con avvertenze (scelta attuale, già tolto dalla sintesi) o toglierlo del tutto, dato che le unità del documento sono incoerenti?
4. **Tesi per progetto rafforzata con strumenti normativi (revisione, punto 3).** È una nostra ricostruzione da testi di legge e piano, non una posizione dichiarata da un attore: tenerla come «versione migliore» o ridurla a ciò che dicono IDA e Città metropolitana?
5. **Studio di Phoenix (calore di superficie, clima desertico).** Tenerlo nel testo come ipotesi di ricerca (scelta attuale) o spostarlo in nota finché non si trovano studi in clima temperato (A058)?

## Note per il coordinatore

1. In `APERTI.md` la nota «(C5.4)» sulla DGR 6332 e sulle date del voto sta sotto A053 (capitolo 7), non sotto A015 come dice `controllo_cifre.md` (punto 2): non spostata, da sistemare.
2. Restano «da decidere» i punti del controllo cifre sul registro: tipo di F173 e F181 (`altro`), F047 e F171 `primaria` con carattere non deliberativo.
3. `confronto.md` non modificato: le differenze col capitolo (per esempio «Comitati del sud Milano e del Pavese», ISPRA tra gli enti) sono note di lavoro, già superate dal controllo.
4. Nessuna voce bloccante per il capitolo 5. Nuova voce umana: A060.
