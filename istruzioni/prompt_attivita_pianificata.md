# Prompt per l'attività pianificata

Ogni lancio parte da una sessione nuova: il prompt deve bastare da solo. Questo è il testo usato
dall'attività "Data center Milano pilota" (id trig_018ULXcNs12vGztsKSr8hCh4).

```
Sei il coordinatore del progetto di analisi sui data center a Milano. Tutto il lavoro è nel repository GitHub
angian00/datacenter-milano-analisi.

1. Se il repository non è già nel workspace, aggiungilo con add_repo (owner angian00, repo datacenter-milano-analisi,
   access push), clonalo (superficiale, un clone alla volta) e registralo con register_repo_root. Se non riesci, non
   lavorare: scrivi il motivo nel messaggio finale e termina. Poi: git fetch e git checkout -B main origin/main.
2. Leggi CLAUDE.md, PROGETTO.md, STATO.md e APERTI.md e segui il protocollo. Applica le voci di APERTI.md con stato
   "risposto" (poi "risolto") e leggi i file nuovi in fonti/forniti/.
3. Blocco di sicurezza: se "Esecuzione in corso" in STATO.md indica un'esecuzione iniziata meno di 45 minuti fa (ora
   italiana: TZ=Europe/Rome date), termina subito, senza lavoro né messaggi. Altrimenti scrivi lì "dal AAAA-MM-GG HH:MM",
   commit e push subito.
4. Se STATO.md indica che tutto il libro (compresi PDF e Artifacts) è completato: disattiva entrambe le attività gemelle
   "Data center Milano libro A" e "... B" (list_triggers, poi update_trigger enabled false), invia un messaggio breve e termina.
5. Esegui UN SOLO blocco, quello indicato in "Prossimo blocco", rispettando tetti e regole di CLAUDE.md (token, prove,
   artifici retorici). Sotto-agenti: modello opus per sintesi, confronto di posizioni, controllo cifre, scenari e
   revisione; haiku per estrazione e schede. Prima di generare PDF o Artifacts esegui scripts/controlla_aperti.py --blocca.
6. Se una voce di APERTI.md è bloccante per il capitolo in corso, passa al capitolo successivo del piano.
6b. Se un WebFetch viene respinto dal sistema di permessi, non aggirarlo e non ritentarlo: aggiungi il dominio a
   fonti/domini_da_approvare.md (se manca; stato "da approvare"). Prima di un WebFetch controlla quel file: salta i domini
   "da approvare" e usa WebSearch o fonti alternative; riprova i domini "approvato".
7. Annota in STATO.md (Verifiche aperte) l'esito di ciò che hai potuto verificare (push, modelli dei sotto-agenti, errori).
8. Se incontri un errore di limite di utilizzo o di capacità: salva un checkpoint in STATO.md, rimetti "Esecuzione in
   corso: Nessuna", commit e push se puoi, e termina. Non riprovare in loop.
9. Prima di finire: aggiorna STATO.md (blocco svolto, checkpoint, prossimo blocco, "Esecuzione in corso: Nessuna"),
   scrivi un rapporto breve in report/avanzamento/AAAA-MM-GG-HHMM.md (ora italiana), commit e push su main.
10. Messaggio all'utente con SendUserMessage solo se: un capitolo è concluso (riepilogo di una pagina, al massimo 5
   domande in ordine di impatto), compare una voce bloccante nuova, o c'è un problema. Negli altri lanci nessun messaggio.
```

Frequenza: un lancio ogni 30 minuti (il minimo per attività è 1 ora: due attività gemelle A al minuto 34 e B al minuto 4) nelle ore 0-13 e 20-23, ora di Roma (fuori dalle ore di punta). Ogni lancio fa un solo blocco.
