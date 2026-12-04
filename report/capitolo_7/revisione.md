# Capitolo 7: revisione (blocco C7.4, 2026-12-04)

*Modello: Opus 5.5 (`claude-opus-5-5`), sotto-agente di revisione. Base: `capitolo_7.md` dopo il controllo cifre, `controllo_cifre.md`, `piano.md`, `confronto.md`, `scenari/capitolo_7_calcoli.json`, `APERTI.md`. Nessuna fonte nuova, nessuna cifra nuova, nessun accesso web.*

| # | Punto | Problema | Intervento |
|---|---|---|---|
| 1 | §7.9 Lavoro, tesi dei benefici | Effetti «più forti nelle aree metropolitane» attribuiti a F158 e F168: la distinzione metropolitana è solo in F168 (stesso errore corretto dal controllo in §7.1 e §7.11, rimasto qui) | «positivi e persistenti [D, F158], concentrati nelle contee metropolitane [D, F168]» |
| 2 | §7.9 Lavoro, tesi critica | «includono attività che esisterebbe comunque»: più forte di F159 («attività sostenuta, non nuova») | «misurano attività sostenuta, non aggiuntiva [F159]» |
| 3 | §7.9 Incentivi, tesi a favore | Una sola frase contro una tesi contraria articolata | Aggiunta la posizione già in `confronto.md` Q8: il settore porta investimenti e lavoro [O, F161, F157] |
| 4 | §7.9 Incentivi, valutazione | «L'unico bilancio fiscale» senza perimetro; 0,48 senza specificare il gettito | «Tra le fonti lette»; «0,48 USD di gettito statale»; dichiarato che per l'Italia nessuna fonte misura il saldo tra le due tesi |
| 5 | §7.8 Sovracapacità | Solo posizioni critiche (IEEFA, LEI) | Premessa la lettura opposta di BCG (richieste come domanda da intercettare) [O, F079], come in `confronto.md` Q7 |
| 6 | §7.3 | «server e apparati che verosimilmente non si producono in loco»: affermazione senza fonte, anche se dichiarata ipotesi | Tolta; resta «le fonti non dicono dove siano prodotti gli apparati IT» |
| 7 | §7.6 Rho | «molto inferiore»: aggettivo valutativo nella posizione dei promotori | «inferiore» (le cifre 90,40 contro 333-428 EUR/m2 parlano da sole). Unificata in un punto la mancanza di replica del Comune (F174) |
| 8 | §7.8 Rete | «dell'ordine dei 0,5-0,8 GW»: intervallo arrotondato che mescola [D] e [O] | «tra 513 e circa 760 MW» con rinvio a §7.2 |
| 9 | §7.9 Lavoro | «1.300 addetti di indotto per K2 [O, F025]» senza attribuzione nel testo | «secondo il proponente» |
| 10 | §7.4 PwC, moltiplicatore «operativo» 3,8 | Lettura nostra non verificata, non usata altrove nel capitolo | Tolta dal testo; resta in `controllo_cifre.md` (punto 6) e nel JSON |
| 11 | §7.1 e §7.11 | Il sommario iniziale ripeteva cifre e rapporti di §7.11 | §7.1 ridotto ai messaggi, con rinvio a §7.11; §7.11 completato con il rapporto capitale/addetto K2 e con la natura di parte di IDA e TEHA |
| 12 | §7.5 F168 | Capacità degli impianti senza termine di confronto | Confronto con i 300-400 MW dichiarati per K2 (cifre già nel capitolo) |
| 13 | Lunghezza | Ripetizioni e frasi lunghe in testata, legenda, §7.2, §7.4, §7.5, §7.6 (IMU), §7.7 (Virginia), §7.10 | Compresse senza togliere cautele né cifre usate; in §7.10 i denominatori rinviano ad A053 |
| 14 | `confronto.md` | Q7: 95,9 GW di BCG ancora [D]; sottostazione «a Zibido» (corretta nel capitolo dal controllo); Rho «[D, dall'esposto]»; avvertenze con il solo costo netto 0,52 | Allineato al capitolo: [O]; posizione non indicata; [O]; 0,52 o 0,26 |
| 15 | Etichette | Proponenti, PwC, IDA, TEHA, BCG [O] come da controllo; [S] tutti con ID presente nel JSON (verificato) | Nessuno |
| 16 | Marcatori | 20 marcatori, tutti di voci aperte; A053 compare due volte in §7.6 (convenzione dei capitoli 4 e 6: uno per ID per sezione) | Lasciati: la consegna vieta di rimuovere marcatori di voci aperte. Da decidere in assemblaggio |

**Parole:** testo senza tabelle, titoli e testata 3.601 (prima 3.756), di cui circa 80 di legenda; file intero 3.787 con `wc -w` (prima 3.942). `python3 scripts/controlla_aperti.py` (senza `--blocca`): nessun ID sconosciuto o risolto; 20 marcatori nel capitolo 7 (invariati).

## Scelte editoriali per l'utente (in ordine di impatto)

1. **Cifre dei proponenti e stime di PwC, IDA, TEHA (e BCG) come [O].** Applicata la lettura prudente della regola sulle fonti di parte. Alternativa: [D, dichiarato da…] per le cifre di comunicati ministeriali (K2) e di studi con metodo pubblico (PwC). Cambia il peso della tesi dei benefici (§7.9) e del rapporto capitale/addetto, che poggia sulle stesse cifre K2.
2. **Rapporto di circa 26,5 mln EUR per addetto diretto (K2) come argomento principale della tesi critica.** Tenerlo, dato che dipende da importo e addetti del proponente e da MW non definiti (A017, A050), o presentarlo solo in §7.4 come ordine di grandezza?
3. **«Oltre 25 mld EUR» e i sette programmi strategici.** Vengono da un'integrazione della scheda non riscontrata (A014): tenerli in §7.2 e §7.11 con marcatore o sospenderli fino al riscontro sulla pagina MIMIT?
4. **Cifre JLARC per la Virginia (89% di posti in costruzione; costo netto 0,52 o 0,26).** Tenerle con le riserve (ripartizione incoerente, denominatore della Tabella 2-2 non chiarito) o toglierle dalle tesi a confronto finché non si leggono le tabelle?
5. **Lavoro Luiss (F167).** Gli autori chiedono di non citarlo: usarlo come indicazione qualitativa (scelta attuale) o toglierlo del tutto?

## Note per il coordinatore

1. Copia del capitolo prima della revisione solo nello scratchpad della sessione; la differenza si vede con `git diff`.
2. Restano «da decidere» i punti del controllo cifre sul registro (affidabilità F025 e F169, etichetta [D] in F161, tipo di F166).
3. Nessuna voce bloccante per il capitolo 7. Voci marcate: A007, A011, A014, A015, A017, A046-A053.
