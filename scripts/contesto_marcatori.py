# Scopo: mostrare il contesto in cui un ID di APERTI.md compare nei testi del libro (marcatori e note),
#        per decidere come chiudere la voce senza leggere i capitoli interi.
# Input: ID (per esempio A008); opzionale numero di caratteri prima/dopo (predefinito 300/80).
# Output: a schermo, una riga per occorrenza: file:riga e il passo.
import glob
import sys

ID = sys.argv[1]
PRIMA = int(sys.argv[2]) if len(sys.argv) > 2 else 300
DOPO = int(sys.argv[3]) if len(sys.argv) > 3 else 80
FILE = sorted(glob.glob("report/capitolo_*/capitolo_*.md")) + ["report/introduzione/introduzione.md"]
for f in FILE:
    for n, riga in enumerate(open(f, encoding="utf-8"), 1):
        i = riga.find(ID)
        while i >= 0:
            print(f"== {f}:{n}\n{riga[max(0, i - PRIMA): i + DOPO].strip()}")
            i = riga.find(ID, i + 1)
