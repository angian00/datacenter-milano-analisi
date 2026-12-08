# Il libro: come si compila e come si ritocca

Questa cartella contiene il libro «Data center in Italia e a Milano» in Typst, variante T3, e il PDF di bozza per la revisione editoriale. Stato: bozza dell'8 dicembre 2026, con i punti ancora aperti visibili nel testo (segni gialli «da confermare») ed elencati in appendice.

## Che cosa c'è

| Percorso | Che cos'è | Si modifica a mano? |
|---|---|---|
| `libro_bozza.pdf` | PDF di bozza (circa 200 pagine) | no, si rigenera |
| `libro.typ` | file principale: metadati (titolo, sottotitolo, filigrana) e ordine dei capitoli | no, lo scrive lo script (i metadati sono in `META` dentro lo script) |
| `typst/stile.typ` | foglio di stile: pagina, caratteri, colori, copertina, nota sulla realizzazione, indice, testata dei capitoli, etichette, tabelle, note, fonti di fine capitolo | **sì**: è il file del fine-tuning grafico |
| `typst/capitoli/*.typ` | capitoli e apparati convertiti in Typst | no, si rigenerano (vedi «Due modi di lavorare») |
| `apparati/come_leggere.md` | legenda delle etichette, prima pagina dopo l'indice | sì |
| `apparati/punti_aperti.md` | appendice dei punti da confermare, generata da `APERTI.md` | no, si rigenera |
| `risorse/claude-logo.svg` | marchio di Claude per copertina e nota sulla realizzazione | no |

I testi dei capitoli sono in markdown in `report/capitolo_N/capitolo_N.md` (N = 1-12); l'introduzione è in `report/introduzione/introduzione.md`. Le figure sono in `report/grafici/capN_*.png`, con i dati in `dati/capN_*.csv` e gli script in `scripts/figure_capN.py`. Le fonti sono in `fonti/registro.csv`, i calcoli [S] in `scenari/`.

## Requisiti

- Python 3 (solo libreria standard).
- Typst 0.12 o successivo (provato con 0.15.1). Si installa con `pip install typst` oppure scaricando l'eseguibile da github.com/typst/typst; lo script lo cerca nel PATH, in `~/.local/bin` o nella variabile `TYPST`.
- Pandoc 3.1.2 o successivo (provato con 3.14); variabile `PANDOC` se non è nel PATH.
- Font IBM Plex Serif e IBM Plex Sans (licenza SIL Open Font License). Si scaricano con:

  ```
  python3 scripts/prova_typst.py --installa-font --varianti T3
  ```

  Vanno in `~/.local/share/fonts`. Se li hai altrove, passa la cartella con `--font-path DIR`.
- Per rigenerare le figure: matplotlib (`pip install matplotlib`), poi `python3 scripts/figure_capN.py`.

## Come si compila

Dalla radice del repository:

```
python3 scripts/costruisci_libro.py
```

Converte i dodici capitoli, la legenda e l'appendice, scrive `libro.typ` e compila `libro_bozza.pdf`. Opzioni: `--capitoli 2,3` per una prova veloce su alcuni capitoli; `--solo-sorgenti` per generare i `.typ` senza compilare; `--font-path DIR` per i font.

Per ricompilare senza riconvertire i capitoli, per esempio dopo un ritocco a `typst/stile.typ`:

```
typst compile --root . libro/libro.typ libro/libro_bozza.pdf
```

`--root .` serve perché le immagini sono indicate dalla radice del repository.

## Due modi di lavorare

1. **Correzioni di testo: nei markdown dei capitoli.** Poi si rilancia `costruisci_libro.py`. Così etichette, note, «ibid.» e fonti di fine capitolo restano coerenti. Sintassi da rispettare:
   - etichette: `[D, F091]`, `[D, proiezione della fonte, F003]`, `[D via stampa, F007]`, `[D via fonte secondaria, F102]`, `[O, F009]`, `[O via stampa, F016]`, `[S, C11-griglia]`; combinazioni con il punto e virgola: `[S, C11-griglia; D, F223]`;
   - note: richiamo `[^nome]` nel testo e definizione su una riga a fine capitolo `[^nome]: testo`; niente note dentro le note;
   - punti aperti: `⟦DA CONFERMARE: Axxx⟧` (con l'ID della voce di `APERTI.md`);
   - figure: `![Figura N.k. Didascalia, fonti F091](../grafici/capN_nome.png)`.
2. **Ritocchi finali di impaginazione: nei `.typ`.** Lo stile si cambia in `typst/stile.typ`. Se ritocchi a mano un capitolo in `typst/capitoli/`, quel ritocco va perso alla prossima esecuzione dello script: conviene farlo solo alla fine, quando i testi non cambiano più.

## Prima del PDF definitivo

- `python3 scripts/controlla_aperti.py libro report/capitolo_*/capitolo_*.md --blocca` deve passare. Oggi non passa: nella bozza restano i punti aperti (decisione A064: bozza sì, edizione pulita solo a controllo superato).
- Togliere la filigrana: `filigrana` in `META` dentro `scripts/costruisci_libro.py`. Anche la nota «Titolo e sottotitolo provvisori» in copertina è in `META`.

## Punti da rifinire

Emersi nell'assemblaggio. Nessuno è stato risolto per decisione autonoma, perché toccano scelte editoriali.

- **Lunghezze.** Tenute (A063). I capitoli 10-12 sono i più lunghi.
- **Ripetizioni tra figure, tabelle e testo.**
  - cap. 3: Tabella 3.1 e l'elenco che la precede;
  - cap. 4: figura 4.2 e la tabella del §4.3;
  - cap. 5: figura 5.2, Tabella 5.1 e il §5.4; le altre tabelle non sono numerate;
  - cap. 8: figura 8.3 e il §8.9;
  - cap. 11: le tre figure e i §11.3, §11.5 e la Tabella 11.4.
- **Richiami di nota adiacenti.** Quando più note cadono nello stesso punto i numeri si attaccano («¹²¹¹²²»). Si può aggiungere uno spazio sottile nella regola `show footnote` di `stile.typ`.
- **Codici nelle tabelle.** Le colonne «Fonti» e le frasi che nominano una fonte usano il codice (F091), che rimanda all'elenco di fine capitolo. Alternativa: espanderli, al prezzo di tabelle molto più larghe.
- **Appendice dei punti aperti.** Il testo viene dall'elenco di lavoro e in qualche voce parla da documento interno. Va rivisto, oppure ridotto a «che cosa manca».
- **Tabelle lunghe.** Celle lunghe nel cap. 5 (regole sulla localizzazione) e nel cap. 10. Verificare gli a capo.
- **Etichetta [S] senza calcolo.** Nei capp. 9, 10 e 12 indica anche deduzioni nostre senza un calcolo (A069): la frase lo dice, ma il lettore può aspettarsi un codice.
- **Formato.** La pagina è quella della variante T3 (19 × 25,5 cm), non i 16,5 × 24 cm della V2: si cambia in `st.pagina` dentro `stile.typ`.
