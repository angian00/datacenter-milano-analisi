#!/usr/bin/env python3
"""Estrae testo semplice da un file di fonte, senza passare dal contesto del modello.

Scopo: trasformare formati costosi in token (PDF, HTML) in testo pulito, con una stima dei token.
Input: un file .pdf, .html/.htm, .txt o .md (di norma in fonti/raw/).
Output: fonti/testo_completo/<nome>.txt (non versionato) e una riga di statistiche su stdout.

Uso:
  python3 scripts/estrai_testo.py fonti/raw/documento.pdf [--out percorso.txt]
Nota: la stima dei token è approssimata (caratteri / 4).
"""
import argparse
import re
import shutil
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
USCITA = RADICE / "fonti" / "testo_completo"


def da_pdf(p: Path) -> str:
    if shutil.which("pdftotext"):
        r = subprocess.run(["pdftotext", "-layout", str(p), "-"], capture_output=True, text=True, check=False)
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout
    try:
        from pypdf import PdfReader
    except ImportError:
        sys.exit("Serve pdftotext oppure il pacchetto pypdf")
    lettore = PdfReader(str(p))
    return "\n\n".join((pag.extract_text() or "") for pag in lettore.pages)


class _Html(HTMLParser):
    SALTA = {"script", "style", "nav", "footer", "header", "aside", "noscript", "form"}
    BLOCCHI = {"p", "div", "br", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6", "section", "article", "table"}

    def __init__(self):
        super().__init__()
        self.pezzi, self.profondita_salto = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in self.SALTA:
            self.profondita_salto += 1
        elif tag in self.BLOCCHI:
            self.pezzi.append("\n")

    def handle_endtag(self, tag):
        if tag in self.SALTA and self.profondita_salto:
            self.profondita_salto -= 1
        elif tag in self.BLOCCHI:
            self.pezzi.append("\n")

    def handle_data(self, dati):
        if not self.profondita_salto:
            self.pezzi.append(dati)


def da_html(p: Path) -> str:
    h = _Html()
    h.feed(p.read_text(encoding="utf-8", errors="replace"))
    return "".join(h.pezzi)


def pulisci(t: str) -> str:
    t = t.replace("\x0c", "\n\n")
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip() + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--out")
    a = ap.parse_args()
    p = Path(a.file)
    if not p.exists():
        sys.exit(f"File non trovato: {p}")
    suff = p.suffix.lower()
    if suff == ".pdf":
        testo = da_pdf(p)
    elif suff in (".html", ".htm"):
        testo = da_html(p)
    elif suff in (".txt", ".md"):
        testo = p.read_text(encoding="utf-8", errors="replace")
    else:
        sys.exit(f"Formato non supportato: {suff}")
    testo = pulisci(testo)
    out = Path(a.out) if a.out else USCITA / (p.stem + ".txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(testo, encoding="utf-8")
    print(f"{out}  caratteri={len(testo)}  parole={len(testo.split())}  token_stimati={len(testo)//4}")


if __name__ == "__main__":
    main()
