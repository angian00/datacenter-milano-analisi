#!/usr/bin/env python3
# Scopo: costruire la guida divulgativa in Typst con la stessa impaginazione e la stessa copertina del libro
#        (stile in libro/typst/stile.typ, variante T3): un sorgente .typ per capitolo, il file principale e il PDF.
#        Riusa le funzioni di conversione di scripts/costruisci_libro.py (pandoc, figure, note).
# Input: guida/introduzione.md, guida/capitolo_N.md (N = 1..12), guida/chiusura.md, guida/approfondire.md;
#        figure in guida/grafici/; libro/typst/stile.typ; libro/risorse/claude-logo.svg.
# Output: guida/typst/capitoli/*.typ, guida/guida.typ, guida/guida.pdf (con --solo-sorgenti niente PDF).
# Requisiti: come scripts/costruisci_libro.py (typst, pandoc, font IBM Plex).
# Uso: python3 scripts/costruisci_guida.py [--solo-sorgenti] [--font-path DIR]
import argparse, pathlib, re, subprocess, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from costruisci_libro import RADICE, trasforma, pandoc_typst, strtyp, strumenti

GUIDA = RADICE / "guida"
CAPS = GUIDA / "typst" / "capitoli"
STILE = '#import "/libro/typst/stile.typ": *'

META = dict(titolo="Data center a Milano", sotto="Una guida per orientarsi",
            temi="Che cosa sono, che cosa consumano, chi decide", nota="Edizione di dicembre 2026",
            filigrana="", edizione="Dicembre 2026.")
TITOLO_COP = r"[Data center\ a Milano]"
REALIZZAZIONE = ("[*Come è stata fatta questa guida.* La guida è una versione breve e discorsiva di un lavoro di ricerca "
                 "più ampio sui data center in Italia e a Milano. Raccolta e lettura delle fonti, stesura dei capitoli, "
                 "figure e impaginazione sono stati eseguiti con Claude, l'assistente di intelligenza artificiale di "
                 "Anthropic, sotto la direzione e la revisione di chi cura il volume. Le scelte editoriali, le domande "
                 "e la revisione finale sono umane.]")
NON_E = ("[*Che cosa non è.* Questa guida non è una pubblicazione di Anthropic, non è stata commissionata, rivista o "
         "approvata da Anthropic e non esprime posizioni di Anthropic. Il nome Claude e il relativo marchio compaiono "
         "solo per dichiarare lo strumento usato; sono marchi di Anthropic.]")
LETTURA = ("[*Che cosa significa per chi legge.* La guida usa pochi numeri, arrotondati, con la fonte in nota quando "
           "serve; i documenti da cui partire per approfondire sono in fondo al volume. Un modello di linguaggio può "
           "sbagliare: le affermazioni importanti vanno verificate sulle fonti.]")


def converti(md, nome, pandoc, numero=None):
    righe = md.read_text(encoding="utf-8").split("\n")
    titolo = righe[0].lstrip("# ").strip()
    corpo = re.sub(r"<!--.*?-->", "", "\n".join(righe[1:]), flags=re.S)
    typ = pandoc_typst(trasforma(corpo, md.parent, set()), pandoc)
    if numero is not None:
        titolo = re.sub(r"^\d+\.\s*", "", titolo)
        testa = "#capitolo(%s, %s)" % (strtyp("Capitolo %d" % numero), strtyp(titolo))
    else:
        testa = "#apparato(%s)" % strtyp(titolo)
    dest = CAPS / f"{nome}.typ"
    dest.write_text(f"{STILE}\n{testa}\n{typ}\n", encoding="utf-8")
    return dest


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Costruisce la guida in Typst")
    ap.add_argument("--solo-sorgenti", action="store_true")
    ap.add_argument("--font-path", action="append", default=[])
    a = ap.parse_args()
    exe = strumenti()
    CAPS.mkdir(parents=True, exist_ok=True)
    file = [converti(GUIDA / "introduzione.md", "00_introduzione", exe["pandoc"])]
    for n in range(1, 13):
        file.append(converti(GUIDA / f"capitolo_{n}.md", f"capitolo_{n:02d}", exe["pandoc"], n))
        print("ok capitolo", n)
    file.append(converti(GUIDA / "chiusura.md", "98_chiusura", exe["pandoc"]))
    file.append(converti(GUIDA / "approfondire.md", "99_approfondire", exe["pandoc"]))
    meta = ", ".join("%s: %s" % (k, strtyp(v)) for k, v in META.items())
    meta += ', "titolo-cop": %s, realizzazione: %s, "non-e": %s, lettura: %s' % (TITOLO_COP, REALIZZAZIONE, NON_E, LETTURA)
    princ = ["// Generato da scripts/costruisci_guida.py: non modificare a mano (si rigenera). Lo stile è in libro/typst/stile.typ.",
             STILE, "#let m = (%s)" % meta, "#show: libro.with(m)"]
    princ += ['#include "%s"' % f.relative_to(GUIDA).as_posix() for f in file]
    (GUIDA / "guida.typ").write_text("\n".join(princ) + "\n", encoding="utf-8")
    if a.solo_sorgenti:
        sys.exit(0)
    pdf = GUIDA / "guida.pdf"
    cmd = [exe["typst"], "compile", "--root", str(RADICE)] + [x for d in a.font_path for x in ("--font-path", d)]
    r = subprocess.run(cmd + [str(GUIDA / "guida.typ"), str(pdf)], capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        print(r.stderr[-4000:])
        sys.exit("errore Typst")
    if r.stderr.strip():
        print(r.stderr.strip()[-2000:])
    print("ok ->", pdf.relative_to(RADICE))
