#import "/libro/typst/stile.typ": *
#capitolo("Capitolo 8", "Clima")
Un data center non ha ciminiere, ma contribuisce alle emissioni di gas serra in più modi. Il principale è indiretto: l'elettricità che usa viene in parte da centrali a gas e ad altri combustibili fossili. Poi ci sono i motori di emergenza, i gas refrigeranti degli impianti di raffreddamento e le emissioni «incorporate», quelle prodotte per costruire l'edificio e fabbricare i computer. Questo capitolo le passa in rassegna e racconta il disaccordo più acceso: se comprare energia rinnovabile con un contratto basti a dire che un data center non emette.

== L'elettricità
<lelettricità>
In Italia circa metà dell'elettricità prodotta viene da fonti rinnovabili; il resto soprattutto da centrali a gas. ISPRA, l'istituto nazionale per l'ambiente, calcola ogni anno quanta anidride carbonica viene emessa in media per ogni kilowattora consumato. Moltiplicando questo valore per il consumo di un data center si ottiene una stima delle sue emissioni dovute all'elettricità.

Per il grande sito ipotetico del capitolo 5, il risultato è di qualche decina di migliaia di tonnellate di anidride carbonica l'anno nel caso centrale, circa un millesimo e mezzo delle emissioni dell'elettricità italiana#footnote[Calcolo con il fattore medio ISPRA dell'elettricità consumata in Italia nel 2024 e 2025: circa 82.000-85.000 tonnellate l'anno nel caso centrale, su circa 56 milioni di tonnellate emesse per l'elettricità italiana nel 2024.]. Ma con le ipotesi più favorevoli e più pesanti il valore si divide o si moltiplica per alcune volte, come il consumo da cui deriva.

Questo calcolo ha un limite importante: usa la #strong[media] delle emissioni della rete. Un carico nuovo, però, non si alimenta «in media»: la domanda è quali centrali si accendono o quali impianti si costruiscono per servirlo. Se la nuova produzione rinnovabile va a coprire il consumo dei data center invece di sostituire le centrali a gas, la riduzione delle emissioni del Paese rallenta. Questa grandezza, che gli esperti chiamano fattore «marginale», è la più adatta alla domanda, ma per l'Italia esiste una sola stima accademica, su dati di diversi anni fa.

== Contratti e certificati: si possono «cancellare» le emissioni?
<contratti-e-certificati-si-possono-cancellare-le-emissioni>
Molti operatori dichiarano che i loro data center funzionano con il cento per cento di energia rinnovabile. Lo fanno in due modi.

- Con le #strong[garanzie d'origine]: certificati che attestano che una certa quantità di energia è stata prodotta da fonti rinnovabili da qualche parte. Si comprano separatamente dall'energia e possono venire da impianti esistenti da anni.
- Con i #strong[contratti di acquisto a lungo termine] (in inglese PPA): accordi pluriennali con un produttore, spesso per l'energia di un impianto specifico, a volte nuovo.

Come spiega il capitolo 4, lo standard internazionale per i bilanci delle aziende prevede due conti. Con il metodo di mercato, che tiene conto di certificati e contratti, le emissioni possono scendere quasi a zero; con quello per localizzazione restano quelle della rete. Le due cifre non si sottraggono.

#figure(image("/guida/grafici/cap8_conti.png", width: 100.0%, alt: "Figura 8.1. I due modi di contare le emissioni dell’elettricità di un data center: per localizzazione e di mercato. Schema senza valori."),
  caption: [
    Figura 8.1. I due modi di contare le emissioni dell'elettricità di un data center: per localizzazione e di mercato. Schema senza valori.
  ]
)

#strong[Chi difende i contratti] sostiene che rendono tracciabile l'origine dell'energia, permettono alle aziende di segnalare una domanda di energia pulita e, quando riguardano impianti nuovi, li fanno costruire: senza un acquirente sicuro molti impianti eolici e solari non troverebbero finanziamenti.

#strong[Chi li critica] cita una rassegna di studi pubblicata su una rivista scientifica: i certificati comprati su base annua non producono riduzioni significative, perché finanziano soprattutto impianti che sarebbero stati costruiti comunque. Riduzioni vere si ottengono, secondo la stessa rassegna, con contratti per impianti nuovi e con un abbinamento ora per ora tra consumo e produzione#footnote[Langer e coautori, «Does the purchase of voluntary renewable energy certificates lead to emission reductions?», Journal of Cleaner Production, vol.~478 (rassegna di otto studi modellistici).].

Le due posizioni concordano su un punto: l'effetto dipende dal fatto che i contratti facciano nascere impianti in più, la cosiddetta #strong[addizionalità]. Il disaccordo è su quanto spesso questo succeda nei contratti reali, e nessuna fonte lo misura per l'Italia. Le regole internazionali sono in revisione: alla fine del 2026 la discussione non si era ancora conclusa.

Un caso milanese aiuta a capire. Microsoft ha dichiarato che nel 2025 il suo data center già attivo a Milano ha coperto quasi tutta l'elettricità con contratti di acquisto a lungo termine, senza garanzie d'origine. È una scelta diversa dai semplici certificati, ma la dichiarazione non riporta le emissioni né dice se gli impianti siano nuovi (vedi il capitolo 11). Anche il requisito lombardo, che secondo la stampa chiede almeno il sessanta per cento di energia rinnovabile, ammette le garanzie d'origine.

== I motori di emergenza
<i-motori-di-emergenza>
Ogni data center ha gruppi elettrogeni a gasolio che si accendono se manca la corrente e, per non arrugginire, durante prove periodiche: brevi prove mensili e prove più lunghe una volta l'anno. Un grande sito può averne decine.

Per l'anidride carbonica il loro peso è piccolo: dai documenti di tre progetti milanesi si ricava, per le sole prove di manutenzione, al massimo qualche centinaio di tonnellate l'anno per sito, meno dell'uno per cento delle emissioni dovute all'elettricità#footnote[Calcolo dai litri di gasolio dichiarati negli studi preliminari dei progetti MIL03 e MIL04 di Microsoft e ML9 di Equinix, con la densità massima del gasolio fissata dalla direttiva 98/70/CE e il fattore di emissione nazionale: al più circa 100-315 tonnellate l'anno.]. Restano fuori le emergenze vere, che nessuno può prevedere.

Più rilevanti, per chi abita vicino, sono gli inquinanti locali, come gli ossidi di azoto e le polveri. I progetti dichiarano catalizzatori che riducono gli ossidi di azoto di gran parte, e alcuni prevedono di usare, invece del gasolio, un olio vegetale trattato. Legambiente Lombardia chiede di sostituire i motori diesel con impianti fotovoltaici e batterie; alcuni comitati chiedono studi sulla diffusione degli inquinanti per diversi chilometri intorno ai siti e sull'effetto cumulato dei progetti vicini. Le ore di funzionamento sono dichiarate dai proponenti, non fissate dalle autorizzazioni lette, e nessuna fonte valuta se batterie e pannelli possano davvero sostituire i motori in un impianto di decine di megawatt.

Le regole lombarde fissano quale autorizzazione serve in base alle ore di funzionamento e alla potenza termica complessiva dei motori: sotto certe soglie basta un'autorizzazione generale, sopra serve un'autorizzazione ambientale più impegnativa (capitolo 10).

== Refrigeranti, edifici, computer
<refrigeranti-edifici-computer>
#strong[Gas refrigeranti.] Gli impianti di raffreddamento usano gas che, se dispersi, scaldano il clima molto più dell'anidride carbonica. Un regolamento europeo del 2024 ne prevede l'eliminazione progressiva entro il 2050 e, dal 2027, vieta di mettere in commercio i refrigeratori più grandi che usano i gas più dannosi. Quanto pesino oggi le perdite dei data center italiani non è noto.

#strong[Edifici e computer.] Costruire un data center e fabbricare i server produce emissioni prima ancora che l'impianto si accenda. Le poche stime disponibili, una di un'azienda produttrice per i propri computer e una di una ricerca universitaria americana per un edificio, indicano che sul ciclo di vita pesano molto meno dell'elettricità consumata negli anni: l'edificio ne vale una piccola frazione, i computer di più, soprattutto se si sostituiscono spesso.

== Un sito o l'insieme?
<un-sito-o-linsieme>
Sul peso complessivo dei data center sul bilancio climatico le posizioni sembrano opposte, ma guardano a cose diverse.

#strong[Chi lo ritiene contenuto] osserva che un singolo grande sito vale circa un millesimo e mezzo delle emissioni elettriche italiane, che metà dell'elettricità è già rinnovabile e che le emissioni incorporate pesano poco.

#strong[Chi lo ritiene rilevante] ricorda che i siti non sono uno solo: se si realizzassero i consumi previsti dal gestore della rete per il 2030, a parità di mix varrebbero qualche punto percentuale delle emissioni attuali dell'elettricità, in una regione che deve ancora ridurre molto le proprie emissioni per i suoi obiettivi al 2030. E un carico nuovo può rallentare l'uscita dai fossili.

Entrambe hanno ragione rispetto al proprio termine di confronto: un sito è piccolo, l'insieme previsto no. Il punto più forte della seconda posizione, l'effetto di un nuovo carico sulla transizione energetica, è proprio quello che nessuno ha ancora misurato.

== In breve
<in-breve>
- La gran parte delle emissioni di un data center viene dall'elettricità; quanto, dipende da come è prodotta e dal consumo.
- Le stime usano le emissioni medie della rete, che non dicono quali centrali servono davvero un carico nuovo.
- Certificati e contratti riducono le emissioni «sulla carta»; nel mondo reale solo se fanno costruire impianti rinnovabili in più, e su questo il disaccordo resta aperto.
- I motori di emergenza pesano poco sull'anidride carbonica ma contano per l'aria locale; i gas refrigeranti sono in via di eliminazione.
- Un sito è piccolo rispetto al Paese, l'insieme dei progetti previsti no.

