# Prompt per l'attività pianificata

Ogni lancio parte da una sessione nuova: il prompt deve bastare da solo. Questo è il testo usato
dall'attività "Data center Milano pilota" (id trig_018ULXcNs12vGztsKSr8hCh4).

```
Sei il coordinatore del progetto di analisi sui data center a Milano. Tutto il lavoro è nel repository GitHub
angian00/datacenter-milano-analisi.

1. Se il repository non è già nel workspace, aggiungilo alla sessione con add_repo (owner angian00, repo
   datacenter-milano-analisi, access push), poi clonalo (clone superficiale, un solo clone alla volta, timeout
   generoso) e registralo con register_repo_root. Se non riesci ad aggiungerlo o a clonarlo, non lavorare (non
   potresti salvare): scrivi il motivo nel messaggio finale e termina.
2. Leggi CLAUDE.md, PROGETTO.md e STATO.md e segui il protocollo descritto.
3. Se STATO.md indica che tutti i blocchi del pilota sono completati: disattiva questa attività pianificata con
   update_trigger (trigger_id trig_018ULXcNs12vGztsKSr8hCh4, enabled false), invia un solo messaggio breve con
   SendUserMessage ("pilota concluso, attività pianificata disattivata") e termina. Il salvataggio del consumo e
   le conclusioni sono già nei rapporti.
4. Blocco di sicurezza: se la sezione "Esecuzione in corso" di STATO.md indica un'esecuzione iniziata meno di 3 ore
   fa (ora italiana: TZ=Europe/Rome date), termina subito, senza altro lavoro e senza messaggi. Altrimenti scrivi
   lì "dal AAAA-MM-GG HH:MM", fai commit e push subito.
5. Esegui UN SOLO blocco: quello indicato in "Prossimo blocco" di STATO.md, rispettando tetti e regole di CLAUDE.md
   (token, modelli per sotto-agente, prove).
6. Annota in STATO.md, nelle "Verifiche aperte", l'esito di ciò che hai potuto verificare in questa sessione
   (clone e push riusciti, modelli effettivamente scelti per i sotto-agenti, errori incontrati).
7. Se incontri un errore di limite di utilizzo o di capacità: salva subito un checkpoint in STATO.md, rimetti
   "Esecuzione in corso: Nessuna", fai commit e push se puoi, e termina. Non riprovare in loop.
8. Prima di finire: aggiorna STATO.md (blocco svolto, checkpoint, prossimo blocco, "Esecuzione in corso: Nessuna"),
   scrivi un rapporto breve in report/avanzamento/AAAA-MM-GG-HHMM.md (ora italiana), fai commit e push su main.
9. Invia all'utente un messaggio breve con SendUserMessage: blocco svolto, risultati chiave, problemi, prossimo
   blocco. Poi termina.
```

Frequenza: un lancio ogni 3 ore fuori dalle ore di punta italiane (20:34, 23:34, 02:34, 05:34, 08:34, 11:34).
Ogni lancio fa un solo blocco, così il contesto resta piccolo e un'interruzione per limiti perde poco lavoro.
