// Scopo: libreria Typst delle prove di impaginazione (stili T1-T3, copertine, etichette [D]/[S]/[O], grafici nativi).
// Input: importata dal file .typ generato da scripts/prova_typst.py; i grafici leggono dati/*.csv (radice = repository).
// Output: nessuno da sola; definisce funzioni e stili.

// ---------- numeri all'italiana (arrotondamento come Python: metà al pari) ----------
#let fmt(x, d: 0) = {
  let y = float(x) * calc.pow(10, d)
  let f = calc.floor(y)
  let n = if calc.abs(y - f - 0.5) < 1e-9 { if calc.rem(f, 2) == 0 { f } else { f + 1 } } else { int(calc.round(y)) }
  let neg = n < 0
  let s = str(calc.abs(n))
  while s.len() <= d { s = "0" + s }
  let ip = s.slice(0, s.len() - d)
  let dp = s.slice(s.len() - d)
  let out = ""
  for (i, ch) in ip.clusters().enumerate() {
    if i > 0 and calc.rem(ip.len() - i, 3) == 0 { out += "." }
    out += ch
  }
  (if neg { "−" } else { "" }) + out + (if d > 0 { "," + dp } else { "" })
}

// ---------- copertine ----------
#let titolo-cop = [Data center\ in Italia\ e a Milano]

#let copertina-t1(st, m) = page(margin: 0pt, fill: rgb("#F6F1E7"), header: none, footer: none)[
  #place(top + left, dx: 2.2cm, rect(width: 0.22cm, height: 100%, fill: st.accento))
  #place(top + left, dx: 3.3cm, dy: 5.2cm, block(width: 11cm)[
    #set par(justify: false, leading: 0.22em)
    #text(font: st.serif, size: 40pt, fill: st.inchiostro, tracking: -0.01em, titolo-cop)
    #v(1.1cm)
    #set par(leading: 0.5em)
    #text(font: st.serif, size: 15pt, style: "italic", fill: st.inchiostro.lighten(15%), m.sotto)
    #v(0.5cm)
    #text(font: st.sans, size: 8pt, fill: st.inchiostro.lighten(30%), tracking: 0.04em, m.temi)
  ])
  #place(bottom + left, dx: 3.3cm, dy: -1.8cm, block(width: 11cm)[
    #set text(font: st.sans, size: 7pt, fill: st.inchiostro.lighten(35%))
    #m.nota \ #text(fill: st.inchiostro.lighten(55%), m.filigrana)
  ])
]

#let copertina-t2(st, m) = page(margin: 0pt, fill: white, header: none, footer: none)[
  #place(top + left, dx: 2cm, dy: 2.4cm,
    text(font: st.sans, size: 8.5pt, weight: "semibold", tracking: 0.14em, fill: st.accento, upper(m.temi)))
  #place(top + left, dx: 2cm, dy: 3.6cm, block(width: 12.5cm)[
    #set par(justify: false, leading: 0.12em)
    #text(font: "Source Serif 4 Display", size: 50pt, weight: "semibold", fill: st.inchiostro, tracking: -0.015em, titolo-cop)
  ])
  #place(bottom + left, rect(width: 100%, height: 40%, fill: st.scuro))
  #place(bottom + left, dx: 2cm, dy: -6.2cm, block(width: 11.5cm)[
    #rect(width: 1.6cm, height: 3pt, fill: st.accento)
    #v(0.35cm)
    #text(font: "Source Serif 4 Display", size: 22pt, style: "italic", fill: white, m.sotto)
  ])
  #place(bottom + left, dx: 2cm, dy: -1.5cm, block(width: 12cm)[
    #set text(font: st.sans, size: 7pt, fill: white.darken(30%))
    #m.nota \ #m.filigrana
  ])
]

#let copertina-t3(st, m) = page(margin: 0pt, fill: st.scuro, header: none, footer: none)[
  // trama di punti: puramente decorativa, non rappresenta dati
  #for r in range(9) {
    for c in range(14) {
      place(top + left, dx: 7.2cm + c * 0.8cm, dy: 1.6cm + r * 0.8cm,
        circle(radius: 1.1pt, fill: white.transparentize(if calc.rem(r + c, 5) == 0 { 40% } else { 82% })))
    }
  }
  #place(top + left, dx: 2cm, dy: 10.4cm, block(width: 15cm)[
    #text(font: st.sans, size: 8.5pt, weight: "bold", tracking: 0.16em, fill: st.accento, upper(m.temi))
    #v(0.45cm)
    #set par(justify: false, leading: 0.16em)
    #text(font: st.sans, size: 44pt, weight: "bold", fill: white, tracking: -0.02em, titolo-cop)
    #v(0.7cm)
    #rect(width: 2.4cm, height: 3pt, fill: st.accento)
    #v(0.4cm)
    #text(font: st.sans, size: 15pt, weight: "light", fill: white.darken(15%), m.sotto)
  ])
  #place(bottom + left, dx: 2cm, dy: -1.6cm, block(width: 15cm)[
    #set text(font: st.sans, size: 7pt, fill: white.darken(40%))
    #m.nota \ #m.filigrana
  ])
]

// ---------- stili ----------
#let stili = (
  T1: (
    nome: "T1 Cardo + Inter (la V2 corretta)",
    serif: "Cardo", sans: "Inter", mono: "DejaVu Sans Mono", corpo: 10.5pt, interlinea: 0.68em,
    pagina: (16.5cm, 24cm), margini: (inside: 2.6cm, outside: 2.2cm, top: 2.4cm, bottom: 2.8cm),
    inchiostro: rgb("#1E2A38"), accento: rgb("#C0561B"), scuro: rgb("#1E2A38"),
    chip: (D: rgb("#0F8A6A"), S: rgb("#B05E00"), O: rgb("#7B3F8C")),
    c1: rgb("#2F6F8F"), c2: rgb("#C0561B"),
    copertina: copertina-t1, testa: "classica",
  ),
  T2: (
    nome: "T2 Source Serif 4 + Source Sans 3",
    serif: "Source Serif 4", sans: "Source Sans 3", mono: "DejaVu Sans Mono", corpo: 10pt, interlinea: 0.7em,
    pagina: (15.5cm, 23cm), margini: (inside: 2.3cm, outside: 2cm, top: 2.2cm, bottom: 2.6cm),
    inchiostro: rgb("#1B2B30"), accento: rgb("#C8902E"), scuro: rgb("#1F4E5A"),
    chip: (D: rgb("#1F6E5A"), S: rgb("#B06A00"), O: rgb("#8A3B6A")),
    c1: rgb("#1F4E5A"), c2: rgb("#C8902E"),
    copertina: copertina-t2, testa: "grande",
  ),
  T3: (
    nome: "T3 IBM Plex Serif + Plex Sans",
    serif: "IBM Plex Serif", sans: "IBM Plex Sans", mono: "DejaVu Sans Mono", corpo: 9.5pt, interlinea: 0.75em,
    pagina: (19cm, 25.5cm), margini: (inside: 2.4cm, outside: 2.2cm, top: 2.4cm, bottom: 2.6cm),
    inchiostro: rgb("#1A1F2B"), accento: rgb("#E0A100"), scuro: rgb("#14202E"),
    chip: (D: rgb("#0E7C66"), S: rgb("#B45309"), O: rgb("#7C3AED")),
    c1: rgb("#2B5C8A"), c2: rgb("#E0A100"),
    copertina: copertina-t3, testa: "fascia",
  ),
)

#let grigio = rgb("#6B6B6B")
#let griglia = rgb("#E3E3E3")

// ---------- etichette e marcatori ----------
#let chip-base(st, l) = text(font: st.sans, size: 0.66em, weight: "bold", fill: st.chip.at(l), "[" + l + "]")
#let chipvia-base(st, s) = text(font: st.sans, size: 0.66em, fill: grigio, " " + s)
#let srcinline-base(st, s) = text(font: st.sans, size: 0.66em, fill: grigio, " " + s)
#let daconf-base(st, s) = highlight(fill: rgb("#FFF0A8"), extent: 1pt,
  text(font: st.sans, size: 0.68em, " da confermare: " + s + " "))

// ---------- compatibilita' con pandoc 3.1.x (funzioni del suo modello completo, che qui non usiamo) ----------
#let blockquote(body) = quote(block: true, body)
#let horizontalrule = line(length: 100%, stroke: 0.5pt + griglia)

// ---------- testata del capitolo ----------
#let capitolo-base(st, num, titolo) = {
  pagebreak(weak: true)
  counter(footnote).update(0)
  set par(justify: false)
  set text(hyphenate: false)
  if st.testa == "classica" {
    v(0.4cm)
    text(font: st.sans, size: 8.5pt, weight: "bold", tracking: 0.08em, fill: st.accento, upper(num))
    v(0.15cm)
    text(font: st.sans, size: 21pt, weight: "bold", fill: st.inchiostro, tracking: -0.01em, titolo)
    v(0.1cm)
    rect(width: 2.4cm, height: 2pt, fill: st.accento)
    v(0.8cm)
  } else if st.testa == "grande" {
    v(1.2cm)
    text(font: "Source Serif 4 Display", size: 52pt, weight: "light", fill: st.accento, num.split(" ").last())
    v(-0.3cm)
    text(font: "Source Serif 4 Display", size: 24pt, weight: "semibold", fill: st.inchiostro, titolo)
    v(0.3cm)
    line(length: 100%, stroke: 0.5pt + st.inchiostro.lighten(60%))
    v(0.7cm)
  } else {
    block(width: 100%, fill: st.scuro, inset: (x: 0.6cm, y: 0.6cm))[
      #text(font: st.sans, size: 8pt, weight: "bold", tracking: 0.14em, fill: st.accento, upper(num))
      #v(0.1cm)
      #text(font: st.sans, size: 20pt, weight: "bold", fill: white, titolo)
    ]
    v(0.8cm)
  }
}

// ---------- impostazione del libro ----------
#let libro(st, m, corrente, body) = {
  set document(title: m.titolo)
  set text(font: st.serif, size: st.corpo, lang: "it", hyphenate: true, fill: st.inchiostro)
  set par(justify: true, leading: st.interlinea, spacing: 1.05em)
  show raw: set text(font: st.mono, size: 0.82em)
  set page(width: st.pagina.at(0), height: st.pagina.at(1), margin: st.margini,
    header: context {
      if counter(page).get().first() > 1 {
        set text(font: st.sans, size: 6.5pt, fill: grigio, tracking: 0.06em)
        upper(m.titolo); h(1fr); corrente
      }
    },
    footer: context {
      set text(font: st.sans, size: 6.5pt, fill: grigio)
      [prova di impaginazione · #st.nome]; h(1fr)
      text(size: 8.5pt, fill: st.inchiostro, counter(page).display())
    })
  show heading: set par(justify: false)
  show heading: set text(hyphenate: false)
  show heading.where(level: 2): it => block(above: 1.7em, below: 0.7em, sticky: true,
    text(font: st.sans, size: 1.15em, weight: "bold", fill: st.inchiostro, it.body))
  show heading.where(level: 3): it => block(above: 1.3em, below: 0.5em, sticky: true,
    text(font: st.sans, size: 1em, weight: "bold", fill: st.accento.darken(10%), it.body))
  set footnote.entry(separator: line(length: 22%, stroke: 0.4pt + grigio), gap: 0.45em, clearance: 1em)
  show footnote.entry: set text(font: st.sans, size: 7pt, fill: st.inchiostro.lighten(15%))
  show footnote.entry: set par(justify: false, leading: 0.5em)
  show footnote: set text(fill: st.accento, weight: "bold")
  set list(indent: 0.6em, body-indent: 0.5em)
  // figure: la numerazione e' gia' nella didascalia dei capitoli ("Figura 2.1."), niente numero automatico
  set figure(numbering: none)
  show figure.where(kind: image): set block(above: 1.6em, below: 1.6em)
  show figure.caption: set align(left)
  show figure.caption: set text(font: st.sans, size: 7pt, fill: grigio)
  show figure.caption: set par(justify: false, leading: 0.45em)
  // tabelle: sans piccolo, righe sottili, intestazione in grassetto
  show figure.where(kind: table): set block(breakable: true)
  show figure.where(kind: table): set align(left)
  set table(inset: (x: 4pt, y: 4pt), stroke: (x, y) => (
    top: if y == 0 { 0.8pt + st.inchiostro } else { 0pt },
    bottom: if y == 0 { 0.5pt + st.inchiostro } else { 0.3pt + griglia }))
  show table: set text(font: st.sans, size: 7.4pt)
  show table: set par(justify: false, leading: 0.45em)
  show table.cell.where(y: 0): set text(weight: "bold")
  show table: it => block(above: 1.2em, below: 1.2em, it)
  show align: it => if it.body.func() == table { it.body } else { it }  // pandoc 3.1.x centra le tabelle
  show quote.where(block: true): it => block(above: 1em, below: 1em, inset: (left: 0.9em, y: 0.3em),
    stroke: (left: 1.5pt + st.accento), text(font: st.sans, size: 0.9em, it.body))
  (st.copertina)(st, m)
  counter(page).update(1)
  body
}

// ---------- grafici nativi (capitolo 3) ----------
#let titoli-grafico(st, titolo, sotto) = {
  text(size: 9pt, weight: "bold", fill: st.inchiostro, titolo)
  linebreak()
  text(fill: grigio, sotto)
}

#let grafico-scenari(st) = {
  let righe = csv("/dati/scenari_energia.csv", row-type: dictionary)
  let rif = float(csv("/dati/denominatori_energia.csv", row-type: dictionary).at(0).denominatore)
  let val = righe.map(r => float(r.energia_totale_GWh))
  let ymax = calc.max(..val) * 1.2
  let H = 5cm
  let ticks = range(0, int(ymax) + 1, step: 500)
  let nomi = ("Minimo", "Base", "Massimo")
  set text(font: st.sans, size: 7.2pt, fill: st.inchiostro)
  set par(justify: false, leading: 0.4em)
  block(breakable: false, width: 100%, above: 1.6em, below: 1.6em, {
    titoli-grafico(st, "Consumo elettrico annuo di un sito data center: tre scenari",
      "GWh/anno. Quota sul fabbisogno elettrico italiano 2024 (" + fmt(rif / 1000, d: 1) + " TWh) [F009, F003]")
    v(0.9em)
    grid(columns: (0.9cm, 1fr), column-gutter: 6pt, row-gutter: 5pt,
      box(height: H, width: 100%, for t in ticks {
        place(bottom + right, dy: -(t / ymax) * H + 0.35em, text(fill: grigio, fmt(t)))
      }),
      box(height: H, width: 100%, {
        for t in ticks { place(bottom + left, dy: -(t / ymax) * H, line(length: 100%, stroke: 0.4pt + griglia)) }
        for (i, r) in righe.enumerate() {
          let h = val.at(i) / ymax * H
          place(bottom + left, dx: ((i + 0.5) / 3 - 0.08) * 100%, rect(width: 16%, height: h, fill: st.c1))
          place(bottom + left, dx: (i / 3) * 100%, dy: -h - 3pt, box(width: 33.3%, align(center)[
            #text(weight: "bold", fmt(val.at(i)) + " GWh") \
            #text(fill: grigio, fmt(float(r.quota_fabbisogno_nazionale_pct), d: 2) + "% nazionale")]))
        }
      }),
      [],
      grid(columns: (1fr,) * 3, ..righe.enumerate().map(((i, r)) => align(center)[
        #text(weight: "bold", nomi.at(i)) \
        #text(fill: grigio, fmt(r.carico_it_mw) + " MW · " + fmt(100 * float(r.fattore_utilizzo)) + "% · PUE " + fmt(r.pue, d: 2))])),
    )
    v(0.7em)
    text(size: 6.4pt, fill: grigio, "Stime proprie [S]. Carico IT ancorato alle richieste di connessione [F002, F012]; PUE [F005, F008, F010]; fattore di utilizzo: ipotesi, base come in LBNL [F019]. Minimo e massimo combinano tutti gli estremi (casi limite).")
  })
}

#let grafico-sensibilita(st) = {
  let sc = csv("/dati/scenari_energia.csv", row-type: dictionary)
  let (mn, bs, mx) = (sc.at(0), sc.at(1), sc.at(2))
  let rif = float(csv("/dati/denominatori_energia.csv", row-type: dictionary).at(0).denominatore)
  let righe = csv("/dati/sensibilita_energia.csv", row-type: dictionary).sorted(key: r => -float(r.ampiezza_GWh))
  let base = float(righe.at(0).valore_base_GWh)
  let xmax = calc.max(..righe.map(r => float(r.valore_alto_GWh))) * 1.12
  let et = (
    fattore_utilizzo: ("Fattore di utilizzo", fmt(100 * float(mn.fattore_utilizzo)) + "%–" + fmt(100 * float(mx.fattore_utilizzo)) + "% (base " + fmt(100 * float(bs.fattore_utilizzo)) + "%)"),
    carico_it_mw: ("Carico IT", fmt(mn.carico_it_mw) + "–" + fmt(mx.carico_it_mw) + " MW (base " + fmt(bs.carico_it_mw) + ")"),
    pue: ("PUE", fmt(mn.pue, d: 2) + "–" + fmt(mx.pue, d: 2) + " (base " + fmt(bs.pue, d: 2) + ")"),
    lettura_potenza: ("Potenza letta come", "prelievo, non IT"),
  )
  let R = 0.95cm
  let H = righe.len() * R
  let X(x) = x / xmax * 100%
  let ticks = range(0, int(xmax), step: 200)
  set text(font: st.sans, size: 7.2pt, fill: st.inchiostro)
  set par(justify: false, leading: 0.4em)
  block(breakable: false, width: 100%, above: 1.6em, below: 1.6em, {
    titoli-grafico(st, "Quale ipotesi sposta di più il risultato",
      "GWh/anno, un parametro per volta, gli altri al caso base. 1% del fabbisogno 2024 = " + fmt(rif / 100) + " GWh [F009, F003]")
    v(0.9em)
    grid(columns: (2.9cm, 1fr), column-gutter: 8pt, row-gutter: 4pt,
      stack(..righe.map(r => box(height: R, width: 100%, align(right + horizon)[
        #et.at(r.parametro).at(0) \ #text(fill: grigio, et.at(r.parametro).at(1))]))),
      box(height: H, width: 100%, {
        for t in ticks { place(top + left, dx: X(t), line(angle: 90deg, length: H, stroke: 0.4pt + griglia)) }
        for (i, r) in righe.enumerate() {
          let lo = float(r.valore_basso_GWh)
          let hi = float(r.valore_alto_GWh)
          let y = i * R + 0.2 * R
          let bh = 0.6 * R
          if base - lo > 0.05 {
            place(top + left, dx: X(lo), dy: y, rect(width: (base - lo) / xmax * 100%, height: bh, fill: st.c1))
            place(top + left, dx: X(lo) - 1.2cm - 3pt, dy: y, box(width: 1.2cm, height: bh, align(right + horizon, fmt(lo))))
          }
          if hi - base > 0.05 {
            place(top + left, dx: X(base), dy: y, rect(width: (hi - base) / xmax * 100%, height: bh, fill: st.c2))
            place(top + left, dx: X(hi) + 3pt, dy: y, box(height: bh, align(left + horizon, fmt(hi))))
          }
        }
        place(top + left, dx: X(base), line(angle: 90deg, length: H, stroke: 0.9pt + st.inchiostro))
      }),
      [],
      box(height: 1em, width: 100%, for t in ticks {
        place(top + left, dx: X(t) - 0.5cm, box(width: 1cm, align(center, text(fill: grigio, fmt(t)))))
      }),
    )
    v(0.5em)
    let sw(c) = box(width: 0.7em, height: 0.7em, fill: c, baseline: 0.05em)
    [#sw(st.c1) sotto il caso base #h(1.2em) #sw(st.c2) sopra il caso base #h(1.2em) #box(width: 1.2em, line(length: 100%, stroke: 0.9pt + st.inchiostro), baseline: -0.3em) caso base, #fmt(base) GWh]
    v(0.6em)
    text(size: 6.4pt, fill: grigio, "Stime proprie [S]. L'ampiezza di ogni barra dipende dall'intervallo scelto per quel parametro; quello del fattore di utilizzo è un'ipotesi (base come in LBNL [F019]).")
  })
}

// ---------- fonti citate ----------
#let fonti-base(st, voci) = {
  pagebreak(weak: true)
  heading(level: 2, "Fonti citate nel capitolo")
  set text(font: st.sans, size: 7.2pt)
  set par(justify: false, leading: 0.5em, hanging-indent: 1.2em, spacing: 0.7em)
  for (c, testo, url) in voci {
    par[#text(weight: "bold", fill: st.accento, c) #h(0.3em) #testo#if url != "" [. #link(url)[#text(fill: grigio, url)]] else [.]]
  }
}
