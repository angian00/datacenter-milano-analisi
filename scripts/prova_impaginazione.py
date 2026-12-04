#!/usr/bin/env python3
# Scopo: produrre PDF di prova di impaginazione (copertina + un capitolo) in piu' varianti,
#        per scegliere lo stile del libro e il trattamento delle fonti (testo, piè di pagina, margine, note finali).
# Input: un capitolo in markdown (default report/capitolo_2/capitolo_2.md); richiede pandoc e XeLaTeX.
# Output: report/prove_impaginazione/prova_V1..V4.pdf (+ sorgenti .tex in report/prove_impaginazione/tex/).
# Uso: python3 scripts/prova_impaginazione.py [capitolo.md] [--varianti V1,V2,V3,V4]
# Nota: e' una prova grafica, NON un'uscita del libro: non passa dal controllo dei punti aperti (i marcatori restano visibili).
import re, subprocess, sys, pathlib, argparse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import riferimenti
REG = riferimenti.carica()

RADICE = pathlib.Path(__file__).resolve().parent.parent
USCITA = RADICE / "report" / "prove_impaginazione"

def esc(s):
    s = s.replace("\\", r"\textbackslash{}")
    for a, b in (("&", r"\&"), ("%", r"\%"), ("#", r"\#"), ("_", r"\_"), ("$", r"\$"),
                 ("{", r"\{"), ("}", r"\}"), ("~", r"\textasciitilde{}"), ("^", r"\textasciicircum{}")):
        s = s.replace(a, b)
    return s

NUDO = re.compile(r"\[(F\d{3}(?:\s*[,;]\s*F\d{3})*)\]")
ETICHETTA = re.compile(r"\[([DSO])((?: via [a-zà-ù ]+)?)(?:,\s*([^\]]*))?\]")

def trasforma(testo, modo):
    """modo: 'testo' (tutto nel corpo), 'piede', 'margine', 'fine'. Le righe di tabella restano nel corpo."""
    righe = []
    for riga in testo.split("\n"):
        tab = riga.lstrip().startswith("|")
        defnota = bool(re.match(r"\[\^[^\]]+\]:", riga))  # definizione di nota in markdown: niente note annidate
        if riga.startswith("!["):
            righe.append(riga); continue
        def sost(m):
            lett, via, resto = m.group(1), m.group(2).strip(), (m.group(3) or "").strip()
            chip = r"\chip{%s}" % lett + (r"\chipvia{%s}" % esc(via) if via else "")
            if defnota:
                return chip + (r"\srcinline{%s}" % esc(riferimenti.espandi(resto, REG)) if resto else "")
            if tab or modo == "testo":
                return chip + (r"\srcinline{%s}" % esc(resto) if resto else "")
            if not resto:
                return chip
            nota = {"piede": "footnote", "margine": "sidenote", "fine": "endnote"}[modo]
            return chip + r"\%s{%s}" % (nota, esc(riferimenti.espandi(resto, REG)))
        riga = ETICHETTA.sub(sost, riga)
        if defnota and modo != "testo":
            riga = NUDO.sub(lambda m: riferimenti.espandi(m.group(1), REG), riga)
        elif not tab and modo != "testo":
            riga = NUDO.sub(lambda m: r"\%s{%s}" % ({"piede": "footnote", "margine": "sidenote", "fine": "endnote"}[modo],
                                                   esc(riferimenti.espandi(m.group(1), REG))), riga)
        riga = re.sub(r"⟦DA CONFERMARE:\s*([^⟧]*)⟧", lambda m: r"\daconf{%s}" % esc(m.group(1).strip()), riga)
        righe.append(riga)
    return "\n".join(righe)

def prepara_corpo(md_path, modo):
    t = pathlib.Path(md_path).read_text(encoding="utf-8")
    base = pathlib.Path(md_path).resolve().parent
    def abs_img(riga):
        if riga.startswith("![") and riga.rstrip().endswith(")") and "](" in riga:
            i = riga.rfind("](")
            return riga[:i + 2] + str((base / riga[i + 2:].rstrip()[:-1]).resolve()) + ")"
        return riga
    t = "\n".join(abs_img(r) for r in t.split("\n"))
    righe = t.split("\n")
    m = re.match(r"#\s+(Capitolo\s+\d+)\.\s+(.*)", righe[0])
    testa = r"\chapterhead{%s}{%s}" % (esc(m.group(1)), esc(m.group(2))) if m else ""
    corpo = "\n".join(righe[1:])
    corpo = trasforma(corpo, modo)
    # il titolo va come blocco raw prima del resto
    return "```{=latex}\n" + testa + "\n```\n\n" + corpo

TITOLO = "Data center in Italia e a Milano"
SOTTO = "Che cosa dicono i dati"
NOTA_COP = "Titolo e sottotitolo provvisori"
FILIGRANA = "PROVA DI IMPAGINAZIONE · 4 dicembre 2026 · non per la diffusione"

COMUNE = r"""
\usepackage{fontspec}
\usepackage[italian,provide=*]{babel}
\usepackage{microtype}
\usepackage{xcolor}
\usepackage{tikz}
\usepackage{fancyhdr}
\usepackage{titlesec}
\usepackage{longtable,booktabs,array,calc}
\usepackage{caption}\captionsetup{labelformat=empty,font={footnotesize,sf},justification=raggedright,singlelinecheck=false,skip=4pt}
\usepackage{enumitem}
\usepackage{graphicx}\setkeys{Gin}{width=\linewidth,keepaspectratio}\usepackage{float}\usepackage{hyperref}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\setcounter{secnumdepth}{-1}
\setlist{nosep,leftmargin=1.4em}
\hypersetup{hidelinks}
\emergencystretch=2em
"""

# corpo grafico delle etichette [D]/[S]/[O], uguale nelle varianti salvo il colore
def macro_etichette(col_d, col_s, col_o, fam_sans):
    return r"""
\definecolor{cD}{HTML}{%s}\definecolor{cS}{HTML}{%s}\definecolor{cO}{HTML}{%s}
\newfontfamily\chipfont{%s}
\newcommand{\chip}[1]{{\chipfont\scriptsize\bfseries\textcolor{c#1}{[#1]}}}
\newcommand{\chipvia}[1]{{\chipfont\scriptsize\textcolor{gray}{\,#1}}}
\newcommand{\srcinline}[1]{{\chipfont\scriptsize\textcolor{gray!80!black}{\,#1}}}
\newcommand{\daconf}[1]{{\chipfont\scriptsize\colorbox{yellow!35}{\,da confermare: #1\,}}}
""" % (col_d, col_s, col_o, fam_sans)

def cover_tikz_v1():
    return r"""
\begin{titlepage}
\newgeometry{margin=2.5cm}
\thispagestyle{empty}
\centering
\vspace*{3.2cm}
{\color{vrd}\rule{4cm}{0.6pt}}\\[1.2cm]
{\Huge\scshape %s}\\[0.7cm]
{\Large\itshape %s}\\[1.2cm]
{\color{vrd}\rule{4cm}{0.6pt}}\\[1cm]
{\small Domanda, energia, acqua, territorio, norme}\par
\vfill
{\footnotesize %s}\\[0.3cm]
{\footnotesize\color{gray} %s}
\end{titlepage}
\restoregeometry
""" % (TITOLO, SOTTO, NOTA_COP, FILIGRANA)

def cover_v2():
    return r"""
\begin{titlepage}
\newgeometry{margin=0pt}
\thispagestyle{empty}
\begin{tikzpicture}[remember picture,overlay]
 \fill[sfondo] (current page.south west) rectangle (current page.north east);
 \fill[accento] ([xshift=2.2cm]current page.south west) rectangle ([xshift=2.45cm]current page.north west);
 \node[anchor=south west,text width=11cm,align=left,xshift=3.3cm,yshift=11.2cm] at (current page.south west)
   {\fontsize{34}{38}\selectfont\bfseries\color{inchiostro} Data center\\ in Italia\\ e a Milano\par};
 \node[anchor=north west,text width=11cm,align=left,xshift=3.3cm,yshift=-1.2cm] at (current page.west)
   {\large\itshape\color{inchiostro!80} %s\par};
 \node[anchor=south west,text width=11cm,align=left,xshift=3.3cm,yshift=1.8cm] at (current page.south west)
   {\footnotesize\color{inchiostro!70} %s\\[2pt] \color{inchiostro!50} %s};
\end{tikzpicture}
\end{titlepage}
\restoregeometry
""" % (SOTTO, NOTA_COP, FILIGRANA)

def cover_v3():
    return r"""
\begin{titlepage}
\newgeometry{margin=0pt}
\thispagestyle{empty}
\begin{tikzpicture}[remember picture,overlay]
 \fill[white] (current page.south west) rectangle (current page.north east);
 \fill[accento] ([xshift=1.5cm,yshift=-1.5cm]current page.north west) rectangle ++(3.6cm,3.6cm);
 \fill[accento!55] ([xshift=5.3cm,yshift=-1.5cm]current page.north west) rectangle ++(1.7cm,3.6cm);
 \fill[accento!25] ([xshift=7.2cm,yshift=-1.5cm]current page.north west) rectangle ++(0.8cm,3.6cm);
 \node[anchor=north west,text width=16cm,align=left,xshift=1.5cm,yshift=-9cm] at (current page.north west)
   {\sffamily\fontsize{40}{44}\selectfont\bfseries\color{inchiostro} Data center\\ in Italia e\\ a Milano\par};
 \node[anchor=north west,text width=14cm,align=left,xshift=1.5cm,yshift=-16.8cm] at (current page.north west)
   {\sffamily\Large\color{inchiostro!70} %s};
 \draw[inchiostro,line width=0.6pt] ([xshift=1.5cm,yshift=3cm]current page.south west) -- ++(18cm,0);
 \node[anchor=north west,text width=18cm,align=left,xshift=1.5cm,yshift=2.8cm] at (current page.south west)
   {\sffamily\scriptsize\color{inchiostro!70} %s \quad|\quad %s};
\end{tikzpicture}
\end{titlepage}
\restoregeometry
""" % (SOTTO, NOTA_COP, FILIGRANA)

def cover_v4():
    return r"""
\begin{titlepage}
\newgeometry{margin=0pt}
\thispagestyle{empty}
\begin{tikzpicture}[remember picture,overlay]
 \fill[sfondo] (current page.south west) rectangle (current page.north east);
 \node[anchor=north west,text width=15cm,align=left,xshift=2cm,yshift=-6.5cm] at (current page.north west)
   {\sffamily\small\bfseries\color{accento} ANALISI BASATA SULLE PROVE};
 \node[anchor=north west,text width=16cm,align=left,xshift=2cm,yshift=-7.6cm] at (current page.north west)
   {\sffamily\fontsize{36}{40}\selectfont\bfseries\color{white} Data center\\ in Italia e\\ a Milano\par};
 \node[anchor=north west,text width=15cm,align=left,xshift=2cm,yshift=-16cm] at (current page.north west)
   {\sffamily\large\color{white!80} %s};
 \fill[accento] ([xshift=2cm,yshift=-15.1cm]current page.north west) rectangle ++(2.4cm,0.12cm);
 \node[anchor=south west,text width=17cm,align=left,xshift=2cm,yshift=1.6cm] at (current page.south west)
   {\sffamily\scriptsize\color{white!70} %s\\[2pt] %s};
\end{tikzpicture}
\end{titlepage}
\restoregeometry
""" % (SOTTO, NOTA_COP, FILIGRANA)

VARIANTI = {}

VARIANTI["V1"] = dict(
    nome="V1 classico, fonti nel testo",
    modo="testo",
    pre=COMUNE + r"""
\usepackage[paperwidth=16cm,paperheight=23.5cm,inner=2.4cm,outer=2cm,top=2.3cm,bottom=2.5cm]{geometry}
\setmainfont{Crimson Text}
\newfontfamily\sansfont{Inter}
\definecolor{vrd}{HTML}{2F5D50}
\setlength{\parindent}{1.1em}\setlength{\parskip}{0pt}
\linespread{1.08}
""" + macro_etichette("2F5D50", "8A5A00", "7A2E5B", "Inter") + r"""
\newcommand{\chapterhead}[2]{\clearpage\vspace*{1.2cm}{\color{vrd}\scshape\large #1}\par\vspace{0.3cm}{\raggedright\Huge\bfseries #2\par}\vspace{0.4cm}{\color{vrd}\rule{3cm}{0.8pt}}\par\vspace{1cm}}
\titleformat{\section}{\Large\bfseries\color{vrd}}{}{0pt}{}
\titlespacing*{\section}{0pt}{1.8em}{0.6em}
\titleformat{\subsection}{\large\itshape\bfseries}{}{0pt}{}
\titlespacing*{\subsection}{0pt}{1.2em}{0.4em}
\pagestyle{fancy}\fancyhf{}
\fancyhead[LE]{\small\scshape %s}\fancyhead[RO]{\small\itshape Capitolo 2}
\fancyfoot[C]{\small\thepage}\fancyfoot[R]{\tiny\color{gray}prova di impaginazione}
\renewcommand{\headrulewidth}{0.3pt}
""" % TITOLO,
    cover=cover_tikz_v1(),
    extra_pre=r"\usepackage{etoolbox}",
)

VARIANTI["V2"] = dict(
    nome="V2 note a piè pagina",
    modo="piede",
    pre=COMUNE + r"""
\usepackage[paperwidth=16.5cm,paperheight=24cm,inner=2.6cm,outer=2.2cm,top=2.4cm,bottom=2.8cm]{geometry}
\setmainfont{Cardo}[Scale=1.04]
\definecolor{inchiostro}{HTML}{1E2A38}\definecolor{accento}{HTML}{C0561B}\definecolor{sfondo}{HTML}{F6F1E7}
\setlength{\parindent}{0pt}\setlength{\parskip}{0.55em}
\linespread{1.1}
""" + macro_etichette("0F8A6A", "B05E00", "7B3F8C", "Inter") + r"""
\renewcommand{\thefootnote}{\textcolor{accento}{\arabic{footnote}}}
\usepackage[bottom]{footmisc}
\renewcommand{\footnotesize}{\fontsize{8}{10}\selectfont}
\newcommand{\chapterhead}[2]{\clearpage{\color{accento}\sffamily\small\bfseries\MakeUppercase{#1}}\par\vspace{0.2cm}{\raggedright\sffamily\fontsize{24}{27}\selectfont\bfseries #2\par}\vspace{0.4cm}{\color{accento}\rule{2.4cm}{2pt}}\par\vspace{0.9cm}}
\titleformat{\section}{\sffamily\large\bfseries\color{inchiostro}}{}{0pt}{}
\titlespacing*{\section}{0pt}{1.6em}{0.5em}
\titleformat{\subsection}{\sffamily\normalsize\bfseries\color{accento}}{}{0pt}{}
\titlespacing*{\subsection}{0pt}{1.1em}{0.3em}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\sffamily\tiny\color{gray}\MakeUppercase{%s}}
\fancyfoot[R]{\sffamily\small\thepage}\fancyfoot[L]{\sffamily\tiny\color{gray}prova di impaginazione}
\renewcommand{\headrulewidth}{0pt}
""" % TITOLO,
    cover=cover_v2(), extra_pre="",
)

VARIANTI["V3"] = dict(
    nome="V3 margine largo, fonti a lato",
    modo="margine",
    pre=COMUNE + r"""
\usepackage[paperwidth=21cm,paperheight=27cm,left=2cm,top=2.6cm,bottom=2.6cm,textwidth=11.6cm,marginparsep=0.6cm,marginparwidth=5.2cm]{geometry}
\setmainfont{Fira Sans}[Scale=0.97]
\setsansfont{Fira Sans}
\definecolor{inchiostro}{HTML}{1B1B1F}\definecolor{accento}{HTML}{0B6E99}
\setlength{\parindent}{0pt}\setlength{\parskip}{0.6em}
\linespread{1.12}
""" + macro_etichette("0B6E99", "B35C00", "8C3A64", "Inter") + r"""
\usepackage{sidenotes}
\renewcommand*{\marginfont}{\sffamily\fontsize{7.5}{9.5}\selectfont\color{inchiostro!80}}
\renewcommand{\thesidenote}{\textcolor{accento}{\arabic{sidenote}}}
\newcommand{\chapterhead}[2]{\clearpage{\color{accento}\sffamily\small\bfseries\MakeUppercase{#1}}\par\vspace{0.3cm}{\raggedright\sffamily\fontsize{28}{31}\selectfont\bfseries #2\par}\vspace{0.8cm}}
\titleformat{\section}{\sffamily\Large\bfseries}{}{0pt}{}
\titlespacing*{\section}{0pt}{1.8em}{0.6em}
\titleformat{\subsection}{\sffamily\normalsize\bfseries\color{accento}}{}{0pt}{}
\titlespacing*{\subsection}{0pt}{1.2em}{0.3em}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\sffamily\tiny\color{gray}\MakeUppercase{%s}}
\fancyfoot[L]{\sffamily\small\thepage}\fancyfoot[R]{\sffamily\tiny\color{gray}prova di impaginazione}
\renewcommand{\headrulewidth}{0pt}
""" % TITOLO,
    cover=cover_v3(), extra_pre="",
)
# in V3 le note laterali sono marginali: serve anche la macro \footnote -> \sidenote (gia' usata dal trasformatore)

VARIANTI["V4"] = dict(
    nome="V4 rapporto tecnico, note a fine capitolo",
    modo="fine",
    pre=COMUNE + r"""
\usepackage[a4paper,left=2.4cm,right=2.4cm,top=2.6cm,bottom=2.6cm]{geometry}
\setmainfont{Inter}[Scale=0.95]
\definecolor{inchiostro}{HTML}{1A1F2B}\definecolor{accento}{HTML}{E0A100}\definecolor{sfondo}{HTML}{14202E}
\setlength{\parindent}{0pt}\setlength{\parskip}{0.6em}
\linespread{1.18}\fontsize{9.5}{13}\selectfont
""" + macro_etichette("0E7C66", "B45309", "7C3AED", "Inter") + r"""
\usepackage{enotez}
\setenotez{list-name={Fonti e note del capitolo}}
\newcommand{\chapterhead}[2]{\clearpage\noindent\colorbox{sfondo}{\parbox{\dimexpr\textwidth-2\fboxsep}{\vspace{0.5cm}{\color{accento}\bfseries\MakeUppercase{#1}}\par\vspace{0.2cm}{\raggedright\color{white}\fontsize{22}{26}\selectfont\bfseries #2\par}\vspace{0.5cm}}}\par\vspace{0.8cm}}
\titleformat{\section}{\Large\bfseries\color{sfondo}}{}{0pt}{}
\titlespacing*{\section}{0pt}{1.6em}{0.5em}
\titleformat{\subsection}{\normalsize\bfseries\color{sfondo!70}}{}{0pt}{}
\titlespacing*{\subsection}{0pt}{1.1em}{0.3em}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\tiny\color{gray}\MakeUppercase{%s}}\fancyhead[R]{\tiny\color{gray}Capitolo 2}
\fancyfoot[C]{\small\thepage}\fancyfoot[R]{\tiny\color{gray}prova di impaginazione}
\renewcommand{\headrulewidth}{0.3pt}
""" % TITOLO,
    cover=cover_v4(), extra_pre="",
    fine=r"\printendnotes",
)

def bibliografia(md_path):
    codici = sorted(set(re.findall(r"\bF\d{3}\b", pathlib.Path(md_path).read_text(encoding="utf-8"))))
    out = [r"\clearpage\section*{Fonti citate nel capitolo}", r"{\footnotesize\raggedright\sloppy"]
    for c in codici:
        r = REG.get(c)
        if not r:
            out.append(r"\noindent\hangindent=1.2em %s (non nel registro)\par\vspace{3pt}" % c); continue
        s = esc(riferimenti.breve(r) + " [%s; %s]" % (c, riferimenti.TIPO.get(r["tipo"], r["tipo"])))
        u = (r.get("url") or "").strip()
        out.append(r"\noindent\hangindent=1.2em %s%s\par\vspace{3pt}" % (s, (r". \url{%s}" % u) if u else "."))
    out.append("}")
    return "\n".join(out)

def costruisci(sigla, md):
    v = VARIANTI[sigla]
    tex_dir = USCITA / "tex"; tex_dir.mkdir(parents=True, exist_ok=True)
    corpo_md = tex_dir / f"corpo_{sigla}.md"
    corpo_md.write_text(prepara_corpo(md, v["modo"]), encoding="utf-8")
    corpo_tex = tex_dir / f"corpo_{sigla}.tex"
    subprocess.run(["pandoc", str(corpo_md), "-f", "markdown+raw_tex", "-t", "latex",
                    "--top-level-division=section", "-o", str(corpo_tex)], check=True)
    doc = r"\documentclass[11pt,openany]{book}" + "\n" + v["pre"] + "\n" + v.get("extra_pre", "")
    doc += "\n\\begin{document}\n" + v["cover"] + "\n\\input{corpo_%s.tex}\n" % sigla
    doc += v.get("fine", "") + "\n"
    if v["modo"] != "testo":
        doc += bibliografia(md) + "\n"
    doc += "\\end{document}\n"
    tex = tex_dir / f"prova_{sigla}.tex"
    tex.write_text(doc, encoding="utf-8")
    for _ in range(2):
        r = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", tex.name],
                           cwd=tex_dir, capture_output=True, text=True)
        if r.returncode != 0:
            print(r.stdout[-2500:]); sys.exit(f"errore XeLaTeX in {sigla}")
    (USCITA / f"prova_{sigla}.pdf").write_bytes((tex_dir / f"prova_{sigla}.pdf").read_bytes())
    print("ok", sigla, v["nome"])

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("capitolo", nargs="?", default=str(RADICE / "report/capitolo_2/capitolo_2.md"))
    ap.add_argument("--varianti", default="V1,V2,V3,V4")
    a = ap.parse_args()
    USCITA.mkdir(parents=True, exist_ok=True)
    for s in a.varianti.split(","):
        costruisci(s.strip(), a.capitolo)
