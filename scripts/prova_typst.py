#!/usr/bin/env python3
# Scopo: prove di impaginazione in Typst (alternativa a scripts/prova_impaginazione.py, che usa LaTeX):
#        copertina + uno o piu' capitoli in tre varianti di font e copertina (T1, T2, T3), fonti a pie' di pagina.
# Input: capitoli in markdown (default capitolo 2 e 3); scripts/typst/prova.typ (stili, copertine, grafici);
#        fonti/registro.csv; per i grafici nativi del capitolo 3 dati/scenari_energia.csv, sensibilita_energia.csv,
#        denominatori_energia.csv.
# Output: report/prove_impaginazione/typst_<variante>.pdf (+ sorgenti in report/prove_impaginazione/typst/).
# Requisiti (qualunque Linux, WSL compreso): typst >= 0.12 e pandoc >= 3.1.2, cercati nel PATH, in ~/.local/bin
#        o nelle variabili TYPST e PANDOC. I font delle varianti (licenza OFL) si scaricano con --installa-font
#        in ~/.local/share/fonts (o $XDG_DATA_HOME/fonts, o la cartella data con --cartella-font).
# Uso: python3 scripts/prova_typst.py [capitolo.md ...] [--varianti T1,T2,T3] [--installa-font] [--font-path DIR]
# Nota: e' una prova grafica, NON un'uscita del libro: non passa dal controllo dei punti aperti (i marcatori restano visibili).
import re, subprocess, sys, pathlib, argparse, json, shutil, os, io, zipfile, fnmatch, urllib.request
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import riferimenti
REG = riferimenti.carica()

RADICE = pathlib.Path(__file__).resolve().parent.parent
USCITA = RADICE / "report" / "prove_impaginazione"
LAVORO = USCITA / "typst"

META = dict(
    titolo="Data center in Italia e a Milano",
    sotto="Che cosa dicono i dati",
    temi="Domanda, energia, acqua, territorio, norme",
    nota="Titolo e sottotitolo provvisori",
    filigrana="PROVA DI IMPAGINAZIONE · 4 dicembre 2026 · non per la diffusione",
)

# grafici disegnati in Typst al posto dei PNG di matplotlib: nome file -> (funzione, codici fonte citati nel grafico)
NATIVI = {
    "energia_scenari.png": ("grafico-scenari", ["F009", "F003", "F002", "F012", "F005", "F008", "F010", "F019"]),
    "energia_sensibilita.png": ("grafico-sensibilita", ["F009", "F003", "F019"]),
}

NUDO = re.compile(r"\[(F\d{3}(?:\s*[,;]\s*F\d{3})*)\]")
ETICHETTA = re.compile(r"\[([DSO])((?: [a-zà-ù][a-zà-ù ]*)?)(?:,\s*([^\]]*))?\]")
IMMAGINE = re.compile(r"!\[(.*)\]\(([^)\s]+)\)\s*$")  # la didascalia puo' contenere [D], [S]...

MIN_TYPST = (0, 12)    # blocchi "sticky", csv con row-type
MIN_PANDOC = (3, 1, 2)  # primo pandoc con uscita Typst

# famiglie usate da ciascuna variante (devono coincidere con scripts/typst/prova.typ)
FAMIGLIE = {
    "T1": ["Cardo", "Inter"],
    "T2": ["Source Serif 4", "Source Serif 4 Display", "Source Sans 3"],
    "T3": ["IBM Plex Serif", "IBM Plex Sans"],
}
_GF = "https://raw.githubusercontent.com/google/fonts/main/ofl/cardo/"
_PLEX = "https://raw.githubusercontent.com/IBM/plex/master/packages/plex-%s/fonts/complete/otf/IBMPlex%s-%s.otf"
_PESI_PLEX = ["Regular", "Italic", "Light", "LightItalic", "Medium", "SemiBold", "Bold", "BoldItalic"]
# dove scaricare ogni famiglia: file singoli (url) oppure (url di uno zip, schema dei file da estrarre)
SORGENTI_FONT = {
    "Cardo": [_GF + f for f in ("Cardo-Regular.ttf", "Cardo-Italic.ttf", "Cardo-Bold.ttf")],
    "Inter": [("https://github.com/rsms/inter/releases/download/v4.1/Inter-4.1.zip", "extras/otf/Inter-*.otf")],
    "IBM Plex Serif": [_PLEX % ("serif", "Serif", p) for p in _PESI_PLEX],
    "IBM Plex Sans": [_PLEX % ("sans", "Sans", p) for p in _PESI_PLEX],
    "Source Serif 4": [("https://github.com/adobe-fonts/source-serif/releases/download/4.005R/source-serif-4.005_Desktop.zip",
                        "*/OTF/SourceSerif4-*.otf")],
    "Source Serif 4 Display": [("https://github.com/adobe-fonts/source-serif/releases/download/4.005R/source-serif-4.005_Desktop.zip",
                                "*/OTF/SourceSerif4Display-*.otf")],
    "Source Sans 3": [("https://github.com/adobe-fonts/source-sans/releases/download/3.052R/OTF-source-sans-3.052R.zip",
                       "OTF/SourceSans3-*.otf")],
}


def cartella_font_utente():
    base = os.environ.get("XDG_DATA_HOME") or str(pathlib.Path.home() / ".local" / "share")
    return pathlib.Path(base) / "fonts"


def scarica(url):
    req = urllib.request.Request(url, headers={"User-Agent": "prova-typst/1.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def installa_font(famiglie, cartella):
    zip_cache = {}
    for fam in famiglie:
        dest = cartella / fam.lower().replace(" ", "-")
        dest.mkdir(parents=True, exist_ok=True)
        n = 0
        for voce in SORGENTI_FONT[fam]:
            if isinstance(voce, str):
                (dest / voce.rsplit("/", 1)[1]).write_bytes(scarica(voce)); n += 1
                continue
            url, schema = voce
            if url not in zip_cache:
                print("  scarico", url)
                zip_cache[url] = zipfile.ZipFile(io.BytesIO(scarica(url)))
            for nome in zip_cache[url].namelist():
                if fnmatch.fnmatch(nome, schema):
                    (dest / pathlib.PurePosixPath(nome).name).write_bytes(zip_cache[url].read(nome)); n += 1
        print(f"  {fam}: {n} file in {dest}")
        if n == 0:
            sys.exit(f"nessun file trovato per {fam}: controlla SORGENTI_FONT")


def versione(exe, schema):
    out = subprocess.run([exe, "--version"], capture_output=True, text=True, encoding="utf-8").stdout
    m = re.search(schema, out)
    return tuple(int(x) for x in m.groups() if x) if m else ()


def strumenti():
    """Trova typst e pandoc e ne controlla la versione."""
    trovati = {}
    for nome, schema, minimo in (("typst", r"typst (\d+)\.(\d+)\.(\d+)", MIN_TYPST),
                                 ("pandoc", r"pandoc[^ ]* (\d+)\.(\d+)(?:\.(\d+))?", MIN_PANDOC)):
        cand = [os.environ.get(nome.upper()), shutil.which(nome), str(pathlib.Path.home() / ".local" / "bin" / nome)]
        exe = next((c for c in cand if c and os.path.isfile(c) and os.access(c, os.X_OK)), None)
        if not exe:
            sys.exit(f"manca {nome}: installalo (nel PATH o in ~/.local/bin) oppure indica il percorso nella variabile {nome.upper()}")
        v = versione(exe, schema)
        if v and v < minimo:
            sys.exit(f"{nome} {'.'.join(map(str, v))} in {exe} e' troppo vecchio: serve almeno {'.'.join(map(str, minimo))}")
        trovati[nome] = exe
    return trovati


def controlla_font(typst, varianti, font_path):
    cmd = [typst, "fonts"] + [x for d in font_path for x in ("--font-path", d)]
    disponibili = set(subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", check=True).stdout.splitlines())
    mancanti = sorted({f for v in varianti for f in FAMIGLIE[v] if f not in disponibili})
    if mancanti:
        sys.exit("font mancanti: " + ", ".join(mancanti) +
                 "\nscaricali con: python3 scripts/prova_typst.py --installa-font --varianti " + ",".join(varianti) +
                 "\n(oppure indica una cartella che li contiene con --font-path)")


def strtyp(s):
    """Stringa letterale Typst."""
    return json.dumps(s, ensure_ascii=False)


def raw(codice):
    # il ";" finale chiude l'espressione: senza, Typst mangerebbe un ";" del testo che segue
    # (pandoc 3.1.x non lo protegge con "\\;", le versioni recenti si')
    return "`%s;`{=typst}" % codice.replace("`", "'")


def nota(testo):
    return raw("#footnote[#%s]" % strtyp(riferimenti.espandi(testo, REG)))


def trasforma(testo, base_md, citati):
    righe = []
    for riga in testo.split("\n"):
        m = IMMAGINE.match(riga)
        if m:
            alt, percorso = m.groups()
            nome = pathlib.Path(percorso).name
            if nome in NATIVI:
                fun, codici = NATIVI[nome]
                citati.update(codici)
                righe.append("```{=typst}\n#%s(st)\n```" % fun)
            else:
                img = (base_md / percorso).resolve()
                if not img.exists():  # copia del capitolo spostata altrove: cerca tra i grafici del libro
                    img = RADICE / "report" / "grafici" / nome
                if not img.exists():
                    sys.exit(f"immagine non trovata: {percorso} (in {base_md})")
                rel = "/" + img.relative_to(RADICE).as_posix()
                righe.append("```{=typst}\n#figure(image(%s, width: 100%%), caption: [#%s])\n```" % (strtyp(rel), strtyp(alt)))
            continue
        tab = riga.lstrip().startswith("|")
        # definizione di nota in markdown ([^nome]: testo): pandoc la rende come nota; dentro, niente note annidate,
        # i codici si espandono nel testo della nota stessa (come in prova_impaginazione.py)
        defnota = bool(re.match(r"\[\^[^\]]+\]:", riga))

        def sost(m):
            lett, via, resto = m.group(1), m.group(2).strip(), (m.group(3) or "").strip()
            out = raw("#chip(%s)" % strtyp(lett)) + (raw("#chipvia(%s)" % strtyp(via)) if via else "")
            if not resto:
                return out
            if defnota:
                return out + raw("#srcinline(%s)" % strtyp(riferimenti.espandi(resto, REG)))
            return out + (raw("#srcinline(%s)" % strtyp(resto)) if tab else nota(resto))

        riga = ETICHETTA.sub(sost, riga)
        if defnota:
            riga = NUDO.sub(lambda m: riferimenti.espandi(m.group(1), REG), riga)
        else:
            riga = NUDO.sub(lambda m: raw("#srcinline(%s)" % strtyp("[" + m.group(1) + "]")) if tab else nota(m.group(1)), riga)
        riga = re.sub(r"⟦DA CONFERMARE:\s*([^⟧]*)⟧", lambda m: raw("#daconf(%s)" % strtyp(m.group(1).strip())), riga)
        righe.append(riga)
    return "\n".join(righe)


def capitolo_typ(md_path, citati, pandoc):
    md_path = pathlib.Path(md_path).resolve()
    t = md_path.read_text(encoding="utf-8")
    citati.update(re.findall(r"\bF\d{3}\b", t))
    righe = t.split("\n")
    m = re.match(r"#\s+(Capitolo\s+\d+)\.\s+(.*)", righe[0])
    num, titolo = (m.group(1), m.group(2)) if m else ("", righe[0].lstrip("# "))
    corpo = trasforma("\n".join(righe[1:]), md_path.parent, citati)
    md_tmp = LAVORO / (md_path.stem + ".md")
    md_tmp.write_text(corpo, encoding="utf-8")
    r = subprocess.run([pandoc, str(md_tmp), "-f", "markdown-implicit_figures", "-t", "typst", "--wrap=none"],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        sys.exit(f"errore pandoc su {md_path}:\n{r.stderr[-2000:]}")
    return num, titolo, r.stdout


def bibliografia(citati):
    voci = []
    for c in sorted(citati):
        r = REG.get(c)
        if not r:
            voci.append((c, "non nel registro", ""))
            continue
        testo = riferimenti.breve(r) + " [%s]" % riferimenti.TIPO.get(r["tipo"], r["tipo"])
        voci.append((c, testo, (r.get("url") or "").strip()))
    return "(" + "".join("(%s, %s, %s)," % (strtyp(a), strtyp(b), strtyp(u)) for a, b, u in voci) + ")"


def costruisci(sigla, capitoli, exe, font_path):
    LAVORO.mkdir(parents=True, exist_ok=True)
    doc = ['#import "/scripts/typst/prova.typ": *',
           "#let st = stili.%s" % sigla,
           "#let m = (%s)" % ", ".join("%s: %s" % (k, strtyp(v)) for k, v in META.items()),
           "#let chip(l) = chip-base(st, l)",
           "#let chipvia(s) = chipvia-base(st, s)",
           "#let srcinline(s) = srcinline-base(st, s)",
           "#let daconf(s) = daconf-base(st, s)"]
    corpi = []
    for md in capitoli:
        citati = set()
        num, titolo, typ = capitolo_typ(md, citati, exe["pandoc"])
        corpi.append((num, titolo, typ, citati))
    corrente = " · ".join(c[0] for c in corpi)
    doc.append("#show: libro.with(st, m, %s)" % strtyp(corrente))
    for num, titolo, typ, citati in corpi:
        doc.append("#capitolo-base(st, %s, %s)" % (strtyp(num), strtyp(titolo)))
        doc.append(typ)
        doc.append("#fonti-base(st, %s)" % bibliografia(citati))
    sorgente = LAVORO / f"typst_{sigla}.typ"
    sorgente.write_text("\n".join(doc) + "\n", encoding="utf-8")
    pdf = USCITA / f"typst_{sigla}.pdf"
    cmd = [exe["typst"], "compile", "--root", str(RADICE)] + [x for d in font_path for x in ("--font-path", d)]
    r = subprocess.run(cmd + [str(sorgente), str(pdf)], capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        print(r.stderr[-3000:])
        sys.exit(f"errore Typst in {sigla}")
    if r.stderr.strip():
        print(r.stderr.strip()[-1500:])
    print("ok", sigla, "->", pdf.relative_to(RADICE))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Prove di impaginazione in Typst")
    ap.add_argument("capitoli", nargs="*", default=[str(RADICE / "report/capitolo_2/capitolo_2.md"),
                                                    str(RADICE / "report/capitolo_3/capitolo_3.md")])
    ap.add_argument("--varianti", default="T1,T2,T3")
    ap.add_argument("--installa-font", action="store_true", help="scarica i font delle varianti scelte e poi compila")
    ap.add_argument("--cartella-font", default=str(cartella_font_utente()), help="dove --installa-font mette i font")
    ap.add_argument("--font-path", action="append", default=[], help="cartella di font in piu' (ripetibile)")
    a = ap.parse_args()
    varianti = [s.strip() for s in a.varianti.split(",") if s.strip()]
    ignote = [v for v in varianti if v not in FAMIGLIE]
    if ignote:
        sys.exit(f"varianti sconosciute: {', '.join(ignote)} (disponibili: {', '.join(FAMIGLIE)})")
    exe = strumenti()
    font_path = list(a.font_path)
    if a.installa_font:
        cartella = pathlib.Path(a.cartella_font).expanduser()
        installa_font(sorted({f for v in varianti for f in FAMIGLIE[v]}), cartella)
        font_path.append(str(cartella))  # cosi' typst li vede anche se la cartella non e' tra quelle di sistema
    controlla_font(exe["typst"], varianti, font_path)
    for s in varianti:
        costruisci(s, a.capitoli, exe, font_path)
