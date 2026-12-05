#!/usr/bin/env python3
# Scopo: costruire il libro in Typst (variante T3) dai capitoli in markdown: un sorgente .typ per capitolo,
#        il file principale libro/libro.typ e il PDF di bozza. Etichette [D]/[S]/[O] come segni nel testo,
#        fonti in nota a piè pagina con i codici Fxxx espansi dal registro, «ibid.» quando una nota ripete la
#        precedente, fonti complete a fine capitolo, marcatori ⟦DA CONFERMARE⟧ visibili (bozza, voce A064).
# Input: report/capitolo_N/capitolo_N.md (N = 1..12); report/introduzione/introduzione.md; libro/apparati/come_leggere.md; fonti/registro.csv;
#        APERTI.md; libro/typst/stile.typ (stile, copertina, nota sulla realizzazione); figure in report/grafici/.
# Output: libro/typst/capitoli/*.typ, libro/apparati/punti_aperti.md (generato da APERTI.md: voci non risolte
#        citate nei capitoli), libro/libro.typ, libro/libro_bozza.pdf (con --solo-sorgenti niente PDF).
# Requisiti: typst >= 0.12 e pandoc >= 3.1.2 (cercati come in scripts/prova_typst.py); font IBM Plex Serif e
#        IBM Plex Sans (installabili con: python3 scripts/prova_typst.py --installa-font --varianti T3).
# Uso: python3 scripts/costruisci_libro.py [--capitoli 1,2,3] [--solo-sorgenti] [--font-path DIR]
# Vocabolario delle etichette (report/assemblaggio/asm2_compiti.md §1): [D], [D, proiezione della fonte],
#        [D via stampa], [D via fonte secondaria], [O], [O via stampa], [S]; combinazioni separate da ";".
import argparse, json, pathlib, re, subprocess, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import riferimenti
from prova_typst import strumenti  # stessa ricerca e verifica di typst e pandoc

RADICE = pathlib.Path(__file__).resolve().parent.parent
LIBRO = RADICE / "libro"
CAPS = LIBRO / "typst" / "capitoli"
REG = riferimenti.carica()

META = dict(
    titolo="Data center in Italia e a Milano",
    sotto="Che cosa dicono i dati",
    temi="Domanda, energia, acqua, territorio, norme",
    nota="Titolo e sottotitolo provvisori",
    filigrana="BOZZA PER REVISIONE · dicembre 2026",
    edizione="Bozza per revisione, dicembre 2026.",
)

# [D ...], [S ...], [O ...] seguiti da spazio, virgola o chiusura; contenuto senza parentesi quadre
ETICHETTA = re.compile(r"\[([DSO])(?=[ ,;\]])([^\[\]]*)\]")
PARTE = re.compile(r"\s*([DSO])(?: (via stampa|via fonte secondaria))?(?:,\s*(.*))?\s*$", re.S)
NUDO = re.compile(r"\[(F\d{3}\b[^\[\]]*)\]")  # [F091], [F026-F029], [F008, letto su F073]
INTERVALLO = re.compile(r"\bF(\d{3})-F(\d{3})\b")
RIFNOTA = re.compile(r"\[\^([^\]]+)\](?!:)")
MARCATORE = re.compile(r"⟦DA CONFERMARE:\s*([^⟧]*)⟧")
IMMAGINE = re.compile(r"^\s*!\[(.*)\]\(([^)\s]+)\)(.*)$")
QUAL = "proiezione della fonte"


def intervalli(t):
    return INTERVALLO.sub(lambda m: ", ".join("F%03d" % i for i in range(int(m.group(1)), int(m.group(2)) + 1)), t)


def strtyp(s):
    return json.dumps(s, ensure_ascii=False)


def raw(codice):
    # il ";" finale chiude l'espressione Typst (vedi scripts/prova_typst.py)
    return "`%s;`{=typst}" % codice.replace("`", "'")


def analizza(contenuto):
    """'D via stampa, F007; S, C11-griglia' -> [(lettera, qualificatore, testo per la nota)]."""
    parti = []
    for p in re.split(r";\s*(?=[DSO](?:[ ,]|$))", contenuto.strip().lstrip(",").strip()) if contenuto.strip() else []:
        if not p.strip():
            continue
        m = PARTE.match(p)
        if not m:
            return None
        lett, via, resto = m.group(1), m.group(2), (m.group(3) or "").strip()
        q = via
        if resto.startswith(QUAL):
            q = QUAL
            resto = resto[len(QUAL):].lstrip(" ,")
        parti.append((lett, q, resto))
    return parti


# le postille non compaiono accanto al segno (decisione dell'utente, 2026-12-05): il qualificatore apre la nota
PREFISSO = {("D", "via stampa"): "Dato riferito dalla stampa: ", ("O", "via stampa"): "Posizione riferita dalla stampa: ",
            ("D", "via fonte secondaria"): "Dato da fonte secondaria: ", ("O", "via fonte secondaria"): "Da fonte secondaria: ",
            ("D", QUAL): "Proiezione della fonte: "}


def testo_nota(parti, citati):
    pezzi = []
    for lett, q, resto in parti:
        pre = PREFISSO.get((lett, q), "")
        if not resto:
            if pre:
                pezzi.append(pre.rstrip(": "))
            continue
        if pre:
            pezzi.append(pre + riferimenti.espandi(intervalli(resto), REG, citati))
            continue
        if lett == "S" and not re.search(r"\bF\d{3}\b", resto):
            pezzi.append("Calcolo: " + resto)
        else:
            pezzi.append(riferimenti.espandi(intervalli(resto), REG, citati))
    return "; ".join(pezzi)


class Note:
    """Tiene l'ultima nota del capitolo per scrivere «Ibid.» quando la successiva è identica."""
    def __init__(self):
        self.ultima = None

    def etichetta(self, testo):
        t = testo.rstrip(".") + "."
        out = "Ibid." if t == self.ultima else t
        self.ultima = t
        return raw("#footnote[#%s]" % strtyp(out))

    def markdown(self, nome):
        self.ultima = "[^%s]" % nome


def chips(parti):
    return "".join(raw("#chip(%s)" % strtyp(l)) for l, _, _ in parti)


def trasforma_riga(riga, note, citati, in_nota):
    """Una riga di markdown: etichette, codici nudi, rinvii alle note, marcatori. In una definizione di nota
    (in_nota) le fonti restano in linea, espanse, perché Typst non annida le note."""
    pezzi, pos = [], 0
    schema = re.compile("|".join(f"(?P<{n}>{r.pattern})" for n, r in
                                 (("et", ETICHETTA), ("nudo", NUDO), ("rif", RIFNOTA), ("mk", MARCATORE))))
    fine_nota = -1  # posizione in cui finisce l'ultimo elemento che termina con un richiamo di nota
    for m in schema.finditer(riga):
        pezzi.append(riga[pos:m.start()])
        pos = m.end()
        g = m.group(0)
        # due richiami consecutivi senza testo in mezzo: virgola in apice tra i numeri
        if not in_nota and m.start() == fine_nota and (m.group("nudo") or m.group("rif")):
            pezzi.append(raw("#super[,]"))
        fine_nota = -1
        if m.group("et"):
            mm = ETICHETTA.fullmatch(g)
            parti = analizza(mm.group(1) + mm.group(2))
            if parti is None:  # forma non riconosciuta: si lascia com'è e si segnala
                print("  etichetta non riconosciuta:", g, file=sys.stderr)
                pezzi.append(g)
                continue
            testo = testo_nota(parti, citati)
            if in_nota:
                pezzi.append(chips(parti) + (raw("#srcinline(%s)" % strtyp("(" + testo + ")")) if testo else ""))
            else:
                pezzi.append(chips(parti) + (note.etichetta(testo) if testo else ""))
                if testo:
                    fine_nota = m.end()
        elif m.group("nudo"):
            testo = riferimenti.espandi(intervalli(NUDO.fullmatch(g).group(1)), REG, citati)
            pezzi.append(raw("#srcinline(%s)" % strtyp("(" + testo + ")")) if in_nota else note.etichetta(testo))
            fine_nota = m.end()
        elif m.group("rif"):
            note.markdown(RIFNOTA.fullmatch(g).group(1))
            pezzi.append(g)
            fine_nota = m.end()
        else:
            pezzi.append(raw("#daconf(%s)" % strtyp(MARCATORE.fullmatch(g).group(1).strip())))
    pezzi.append(riga[pos:])
    return "".join(pezzi)


def trasforma(testo, base_md, citati):
    note = Note()
    righe = []
    for riga in testo.split("\n"):
        m = IMMAGINE.match(riga)
        if m:
            alt, percorso, coda = m.groups()
            img = (base_md / percorso).resolve()
            if not img.exists():
                sys.exit(f"immagine non trovata: {percorso} (in {base_md})")
            # didascalia: etichette come segni, fonti espanse in linea; i rinvii a nota dopo l'immagine
            # entrano nella didascalia (pandoc ne fa una figura con le note)
            didascalia = trasforma_riga(alt + coda, note, citati, True)
            didascalia = riferimenti.CODICE.sub(lambda c: riferimenti.espandi(c.group(0), REG, citati), didascalia)
            rel = "/" + img.relative_to(RADICE).as_posix()
            righe += ["", "![%s](%s){width=100%%}" % (didascalia, rel), ""]
            continue
        in_nota = bool(re.match(r"\[\^[^\]]+\]:", riga))
        righe.append(trasforma_riga(riga, note, citati, in_nota))
    return "\n".join(righe)


def pandoc_typst(md, pandoc):
    r = subprocess.run([pandoc, "-f", "markdown", "-t", "typst", "--wrap=none"],
                       input=md, capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        sys.exit("errore pandoc:\n" + r.stderr[-2000:])
    return r.stdout


def bibliografia(citati):
    voci = []
    for c in sorted(citati):
        r = REG.get(c)
        if not r:
            voci.append((c, "non nel registro", ""))
            continue
        voci.append((c, riferimenti.breve(r) + " [%s]" % riferimenti.TIPO.get(r["tipo"], r["tipo"]), (r.get("url") or "").strip()))
    return "(" + "".join("(%s, %s, %s)," % (strtyp(a), strtyp(b), strtyp(u)) for a, b, u in voci) + ")"


def capitolo(n, pandoc):
    md = RADICE / "report" / f"capitolo_{n}" / f"capitolo_{n}.md"
    t = md.read_text(encoding="utf-8")
    righe = t.split("\n")
    m = re.match(r"#\s+(Capitolo\s+\d+)\.\s+(.*)", righe[0])
    if not m:
        sys.exit(f"{md}: la prima riga deve essere '# Capitolo N. Titolo'")
    citati = set()
    corpo = pandoc_typst(trasforma("\n".join(righe[1:]), md.parent, citati), pandoc)
    out = ['#import "../stile.typ": *', "#capitolo(%s, %s)" % (strtyp(m.group(1)), strtyp(m.group(2))), corpo,
           "#fonti(%s)" % bibliografia(citati)]
    dest = CAPS / f"capitolo_{n:02d}.typ"
    dest.write_text("\n".join(out) + "\n", encoding="utf-8")
    return dest


def apparato(md, nome, pandoc):
    t = md.read_text(encoding="utf-8").split("\n")
    titolo = t[0].lstrip("# ").strip()
    citati = set()
    corpo = pandoc_typst(trasforma("\n".join(t[1:]), md.parent, citati), pandoc)
    fonti = "#fonti(%s)\n" % bibliografia(citati) if citati else ""
    dest = CAPS / f"{nome}.typ"
    dest.write_text('#import "../stile.typ": *\n#apparato(%s)\n%s\n%s' % (strtyp(titolo), corpo, fonti), encoding="utf-8")
    return dest


def punti_aperti(numeri):
    """Appendice: le voci di APERTI.md non risolte il cui marcatore compare nei capitoli costruiti."""
    usati = {}
    for n in numeri:
        for i in re.findall(r"⟦DA CONFERMARE:\s*(A\d{3})", (RADICE / "report" / f"capitolo_{n}" / f"capitolo_{n}.md").read_text(encoding="utf-8")):
            usati.setdefault(i, set()).add(n)
    voci = re.split(r"\n(?=### A\d{3} )", (RADICE / "APERTI.md").read_text(encoding="utf-8"))
    voci.sort(key=lambda v: v[4:8] if v.startswith("### A") else "")
    righe = ["# Appendice. Punti da confermare", "",
             "Questa appendice elenca i punti aperti a cui rimandano i segni «da confermare» nel testo. Per ciascuno: "
             "che cosa manca e quale ipotesi provvisoria usa il testo nel frattempo. È generata dall'elenco di lavoro "
             "dei punti aperti e riflette lo stato della bozza.", ""]
    for v in voci:
        m = re.match(r"### (A\d{3}) · (.+)", v)
        if not m or m.group(1) not in usati:
            continue
        campo = lambda nome: (re.search(r"^- %s: (.+)$" % nome, v, re.M) or [None, ""])[1].strip()
        if campo("Stato") == "risolto":
            continue
        pulisci = lambda t: re.sub(r"`([^`]*)`", r"\1", t)
        capi = sorted(usati[m.group(1)])
        righe.append("**%s · %s.** %s %s." % (m.group(1), m.group(2).strip().rstrip("."), "Capitolo" if len(capi) == 1 else "Capitoli",
                                              ", ".join(map(str, capi))))
        if campo("Serve"):
            righe.append("Che cosa manca: " + pulisci(campo("Serve")))
        if campo("Assunzione provvisoria"):
            righe.append("Ipotesi usata nel testo: " + pulisci(campo("Assunzione provvisoria")))
        righe.append("")
    dest = LIBRO / "apparati" / "punti_aperti.md"
    dest.write_text("\n\n".join(r for r in "\n".join(righe).split("\n") if r) + "\n", encoding="utf-8")
    return dest


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Costruisce il libro in Typst")
    ap.add_argument("--capitoli", default=",".join(str(i) for i in range(1, 13)))
    ap.add_argument("--solo-sorgenti", action="store_true")
    ap.add_argument("--font-path", action="append", default=[])
    a = ap.parse_args()
    exe = strumenti()
    CAPS.mkdir(parents=True, exist_ok=True)
    file = [apparato(LIBRO / "apparati" / "come_leggere.md", "00_come_leggere", exe["pandoc"]),
            apparato(RADICE / "report" / "introduzione" / "introduzione.md", "00_introduzione", exe["pandoc"])]
    numeri = [int(x) for x in a.capitoli.split(",") if x.strip()]
    for n in numeri:
        file.append(capitolo(n, exe["pandoc"]))
        print("ok capitolo", n)
    file.append(apparato(punti_aperti(numeri), "99_punti_aperti", exe["pandoc"]))
    princ = ['// Generato da scripts/costruisci_libro.py: non modificare a mano (si rigenera). Lo stile è in typst/stile.typ.',
             '#import "typst/stile.typ": *',
             "#let m = (%s)" % ", ".join("%s: %s" % (k, strtyp(v)) for k, v in META.items()),
             "#show: libro.with(m)"]
    princ += ['#include "%s"' % f.relative_to(LIBRO).as_posix() for f in file]
    (LIBRO / "libro.typ").write_text("\n".join(princ) + "\n", encoding="utf-8")
    if a.solo_sorgenti:
        sys.exit(0)
    pdf = LIBRO / "libro_bozza.pdf"
    cmd = [exe["typst"], "compile", "--root", str(RADICE)] + [x for d in a.font_path for x in ("--font-path", d)]
    r = subprocess.run(cmd + [str(LIBRO / "libro.typ"), str(pdf)], capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        print(r.stderr[-4000:])
        sys.exit("errore Typst")
    if r.stderr.strip():
        print(r.stderr.strip()[-2000:])
    print("ok ->", pdf.relative_to(RADICE))
