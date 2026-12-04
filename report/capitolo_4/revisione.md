# Capitolo 4: revisione (blocco C4.4, 2026-12-04)

*Modello: Opus 5.5 (`claude-opus-5-5`), sotto-agente di revisione. Base: `capitolo_4.md` dopo il controllo cifre, `piano.md`, `confronto.md`, `controllo_cifre.md`, voci A016 e A029-A035. Nessuna fonte nuova, nessuna cifra nuova, nessun accesso web.*

| # | Punto | Problema | Intervento |
|---|---|---|---|
| 1 | Marcatori A030, A031, A029, A032-A034 | 29 marcatori, fino a 5 per ID (A030, A031), anche ripetuti nella stessa sezione o in §4.10 | Al massimo uno per ID per sezione; in §4.10 i rinvii sono scritti come (Axxx) senza marcatore. Ora 20 marcatori |
| 2 | A035 (EWIF italiano) | Mai marcato, benché §4.2, §4.4 e §4.9 dipendano dall'assenza dell'EWIF italiano | Aggiunto in §4.2, §4.4, §4.9 e in §4.10 |
| 3 | A016 in §4.10 | Linee guida JRC e aggregato UE senza rinvio | Rinvio aggiunto |
| 4 | §4.5, Po a Piacenza 380 m³/s | Cifra senza termine di confronto nel testo | Tolta (non serviva al ragionamento; vedi nota 1) |
| 5 | §4.5, volume di Milano 193,4 Mm³ e 95,5% | Cifre riportate e poi dichiarate non usabili | Sostituite da una frase: volume senza anno né denominatore, non usato |
| 6 | §4.8 e §4.9, «oltre un milione di m³/anno» | «oltre» senza base | «da circa zero a 1,75 milioni» (estremo già in tabella) |
| 7 | §4.8, recupero, «variano molto» | Valutativo, senza cifra | «dal 20% al 96%» (già in §4.7) |
| 8 | IDA [F009] | Posizione sul calore collocata nella tesi «consumo contenibile» dell'acqua | Spostata nella tesi favorevole al recupero del calore |
| 9 | §4.8, tesi «consumo rilevante» | La riserva sulla coincidenza con la scarsità stava dentro la versione migliore, indebolendola | Spostata nella valutazione |
| 10 | Etichette | [F127], [F128], [F129], [F133], [F008], [F019], [F125], [F121], [F122, F133] senza [D] | Etichette aggiunte |
| 11 | Ridondanze | §4.8 ripeteva §4.3 e §4.6 (aria/evaporativo/liquido, falda); §4.10 ripeteva frasi intere; testata e §4.1 lunghe; «quote di recupero» in fondo a §4.7 | Versioni migliori compresse con rinvio di sezione; §4.10 in forma di elenco breve; quote spostate nel paragrafo sulle temperature |
| 12 | Copertura del piano | Q1-Q7 tutte trattate; Q7 resta squilibrata (nessun documento diretto, A011), detto nel testo | Nessuno |
| 13 | §4.11 | Lo scenario non aveva il termine di confronto | Aggiunta la quota sui prelievi potabili lombardi (0,07-0,18%, già in §4.9) |

**Parole finali:** 3.747 con `wc -w` (prima 4.205), pari a circa 3.500 sul conteggio usato per la bozza (3.950). Controllo `python3 scripts/controlla_aperti.py` (senza `--blocca`): eseguito, nessun ID sconosciuto o risolto; 20 marcatori nel capitolo.

## Scelte editoriali per l'utente (in ordine di impatto)

1. **Confronto con i prelievi potabili lombardi (§4.9).** Tenere le quote (0,07-0,18% per 100 MW evaporativo) e gli «abitanti equivalenti», oppure solo la portata contro la soglia di 100 l/s? Le quote mescolano un denominatore solo potabile con un prelievo che può non passare dall'acquedotto.
2. **Rapporto «circa cinque volte» tra acqua indiretta e diretta (§4.4, §4.8).** Tenerlo nella versione migliore della tesi del consumo rilevante, con i limiti dichiarati, o toglierlo finché non si sa se l'EWIF di F117 è di consumo?
3. **Classe «economizzatore lato aria» (WUE 0,50-1,80, F129)**, omessa nella tabella del §4.3 e negli scenari: aggiungerla?
4. **Controllo delle ore equivalenti di Avalon 3 (6.000 h, 68%)**: tenerlo come verifica condizionata o toglierlo, dato che il periodo dei 15 GWh non è indicato?
5. **Portata del Po**: reinserirla con il riferimento di F120 (-66% rispetto a una media 1991-2020 senza stazione indicata) o lasciare solo i laghi?

## Note per il coordinatore

1. La scheda F120 riporta per il Po a Piacenza «-66% rispetto al riferimento» (1.967 m³/s, media 1991-2020, stazione non indicata): la cifra è stata tolta invece di aggiungere un confronto, per il vincolo «nessuna cifra nuova».
2. In `APERTI.md` la voce A035 non aveva marcatori nel capitolo: ora ne ha. A030, A031 e A034 dipendono da ricerche dell'agente ancora aperte; nessuna voce è bloccante per il capitolo 4.
3. Convenzione adottata per «un marcatore per ID»: al massimo uno per ID in ciascuna sezione, nessuno in §4.10 (che rinvia agli ID tra parentesi). Se il controllo vuole i marcatori anche in §4.10, vanno ripristinati.
4. `confronto.md` §3.1 contiene ancora la formula superata («consumo concentrato nelle stagioni calde, quando la risorsa è più scarsa»; «laghi lombardi»), corretta nel capitolo dal controllo cifre: documento di lavoro, non modificato.
5. Copia del capitolo prima della revisione solo nello scratchpad della sessione; la differenza si vede con `git diff`.
