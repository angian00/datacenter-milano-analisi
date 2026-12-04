#!/usr/bin/env python3
# Scopo: trasformare i codici fonte (F091) in riferimenti bibliografici leggibili ("Ente, «Titolo», 13 ottobre 2026")
#        usando fonti/registro.csv; produce anche l'elenco completo delle fonti citate in un capitolo.
# Input: fonti/registro.csv (colonne id,titolo,ente,url,tipo,data_pubblicazione,data_accesso,affidabilita,note).
# Output: funzioni usate da scripts/prova_impaginazione.py; da riga di comando stampa i riferimenti per i codici dati.
# Uso: python3 scripts/riferimenti.py F091 F003 ...
import csv, re, sys, pathlib

RADICE = pathlib.Path(__file__).resolve().parent.parent
MESI = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto",
        "settembre", "ottobre", "novembre", "dicembre"]
TIPO = {"primaria": "fonte primaria", "stampa": "stampa", "secondaria": "fonte secondaria",
        "accademica": "fonte accademica", "advocacy_pro": "fonte di parte (a favore)",
        "advocacy_contro": "fonte di parte (contro)", "altro": "altro"}

def carica(path=None):
    p = pathlib.Path(path) if path else RADICE / "fonti" / "registro.csv"
    with open(p, encoding="utf-8") as f:
        return {r["id"]: r for r in csv.DictReader(f)}

def data_it(s):
    s = (s or "").strip()
    m = re.fullmatch(r"(\d{4})(?:-(\d\d)(?:-(\d\d))?)?", s)
    if not m:
        return s
    anno, mese, giorno = m.groups()
    if mese and giorno:
        return f"{int(giorno)}{'º' if int(giorno) == 1 else ''} {MESI[int(mese) - 1]} {anno}"
    if mese:
        return f"{MESI[int(mese) - 1]} {anno}"
    return anno

def breve(r):
    """Ente, «Titolo», data. Senza data: 'senza data'. Il titolo e' quello del registro."""
    parti = [r["ente"].strip(), "«%s»" % r["titolo"].strip().rstrip(".")]
    d = data_it(r["data_pubblicazione"])
    parti.append(d if d else "senza data")
    return ", ".join(p for p in parti if p)

def completo(r):
    s = breve(r) + f" [{r['id']}; {TIPO.get(r['tipo'], r['tipo'])}]"
    if r.get("url"):
        s += f". {r['url']}"
    if r.get("data_accesso"):
        s += f" (consultato il {data_it(r['data_accesso'])})"
    return s + "."

CODICE = re.compile(r"\bF\d{3}\b")
SEQ = re.compile(r"\bF\d{3}(?:\s*[,;]\s*F\d{3})+\b")

def espandi(testo, reg, trovati=None):
    """Sostituisce i codici Fxxx in una nota con il riferimento breve. Una sequenza di codici diventa elenco con ';'.
    Se un codice non e' nel registro lo lascia, con l'avviso (non nel registro)."""
    def uno(m):
        c = m.group(0)
        if trovati is not None:
            trovati.add(c)
        r = reg.get(c)
        return breve(r) if r else f"{c} (non nel registro)"
    def seq(m):
        return "; ".join(uno(x) for x in CODICE.finditer(m.group(0)))
    return CODICE.sub(uno, SEQ.sub(seq, testo))

if __name__ == "__main__":
    reg = carica()
    for c in sys.argv[1:]:
        r = reg.get(c)
        print(c, "->", completo(r) if r else "non nel registro")
