#import "/libro/typst/stile.typ": *
#capitolo("Capitolo 11", "Quello che c'è già")
Gran parte della discussione riguarda i progetti futuri, i grandi campus annunciati nelle campagne intorno a Milano. Ma i data center a Milano esistono da anni, e sono già la maggior parte di quelli italiani. Questo capitolo racconta che cosa si sa di quelli in funzione: quanti sono, quanto sono grandi, dove stanno. Poi guarda da vicino l'unico impianto milanese di cui il gestore abbia pubblicato i consumi misurati di energia e acqua.

== Quanti sono, e quanto sono grandi
<quanti-sono-e-quanto-sono-grandi>
Non esiste un elenco pubblico e ufficiale dei data center italiani. Le informazioni disponibili vengono dall'Osservatorio sui data center del Politecnico di Milano, che li censisce da alcuni anni, e dal gestore della rete elettrica.

Secondo il Politecnico, nella Città metropolitana di Milano sono attivi una trentina di data center, circa due su tre di quelli lombardi, e l'area milanese concentra circa due terzi della potenza informatica installata in Italia. Il gestore della rete, in un'audizione regionale riportata dalla stampa, ha contato in Lombardia una quindicina di data center «grandi» in esercizio, con una potenza complessiva sotto un gigawatt#footnote[Politecnico di Milano, comunicato del 27 febbraio 2026 sui dati dell'Osservatorio Data Center (33 impianti attivi nella Città metropolitana su 49 in Lombardia); Osservatorio Data Center, presentazione del 13 ottobre 2026 (414 MW su 609 in Italia a fine 2025); Terna in audizione regionale, riportata da Il Giorno il 3 novembre 2026.]. I due conteggi non si confrontano: usano criteri diversi per decidere che cosa sia un data center e quando sia «grande».

Le cifre sulla potenza installata cambiano da una fonte all'altra e da un anno all'altro, perché misurano grandezze diverse (potenza dei computer, potenza allacciata) su territori diversi (Comune, Città metropolitana, regione), come spiega il capitolo 4. Non permettono di dire con precisione quanto sia cresciuto il settore negli ultimi anni. Danno però un'idea chiara della scala: oggi, nell'area milanese, la capacità installata si misura in alcune centinaia di megawatt, mentre le richieste di allacciamento per nuovi impianti si misurano in decine di gigawatt.

Il dato più interessante riguarda la taglia. Gli impianti attivi intorno a Milano hanno in media una potenza sotto i dieci megawatt; quelli in costruzione vanno da qualche decina a una sessantina di megawatt; quelli in valutazione arrivano fino a qualche centinaio. È questo passaggio, da molti impianti medi a pochi campus molto grandi, che spiega una parte del cambiamento del dibattito: un edificio da pochi megawatt in una zona industriale della città non pone gli stessi problemi di rete, di suolo e di acqua di un campus da centinaia di megawatt in campagna.

== Dove stanno, e chi li gestisce
<dove-stanno-e-chi-li-gestisce>
I data center attivi stanno soprattutto in città e nella prima cintura, in aree industriali o terziarie già costruite. I nuovi progetti, invece, si raccolgono in tre direzioni: il sud di Milano fino al Pavese, l'ovest milanese e il Lodigiano lungo la via Emilia. Perché proprio lì le fonti non lo spiegano: probabilmente contano la vicinanza alle linee elettriche ad alta tensione e alle reti di telecomunicazione, la disponibilità di grandi lotti e il loro prezzo, ma nessuno studio lo ha verificato.

Chi gestisce questi impianti? Il mercato milanese comprende i tre tipi descritti nel capitolo 1: aziende che affittano spazi e servizi a molti clienti, grandi fornitori di servizi cloud che costruiscono per sé, e data center aziendali di banche, assicurazioni e altre imprese. Tra gli operatori presenti con impianti o progetti nell'area figurano grandi gruppi internazionali, come Microsoft, Amazon, Equinix, Vantage ed EdgeConneX, e operatori italiani, come Retelit. Nessuna fonte, però, offre una mappa completa di chi gestisce quali impianti attivi.

== Un impianto da vicino
<un-impianto-da-vicino>
La direttiva europea sull'efficienza energetica obbliga i gestori dei data center più grandi a comunicare ogni anno i propri consumi (capitolo 10). I dati dei singoli impianti restano per lo più riservati. Microsoft, però, ha pubblicato la propria dichiarazione per un data center nel Comune di Milano, chiamato MILESG1: è, tra le fonti raccolte, l'unico impianto lombardo con consumi misurati e pubblici#footnote[Microsoft, dichiarazione per la direttiva europea sull'efficienza energetica relativa al 2025, data center MILESG1, pubblicata nel maggio 2026. La media mondiale del PUE è quella dell'indagine annuale dell'Uptime Institute del 2025.].

#strong[Che cos'è.] È un impianto di tipo aziendale, in funzione dalla fine del 2022, con sale per i computer di circa cinquemila metri quadrati. Non è un campus: è più piccolo dei grandi progetti di cui si discute. La potenza installata non è dichiarata.

#strong[Quanta energia usa.] Nel 2025 ha consumato alcune decine di gigawattora di elettricità. Il suo PUE, il rapporto tra l'energia totale e quella dei computer (capitolo 3), è di circa 1,2: per ogni cento kilowattora che arrivano ai computer, se ne spendono meno di una ventina per raffreddamento, perdite e servizi. È un valore buono, migliore della media dichiarata dai data center nel mondo, che si aggira intorno a 1,5.

#strong[Quanta acqua usa.] Ha ricevuto poche migliaia di metri cubi d'acqua in un anno, tutta dall'acquedotto. Rapportata all'energia dei computer, è poca acqua: meno di un decimo di litro per kilowattora. Non è dichiarato con quale tecnologia si raffreddi, e la misura riguarda l'acqua in ingresso, non quella consumata: non si può quindi confrontare direttamente con gli indicatori degli studi citati nel capitolo 6.

#strong[I motori di emergenza.] I gruppi elettrogeni hanno prodotto nell'anno una quota minima dell'energia del sito, circa un quattrocentesimo. Non sono dichiarate le ore di funzionamento né il numero dei motori.

#strong[Da dove viene l'energia.] Quasi tutta l'elettricità consumata è coperta da contratti di acquisto a lungo termine con produttori di energia rinnovabile, senza certificati di origine e con una parte minima prodotta nel sito. Come spiega il capitolo 8, questa scelta è diversa dall'acquisto di semplici certificati, ma da sola non dice se gli impianti finanziati siano nuovi. La dichiarazione non riporta le emissioni.

#strong[Il calore.] Il calore di scarto non viene recuperato.

Il caso mostra che cosa si può sapere quando un gestore pubblica i dati previsti dalla direttiva: abbastanza per capire l'efficienza di un impianto, non abbastanza per valutarne tutti gli effetti. Mancano la tecnologia di raffreddamento, la potenza, le ore dei motori e le emissioni. E soprattutto è un solo impianto, più piccolo dei campus in progetto: non dice come si comporteranno quelli.

== Il calore di un data center esistente
<il-calore-di-un-data-center-esistente>
Un altro impianto già in funzione è al centro dell'unico progetto milanese di recupero del calore annunciato come avviato: il data center Avalon 3 di Retelit, nella zona sud-ovest della città. Secondo l'annuncio congiunto di Retelit e A2A del 2024, dal 2026 avrebbe ceduto parte del proprio calore alla rete di teleriscaldamento cittadina, abbastanza per scaldare circa un migliaio di famiglie in più#footnote[A2A e Retelit, comunicato congiunto dell'agosto 2024 sul data center Avalon 3, nel Municipio 6 di Milano.]. Una conferma dell'avvio non è stata trovata. È comunque un esempio di come gli impianti esistenti, più vicini alle case e alle reti di teleriscaldamento dei grandi campus di campagna, possano essere i candidati più semplici al recupero del calore.

== Che cosa non si sa
<che-cosa-non-si-sa>
Il paradosso di questo capitolo è che si sa meno degli impianti esistenti che di alcuni progetti futuri. Per costruire un nuovo campus i proponenti devono depositare documenti dettagliati presso il Ministero dell'Ambiente; per gli impianti già in funzione non c'è un obbligo di pubblicazione paragonabile, e i dati della direttiva europea, dove ci sono, restano per lo più riservati. Non si conoscono, per esempio, quanta elettricità e quanta acqua consumino in tutto i data center milanesi, quanti motori di emergenza abbiano e quante ore li facciano funzionare, quanto calore disperdano. Una banca dati pubblica degli impianti esistenti, con consumi e caratteristiche, sarebbe il primo strumento per discutere dei nuovi.

== In breve
<in-breve>
- L'area milanese concentra circa due terzi della capacità italiana dei data center, con una trentina di impianti attivi nella Città metropolitana.
- Gli impianti esistenti sono in media di pochi megawatt, in città o nella prima cintura; quelli in progetto sono molto più grandi e spesso in campagna.
- Le cifre sulla potenza installata cambiano da fonte a fonte e non permettono di misurare con precisione la crescita.
- L'unico impianto milanese con consumi pubblici, un data center Microsoft in città, mostra un'efficienza buona, poca acqua di acquedotto ed energia coperta quasi tutta da contratti rinnovabili; non dice nulla dei campus futuri.
- Degli impianti esistenti si sa meno che di alcuni progetti: manca una banca dati pubblica.

