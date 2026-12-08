# Data center a Milano. Una guida per orientarsi

Indice ragionato della guida (proposta del 2026-12-08). La guida è una versione breve e discorsiva del libro «Data center in Italia e a Milano»: pochi numeri, poche note, qualche figura che spiega. Si basa sugli stessi materiali (capitoli in `report/`, schede in `fonti/schede/`, figure in `report/grafici/`), senza ricerche nuove. Per ogni capitolo: che cosa racconta, da quali capitoli del libro prende il materiale, quali figure sono previste e una lunghezza indicativa.

Lunghezza complessiva indicativa: 18.000-22.000 parole, circa un terzo del libro.

---

## Introduzione. Perché se ne parla

Che cosa ha portato i data center dalle periferie industriali ai consigli comunali, che cosa è in gioco, perché è difficile farsi un'opinione e come usare la guida.

- Dal libro: introduzione, capitolo 12.
- Figure: nessuna.
- Lunghezza: 1.500 parole.

## 1. Che cos'è un data center

L'edificio e ciò che contiene: sale dei server, alimentazione, batterie e gruppi elettrogeni, raffreddamento, connessioni. I tipi principali: il data center di un'azienda per sé, quello che affitta spazi a molti clienti (colocation), i grandi campus dei fornitori di cloud (hyperscale) e i piccoli impianti vicini agli utenti (edge). Che cosa consuma energia, e perché il raffreddamento conta quasi quanto i computer. Che cosa vuol dire «ridondanza» e perché un data center ha sempre motori di riserva.

- Dal libro: capitolo 1.
- Figure: schema delle componenti (da `cap1_componenti.png`, semplificato).
- Lunghezza: 1.800 parole.

## 2. Contesto e storia: perché si costruiscono, e perché qui

Il cloud, l'intelligenza artificiale e la richiesta di tenere i dati in Italia o in Europa. Perché Milano: le reti di telecomunicazione, i clienti, la rete elettrica; e perché la concentrazione milanese è più facile da descrivere che da spiegare. Gli ultimi anni in breve: la corsa alle richieste di allacciamento alla rete, i primi grandi campus fuori città, le proteste locali, la legge regionale del 2026 e le sue modifiche, il caso dell'ex cotonificio Cederna.

- Dal libro: capitoli 2, 5 (cronologia), 9.
- Figure: linea del tempo 2024-2026 degli eventi principali (nuova, dagli eventi già nel libro: atti regionali, provvedimenti nazionali ed europei, prese di posizione).
- Lunghezza: 2.200 parole.

## 3. Le parole per capire

Un glossario ragionato, raccontato e non in ordine alfabetico: potenza IT e potenza di allacciamento; PUE (quanta energia va ai computer e quanta al resto) e WUE (quanta acqua per unità di energia); megawatt e megawattora; raffreddamento ad aria, evaporativo, a liquido; gruppi elettrogeni e gasolio; Scope 1, 2 e 3; contratti di acquisto di energia rinnovabile (PPA) e garanzie d'origine; VIA, verifica di assoggettabilità, AIA, procedimento unico; Tier e ridondanza N+1. In fondo, una tabella di consultazione rapida con le sigle.

- Dal libro: capitoli 1, 3, 4, 6, 8.
- Figure: tabella delle sigle.
- Lunghezza: 2.000 parole.

## 4. Attenzione alle misure

Il capitolo «di metodo», senza tecnicismi. Potenza ed energia non sono la stessa cosa. Una richiesta di allacciamento non è un impianto, e un impianto non consuma sempre la potenza che ha chiesto. Prelevare acqua non è consumarla. Le emissioni dell'elettricità si contano in due modi, e i risultati sono molto diversi. Un investimento annunciato non è un investimento fatto. Ogni numero ha senso solo se confrontato con qualcosa: la città, la regione, la rete. Che cosa chiedere a un numero prima di crederci.

- Dal libro: capitoli 1 (§1.5), 2 (§2.2), 8 (§8.2), 12 (§12.2).
- Figure: schema delle potenze, dalla rete alla sala dei server (da `cap1_potenze.png`); schema prelievo, consumo e scarico dell'acqua (da `cap4_grandezze.png`).
- Lunghezza: 1.800 parole.

## 5. Elettricità e rete

Quanta elettricità usa un grande data center, a che cosa può essere paragonata e perché il punto critico non è tanto l'energia di un anno quanto la potenza da garantire in ogni momento in un punto preciso della rete. Chi costruisce le linee e le cabine, e chi le paga. Le richieste di allacciamento in Lombardia e la nuova regola per non tenere occupata la rete con richieste che non si realizzano.

- Dal libro: capitoli 3, 11 (§11.3-11.4), 8 (§8.7).
- Figure: richieste di allacciamento per stadio della pratica (da `cap3_connessioni.png`, semplificata).
- Lunghezza: 1.800 parole.

## 6. Acqua e calore

Perché i data center si raffreddano, e come: le tecnologie che consumano più elettricità e meno acqua, e viceversa. L'acqua di falda in Lombardia, i pozzi e la restituzione dell'acqua scaldata. Il calore di scarto: perché a Milano si parla di usarlo per il teleriscaldamento, e che cosa lo rende difficile.

- Dal libro: capitoli 4, 11 (§11.5).
- Figure: scambio tra elettricità e acqua per tecnologia di raffreddamento (da `cap4_wue.png`, senza valori); temperature del calore di scarto e delle reti di teleriscaldamento (da `cap4_temperature.png`).
- Lunghezza: 1.800 parole.

## 7. Suolo, paesaggio, vicinato

Dove si costruisce: aree dismesse, aree industriali, terreni agricoli. Perché il suolo agricolo è il punto più conteso nel sud di Milano e nel Pavese. Gli effetti di vicinato: rumore dei motori e degli impianti di raffreddamento, traffico di cantiere, nuove linee elettriche. La differenza tra valutare un progetto alla volta e valutarne molti vicini insieme.

- Dal libro: capitolo 5.
- Figure: nessuna nuova; eventualmente la cartina delle province (da `cap9_province.png`, senza valori).
- Lunghezza: 1.500 parole.

## 8. Clima

Da dove vengono le emissioni di un data center: l'elettricità, i motori di emergenza, i gas refrigeranti, la costruzione dell'edificio e dei server. Che cosa cambia se l'operatore compra energia rinnovabile con un contratto, e perché su questo il disaccordo è anche di principio. Quanto pesa un sito rispetto alle emissioni italiane, detto in modo qualitativo.

- Dal libro: capitolo 6.
- Figure: i due modi di contare le emissioni dell'elettricità (da `cap6_conti.png`, come schema).
- Lunghezza: 1.500 parole.

## 9. Economia e lavoro

Investimenti, posti di lavoro (molti in cantiere, pochi in esercizio), entrate per i Comuni, oneri e compensazioni. Perché gran parte di queste cifre viene da chi propone i progetti, e che cosa dicono gli studi indipendenti sugli effetti locali.

- Dal libro: capitolo 7.
- Figure: lavoro in cantiere e in esercizio (da `cap7_lavoro.png`, come schema).
- Lunghezza: 1.400 parole.

## 10. Le regole

Chi decide che cosa: Unione europea (efficienza energetica e obblighi di comunicazione dei dati), Stato (valutazioni ambientali, procedimento unico, interesse strategico nazionale), Regione Lombardia (la legge del 2026, le delibere, le modifiche di novembre), Città metropolitana e Comuni (piani urbanistici). Il dibattito: semplificare per attrarre investimenti o regolare più strettamente.

- Dal libro: capitoli 8, 5 (§5.4), 9 (§9.4).
- Figure: chi decide, per livello di governo (da `cap8_competenze.png`); linea del tempo degli atti (da `cap8_atti.png`, semplificata).
- Lunghezza: 2.000 parole.

## 11. Quello che c'è già

I data center oggi attivi a Milano e dintorni: quanti sono più o meno, chi li gestisce, dove stanno. Un caso documentato da vicino: il sito Microsoft della regione cloud italiana, l'unico in Lombardia di cui l'operatore ha pubblicato misure di consumo di energia e acqua secondo la direttiva europea.

- Dal libro: capitoli 9 (§9.1, §9.3), 4 (§4.4), 6.
- Figure: nessuna nuova.
- Lunghezza: 1.500 parole.

## 12. Due progetti da vicino

Due progetti scelti perché hanno documenti pubblici del proponente depositati presso il Ministero dell'Ambiente, con dati su acqua, motori di emergenza e impianti: il campus Microsoft di Peschiera Borromeo (MIL04) e il data center Equinix ML9 di Settimo Milanese. Per ciascuno: dove, che cosa, a che punto è, che cosa dichiara, che cosa resta da sapere. Scelta provvisoria, da confermare dopo una verifica dei dati disponibili: l'alternativa è il campus Microsoft di Bornasco (MIL05-MIL06).

- Dal libro: capitoli 10, 4 (§4.4), 6 (§6.5), schede F142, F259, F260.
- Figure: scheda di sintesi affiancata dei due progetti (tabella impaginata).
- Lunghezza: 2.000 parole.

## Per chiudere. Le domande da fare

Dove il disaccordo è di fatto e si chiuderebbe con dati migliori, dove è di valore e spetta a una scelta pubblica. Una lista di domande che un cittadino, un consigliere comunale o un giornalista possono fare davanti a un nuovo progetto.

- Dal libro: capitolo 12 (§12.4-12.6).
- Figure: nessuna.
- Lunghezza: 1.200 parole.

## Per saperne di più

Una pagina di letture consigliate (fonti primarie e accessibili tra quelle del libro) e il rimando al libro completo per chi vuole i numeri e le fonti.
