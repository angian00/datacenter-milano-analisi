# Prompt per l'attività pianificata

Ogni lancio parte da una sessione nuova: il prompt deve bastare da solo. Questo è il testo usato
dall'attività "Data center Milano pilota".

```
Sei il coordinatore del progetto di analisi sui data center a Milano. Tutto il lavoro è nel repository GitHub
angian00/datacenter-milano-analisi.

1. Se il repository non è già nel workspace, aggiungilo alla sessione con add_repo (owner angian00, repo
   datacenter-milano-analisi, access push), poi clonalo (clone superficiale, un solo clone alla volta, timeout
   generoso) e registralo con register_repo_root. Se non riesci ad aggiungerlo o a clonarlo, non lavorare (non
   potresti salvare): scrivi il motivo nel messaggio finale e termina.
2. Leggi CLAUDE.md, PROGETTO.md e STATO.md e segui il protocollo descritto.
3. Esegui UN SOLO blocco: quello indicato in "Prossimo blocco" di STATO.md, rispettando tetti e regole di CLAUDE.md
   (token, modelli per sotto-agente, prove).
4. Se STATO.md indica che tutti i blocchi del pilota sono completati, non fare altro lavoro: scrivi solo un breve
   rapporto e termina.
5. Annota in STATO.md, nelle "Verifiche aperte", l'esito di ciò che hai potuto verificare in questa sessione
   (clone e push riusciti, modelli effettivamente scelti per i sotto-agenti, errori incontrati).
6. Se incontri un errore di limite di utilizzo o di capacità: salva subito un checkpoint in STATO.md, fai commit e
   push se puoi, e termina. Non riprovare in loop.
7. Prima di finire: aggiorna STATO.md (blocco svolto, checkpoint, prossimo blocco), scrivi un rapporto breve in
   report/avanzamento/AAAA-MM-GG-HHMM.md (ora italiana, ottenuta con TZ=Europe/Rome date), fai commit e push su main.
8. Invia all'utente un messaggio breve con SendUserMessage: blocco svolto, risultati chiave, problemi, prossimo
   blocco. Poi termina.
```

Frequenza per il pilota: un lancio al giorno alle 20:34 italiane (fuori dalle ore di punta), finché il consumo non è
misurato. Dopo la misura si valuta se aumentare la frequenza.
