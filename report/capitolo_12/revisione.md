# Capitolo 12: revisione (blocco C12.3, seconda fase)

Data: 2026-12-05. Modello: Opus 5.5 (`claude-opus-5-5`). Nessun accesso web, nessuna fonte nuova, nessuna lettura di `fonti/testo_completo/` o `fonti/raw/`. Nessuna cifra nuova per il libro; nessun accorciamento (A063). Marcatori ⟦DA CONFERMARE⟧: da 106 a 108 (A068 spostato dal corpo a una nota; aggiunti A068 nella nota `c12-f018` e A009 nel § 12.8, punto 4, accanto alla cifra che ne dipende). Note: da 14 a 18, su una riga, non annidate, ciascuna usata una volta. `controlla_aperti.py`: nessun ID sconosciuto o risolto nel capitolo.

## Correzioni applicate

| Punto | Problema | Correzione |
|---|---|---|
| Riga iniziale in corsivo | «Bozza del 5 dicembre 2026»: testo di lavorazione | Tolto; resta la dichiarazione di metodo (nessuna fonte o cifra nuova, avvertenze in nota) |
| § 12.1, regola di allineamento | Frase interna di lavorazione nel corpo, con il marcatore A068 | Spostata nella nuova nota `c12-allineamento`, con A068; il corpo non la contiene più |
| § 12.1, ultimo capoverso | «è vera se quelle condizioni si verificano» | «vale se quelle condizioni si verificano; se si verifichino, spesso le fonti lette non lo dicono» |
| § 12.3, Definizioni | Avvertenza «nella copia letta» nel corpo; nota `c12-lr11` agganciata alla frase dei commenti legali | Avvertenza tolta dal corpo; la nota, che la contiene già, ora è agganciata alla frase sulla legge |
| § 12.3, Economia | Avvertenza «con MW non definiti» nel corpo | Spostata nella nuova nota `c12-k2-mw` (cap. 7 §7.4, §7.9); il marcatore A017 resta nel corpo |
| § 12.3, Milano (dubbio 1) | 33 su 49 [D, F018]; F018 è un comunicato, «secondaria» nel registro, e il cap. 2 §2.7 scrive [D via fonte secondaria] | Etichetta [D via fonte secondaria, F018]; divergenza tra capitoli nella nuova nota `c12-f018` (A068) |
| § 12.4, testo prima della Tabella 12.2 | «copia le condizioni» non era vero per le righe Domanda, Milano, Calore, Gruppi diesel, Lavoro | «riprende … ; dove il capitolo non le formula, le ricava … [S]», con la nuova nota `c12-condizioni-ricavate` |
| Tabella 12.2, Calore (punto 1) | Una sola frase per le due tesi, non una condizione per tesi; la tesi B («temperature sotto la rete») era più netta della fonte: F123 dà 50-60 °C per il ritorno a liquido contro 45-55 °C di mandata (controllo cifre, punto b) | B: «servono pompe di calore che consumano elettricità; le quote di recupero della letteratura variano» (cap. 4 §4.8). Condizioni per tesi: quota recuperata e bilancio netto, con «non calcolabile con le fonti lette» |
| Tabella 12.2, Gruppi diesel (punto 1) | Versioni migliori scarne (A senza limiti di ore e catalizzatori; B senza l'alternativa di Legambiente); in B un fatto sulle fonti al posto di una condizione | A: «con limiti di ore e catalizzatori»; B: «rischio locale cumulato; alternative con fotovoltaico e accumulo» (cap. 6 §6.9). Condizioni: ore effettive entro o oltre quelle dichiarate; cumulo di più siti. Il limite delle fonti resta come frase finale della cella |
| Tabella 12.2, Valutazione (punto 1) | Condizione B («opere di rete e territori sono condivisi») non distingueva dalla tesi A | «più progetti condividono opere di rete e territorio e sono valutati separatamente», come nel cap. 5 §5.7 (sottostazione K2, fasi di Segrate); A: «le fonti lette non dicono se e come» |
| Tabella 12.2, Certificati (dubbio 3) | Omesso «locali» rispetto a F149 (cap. 6 §6.9) | «impianti nuovi e locali» |
| Tabella 12.2, Lavoro | Condizione A solo per analogia; B riportava contenuti della tesi, non una condizione | A: gli effetti statunitensi «valgono anche in Italia (non verificato); conta anche il cantiere»; B: «conta il lavoro diretto in esercizio» (cap. 7 §7.9) |
| § 12.4, «Le tesi spesso misurano cose diverse» | «l'insieme dei siti previsti non lo è [piccolo]»: verdetto non sostenuto, il cap. 11 dice che dipende dalle quote di realizzazione | «vale una frazione più ampia, che dipende da quanti se ne realizzano»; «corrette» → «coerenti con i calcoli» |
| § 12.6, criterio dell'ordine (punto 2) | Criterio doppio («più temi o … intervalli») non applicato in modo coerente (il punto 8 tocca più temi ed è in fondo) | Criterio dichiarato per gruppi (1; 2-5 parametri e denominatori degli scenari; 6-7 lacune più pesanti per temi non quantificati; 8-9 applicazione delle regole e Milano), con l'avvertenza che non misura l'importanza dei temi |
| § 12.6, punto 1 (dubbio 4) | «l'unico rapporto osservato è il 2,6%» ignorava il contratto firmato; «Decide» troppo forte | Due rapporti su stadi diversi: 2,6% [S, C2-avanzamento-richieste-2024] e meno del 2% [S, C06], entrambi già nel § 12.3; «è il dato che separerebbe» |
| § 12.6, punto 2 | Ampiezza dell'utilizzo senza «con gli intervalli scelti» (cap. 11 §11.8) | Aggiunto |
| § 12.8, punto 4 (punto 4) | «pesa poco»: giudizio senza termine di confronto, che il capitolo dichiara di non dare | Sostituito con le quote già nel capitolo (0,229-2,992% [S, C11-griglia; D via stampa, F147] ⟦A009⟧; circa 0,15% [S, C6-quote]; 23,4-46,8 siti [S, C11-siti-equivalenti]), la dipendenza dalle quote di realizzazione e il limite delle quote regionali per gli effetti locali (cap. 3 §3.8; cap. 4 §4.9) |
| § 12.8, punto 5 | «conta soprattutto la tecnologia» senza la condizione degli intervalli | «Con gli intervalli scelti» |
| Nota `c12-potenza-it` (dubbio 5) | «600-760 MW secondo IDA» univa due date | «circa 600 MW a fine 2024 e circa 760 a fine 2025» (cap. 7 §7.2) |

## Verifiche senza correzioni

- Dubbio 6 (§ 12.2, Emissioni): il cap. 6 §6.4 contiene la frase «la differenza è un'attribuzione contrattuale, non una riduzione delle emissioni del sistema»; il rinvio è corretto.
- Dubbio 2, righe Domanda e Milano: le condizioni seguono le versioni migliori e la valutazione del cap. 2 (§2.6, §2.7); ora dichiarate come ricavate (nota `c12-condizioni-ricavate`).
- Bilanciamento: in ogni tema del § 12.3 e in ogni riga della Tabella 12.2 compaiono le due versioni prima della valutazione; il § 12.7 dichiara lo squilibrio delle fonti (stampa per comitati e sindacati). Nessun aggettivo valutativo non supportato rilevato dopo le correzioni; «non realistico», «connessioni fantasma» sono citazioni attribuite [O].
- Separazione [D]/[S]/[O]: coerente; le cifre di parte (K2, IDA, TEHA, BCG) restano [O].
- Il testo interno restante sta solo nelle note di allineamento tra capitoli (A068), non nel corpo.

## Scelte editoriali per l'utente (in ordine di impatto)

1. **Condizioni ricavate nella Tabella 12.2.** Per cinque righe i capitoli di origine non formulano condizioni «regge se»; la tabella ne dà una lettura nostra [S], dichiarata in nota. *Assunzione provvisoria:* restano, marcate [S] con la nota `c12-condizioni-ricavate`; in alternativa la cella direbbe «non formulate dal capitolo».
2. **Note sulle divergenze tra capitoli (A068).** Quindici note del capitolo rinviano ad A068, quasi tutte per descrivere differenze tra capitoli (etichette, arrotondamenti, date). *Assunzione provvisoria:* restano finché A068 è aperta; all'assemblaggio si allineano i capitoli di origine e si tolgono le note che descrivono solo divergenze interne.
3. **§ 12.8, punto 4, e sintesi del cap. 11.** Il capitolo 12 ora dà le quote invece di «pesa poco»; l'apertura e il § 11.10 del capitolo 11 scrivono ancora «Il singolo sito pesa poco». *Assunzione provvisoria:* si allinea il capitolo 11 alla formulazione con le quote all'assemblaggio.
4. **Etichette per fonti non primarie in tutto il libro.** «[O via stampa]» (F006 nei capp. 3, 11, 12; dubbio 9) e «[D via fonte secondaria]» (F018) non sono usate in modo uniforme. *Assunzione provvisoria:* «via stampa» o «via fonte secondaria» ogni volta che la cifra o la posizione è nota solo da quel tramite, come nel cap. 2.
5. **Riga in corsivo «Bozza del …» in testa ai capitoli.** Tolta qui, presente negli altri capitoli (già segnalata nella revisione del cap. 11). *Assunzione provvisoria:* si toglie da tutti i capitoli all'assemblaggio, lasciando la dichiarazione di metodo.
