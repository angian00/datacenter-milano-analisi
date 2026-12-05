# Capitolo 11: revisione (blocco C11.5, seconda fase)

Data: 2026-12-05. Modello: Opus 5.5 (`claude-opus-5-5`). Nessun accesso web, nessuna cifra né fonte nuova, nessun marcatore ⟦DA CONFERMARE⟧ tolto (44 nel capitolo, come prima). Nessun accorciamento (A063).

## Correzioni applicate

| Punto | Problema | Correzione |
|---|---|---|
| Sintesi iniziale | «Taglia e utilizzo spostano i risultati più dell'efficienza» poteva leggersi come importanza fisica, in contrasto con la nota di metodo del § 11.8 | Aggiunti «con gli intervalli scelti» e un rimando al § 11.8 |
| Sintesi iniziale | «può pesare molto di più»: confronto senza cifra | Sostituito con gli intervalli già nel capitolo (23,4-46,8 siti; 1,3-82,3% della punta) [S, C11-siti-equivalenti, C11-frazioni] |
| § 11.2 | Avvertenza sulla fonte del consumo lombardo (quotidiano) nel corpo, già presente in nota | Tolta dal corpo; resta nella nota `c11-lombardia` |
| § 11.5, contesto | Frase ambigua su F021/F104 (soggetto di «comprenderebbero» non chiaro) | Riscritta: F104 riferisce che le modifiche prevederebbero il circuito chiuso (dalla scheda F104) |
| § 11.6, insieme | Avvertenza sul fattore 2030 nel corpo | Spostata in testa alla nota `c11-quote-previsioni`; nel corpo resta «sono ordini di grandezza» |
| § 11.9 | «La lettura è netta in un senso e aperta nell'altro»: poco chiaro | «Per il sito piccolo la risposta non dipende dalle ipotesi; per quello grande sì» |
| § 11.10, energia | «all'estremo del calcolo» poco chiaro; condizione della lettura «gestibile» («numero di siti vicino a quello delle previsioni») incoerente con la Tabella 11.6 («pochi siti») | Esplicitato il caso massimo (taglia massima, pieno carico, PUE più alto); condizioni allineate alla tabella |
| § 11.10, acqua | Fattore 13,33 presentato senza la dipendenza dagli intervalli | Aggiunti «con gli intervalli scelti» e «tra le classi che consumano acqua» |
| § 11.10, emissioni e Tabella 11.6 | «se il fattore medio continua a scendere» / «fattore medio in calo» implicavano una tendenza non supportata: il fattore 2025 preliminare (199,6) è sopra il 2024 (192,6) [F135] | «se il fattore medio scende» / «fattore medio che scende» |

## Verifiche senza correzioni

- Etichette [D]/[S]/[O] coerenti; scenari dichiarati non probabilistici (§ 11.1, § 11.8, note `c11-casi-limite`, `c11-mediana`); nessun valore centrale nella Tabella 11.2.
- Denominatori presenti per tutte le quote (consumo lombardo, fabbisogno nazionale, punta di luglio 2026, soglia 100 l/s, prelievi potabili, CO2 elettrica, gas serra lombardi).
- Note su una riga, non annidate, ciascuna usata una volta.
- Nessun aggettivo valutativo non supportato rilevato.

## Punti per la revisione del libro

1. **Equilibrio del § 11.10, energia.** La lettura «gestibile» cita due attori (Terna F002, IDA F007), quella «di rischio» nessuno: si regge solo sui calcoli. Nessuna posizione con fonte nel registro è stata trovata nel capitolo per l'energia complessiva (i comitati F011, F016 sono citati per la rete). Valutare se un capitolo precedente ha una posizione [O] sui consumi da riprendere.
2. **«Via stampa» per le posizioni.** Il capitolo usa «[O via stampa]» per F006, F046, F048 ma «[O, F007]» e «[O, …, F016]» per posizioni riferite da articoli; uniformare la convenzione a livello di libro.
3. **Lettura «gestibile», energia.** «L'utilizzo si può osservare e dichiarare» affermava una pratica non documentata (il § 11.11 dice che in Italia non c'è una misura). Corretto in «si potrebbe misurare e rendere pubblico (oggi in Italia non lo è, § 11.11)»: resta l'argomento, senza il dato implicito.
4. **Paragrafo in corsivo iniziale** («Bozza del 5 dicembre 2026…»): da togliere o uniformare all'impaginazione finale.
