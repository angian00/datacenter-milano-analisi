# Domini web rifiutati dal sistema di permessi

Elenco dei domini che i lanci pianificati non hanno potuto leggere (WebFetch respinto: permesso non concesso, `PROVENANCE_REQUIRED` o limite del server). Serve all'utente per approvarli in blocco e ai lanci per non ripetere tentativi inutili.

## Come si usa

- Utente: approvare (con "consenti sempre") o aggiungere una regola `WebFetch(domain:...)` per i domini della tabella, poi cambiare lo stato in `approvato` (o dirlo in chat).
- Lanci: se un WebFetch viene respinto, aggiungere qui il dominio (una riga, con data, ID fonte e punto aperto collegato) senza aggirare il rifiuto. Non ritentare i domini con stato `da approvare`; riprovare solo quelli `approvato`.
- Se il rifiuto è `PROVENANCE_REQUIRED`, ottenere prima l'URL da una WebSearch (gli URL usciti dalla ricerca vengono accettati più spesso) e poi riprovare una volta.

## Prova in sessione interattiva (2026-12-05)

L'utente ha concesso il permesso di provare tutti i domini dalla sessione interattiva. Esito della richiesta alla pagina principale nell'ultima colonna. Nei lanci pianificati i permessi restano quelli di prima: lo stato «da approvare» vale per loro. Non si ritenta un 403 cambiando l'intestazione del client (respinto dal controllo dei permessi come aggiramento).

## Elenco (aggiornato 2026-12-04, ricostruito da STATO.md, APERTI.md e rapporti di avanzamento)

| Dominio | Rifiuto osservato | Fonti / punti collegati | Stato |
|---|---|---|---|
| eur-lex.europa.eu | permesso non concesso; a volte solo metadati | direttiva 2023/1791, GDPR, Reg. 2024/573 (gas fluorurati), Reg. 2024/1364; A018, capitoli 1, 2, 6 | da approvare; 2026-12-05 interattivo: risponde (200) |
| boe.es | permesso non concesso | F008 (copia del Reg. 2024/1364) | da approvare; 2026-12-05 interattivo: risponde (200) |
| data.consilium.europa.eu | permesso non concesso (tra i tre domini di A018) | F073; A018 | da approvare; 2026-12-05 interattivo: risponde (200) |
| www.arera.it | permesso non concesso (tra i domini di A018) | F062, F067; A018 | da approvare; 2026-12-05 interattivo: risponde (200) |
| download.terna.it | permesso non concesso (tra i domini di A018) | F069; A018 | da approvare; 2026-12-05 interattivo: radice 403; il PDF F069 si legge con WebFetch |
| www.terna.it (con www) | rifiutato; l'URL senza www da WebSearch ha funzionato | Piano di sviluppo | da approvare; 2026-12-05 interattivo: risponde (200) |
| arxiv.org | permesso non concesso | F117, F128, F129; A037 | da approvare; 2026-12-05 interattivo: risponde (200) |
| www.iso.org | permesso non concesso | ISO/IEC 30134-9; capitolo 4, A0xx su "prelievo" | da approvare; 2026-12-05 interattivo: 403 |
| www.normattiva.it | permesso non concesso | testi di legge, capitolo 8 | da approvare; 2026-12-05 interattivo: risponde (200) |
| www.gazzettaufficiale.it | PDF rifiutato | DL 21/2026 e altri testi GU | da approvare; 2026-12-05 interattivo: risponde (200) |
| www.brocardi.it | `PROVENANCE_REQUIRED` | art. 104 D.lgs. 152/2006 (acqua) | da approvare; 2026-12-05 interattivo: risponde (200) |
| iea.org / iea-4e.org | pagine rifiutate o solo metadati; letto il PDF | F001, tabelle IEA-4E | da approvare; 2026-12-05 interattivo: iea.org 403, iea-4e.org 200 |
| uptimeinstitute.com | pagina Tier bloccata | capitolo 1 | da approvare; 2026-12-05 interattivo: risponde (200) |
| www.mase.gov.it | `client_error` sul PDF del PNIEC e sul documento 1170476 | capitolo 6 | da verificare (può non essere un permesso); 2026-12-05 interattivo: risponde (200) |
| normelombardia.consiglio.regione.lombardia.it | richiesta rifiutata | capitolo 8, leggi regionali | da verificare; 2026-12-05 interattivo: risponde (200) |
| publications.jrc.ec.europa.eu | rifiutato dal server (JRC136986) | capitolo 4 | da verificare (può essere il server); 2026-12-05 interattivo: risponde (200) |
| www.sbircialanotizia.it | `PROVENANCE_REQUIRED` (2026-12-04) | F021; A005, capitolo 6 | da approvare; 2026-12-05 interattivo: risponde (200) |
| www.aib-net.org | `PROVENANCE_REQUIRED` (2026-12-04) | F151 (mix residuo); capitolo 6 | da approvare; 2026-12-05 interattivo: risponde (200) |
| www.legislazionetecnica.it | `robots_disallowed` (2026-12-04) | circolare 2/E (F162); A048 | da verificare (non è un permesso; non aggirare); 2026-12-05 interattivo: risponde (200) |
| www.agenziaentrate.gov.it | `client_error` (2026-12-04) | circolare 2/E (F162); A048 | da verificare; 2026-12-05 interattivo: risponde (200) |
| goodjobsfirst.org | `client_error` (2026-12-04) | F160; A047 | da verificare; 2026-12-05 interattivo: 403 |
| turnerandtownsend.com | `client_error` (2026-12-04) | indice dei costi; capitolo 7 | da verificare; 2026-12-05 interattivo: risponde (200) |
| www.nber.org (PDF w35194) | `client_error` (2026-12-04) | F158 | da verificare; 2026-12-05 interattivo: risponde (200) |
| www.fiscooggi.it | `client_error` (2026-12-04) | imbullonati; A048 | da verificare; 2026-12-05 interattivo: risponde (200) |
| documenti.camera.it / temi.camera.it | `client_error` e `SERVER_ERROR` (2026-12-04) | dossier DL 21/2026; capitoli 7, 8 | da verificare; 2026-12-05 interattivo: documenti 403, temi 200 |
| biblus.acca.it | `PROVENANCE_REQUIRED` (2026-12-04, C7.4) | F162; A053 | da approvare; 2026-12-05 interattivo: risponde (200) |
| www.fondazioneifel.it | `PROVENANCE_REQUIRED` (2026-12-04, C7.4) | imbullonati, IMU; A053 | da approvare; 2026-12-05 interattivo: risponde (200) |
| www.snpambiente.it (PDF del rapporto completo) | `client_error` (2026-12-04, C5.1); la sintesi sullo stesso sito è stata letta | rapporto consumo di suolo 2025; A055 | da verificare; 2026-12-05 interattivo: risponde (200) |
| va.mite.gov.it (pagine e file del portale VIA) | `client_error` (2026-12-04, C5.2); in blocchi precedenti alcuni file erano leggibili (F182) | fascicoli MASE 8791, 10977, 11503, 11715; A056 | da verificare (non è un permesso); 2026-12-05 interattivo: risponde (200) |
| pubblicazioniweb.consiglio.regione.lombardia.it | «Request Rejected» (2026-12-04, C9.1) | modifiche alla legge regionale; A005, A015 | da verificare (non aggirare); 2026-12-05 interattivo: risponde (200) |
| www.consiglio.regione.lombardia.it | `robots_disallowed` (2026-12-04, C9.1) | PDL 150; A005 | da verificare (non è un permesso; non aggirare); 2026-12-05 interattivo: risponde (200); robots resta da rispettare |
| startupitalia.eu | `client_error` (2026-12-04, C9.1) | caso Cederna; A061 | da verificare; 2026-12-05 interattivo: 403 |
| pgt.comune.milano.it e www.comune.milano.it (pagine /en/w/) | `client_error` (2026-12-04, C9.2); alcuni PDF su www.comune.milano.it sono leggibili | PGT, lavori del Consiglio; A061 | da verificare; 2026-12-05 interattivo: 403 (anche www.comune.milano.it) |
| www.regione.piemonte.it (PDF del Bollettino ufficiale) | `ROBOTS_UNREACHABLE` (2026-12-05, C10.2) | P017; capitolo 10 | da verificare (non è un permesso; non aggirare); 2026-12-05 interattivo: risponde (200); robots resta da rispettare |
| clok.uclan.ac.uk | pagina bloccata dal sistema anti-bot, «Access Denied» (2026-12-05, C11.1) | articolo su PUE/WUE; A030 | da verificare (non è un permesso; non aggirare); 2026-12-05 interattivo: risponde (200) alla radice; l'articolo era bloccato da anti-bot |

Nota: l'elenco è ricostruito dalle note dei rapporti, non da un registro dei rifiuti; alcuni domini potrebbero mancare e alcuni nomi esatti (per esempio il sito IEA-4E) vanno confermati al prossimo rifiuto.
