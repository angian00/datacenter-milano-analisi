# Scopo: aggiornare una voce di APERTI.md senza riscriverla a mano: cambia lo stato, aggiunge una riga
#        di esito e, se lo stato diventa «risolto», sposta la voce in testa alla sezione «## Risolti».
# Input: APERTI.md; argomenti: ID, nuovo stato (risolto, umano, agente), testo della riga da aggiungere.
# Output: APERTI.md aggiornato.
# Uso: python3 scripts/aggiorna_aperti.py A006 risolto "Esito (2026-12-05): ..."
import re
import sys

ID, STATO, RIGA = sys.argv[1], sys.argv[2], sys.argv[3]
P = "APERTI.md"
t = open(P, encoding="utf-8").read()
testa, risolti = t.split("## Risolti\n", 1)
m = re.search(rf"^### {ID} .*?(?=^### |\Z)", testa, re.S | re.M)
if not m:
    sys.exit(f"{ID} non trovata tra le voci aperte")
blocco = m.group(0).rstrip("\n")
blocco = re.sub(r"^- Stato: .*$", f"- Stato: {STATO}", blocco, count=1, flags=re.M)
blocco += f"\n- {RIGA}\n"
if STATO == "risolto":
    testa = testa[: m.start()] + testa[m.end():]
    risolti = "\n" + blocco + risolti
else:
    testa = testa[: m.start()] + blocco + "\n" + testa[m.end():]
open(P, "w", encoding="utf-8").write(testa + "## Risolti\n" + risolti)
print(f"{ID}: {STATO}")
