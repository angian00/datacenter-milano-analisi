// Scopo: foglio di stile del libro (variante T3: IBM Plex Serif per il testo, IBM Plex Sans per titoli ed etichette),
//        con copertina C1, nota sulla realizzazione, indice, testata dei capitoli, etichette [D]/[S]/[O], marcatori,
//        figure, tabelle, note e fonti di fine capitolo. È il file da ritoccare per il fine-tuning grafico.
// Input: importato da libro/libro.typ (generato da scripts/costruisci_libro.py); usa libro/risorse/claude-logo.svg.
// Output: nessuno da solo; definisce funzioni e stili.
// Origine: scripts/typst/prova.typ (variante T3) e scripts/typst/prova_copertina.typ (C1), scelte dell'utente 2026-12-04/05.

// ---------- parametri (T3) ----------
#let st = (
  serif: "IBM Plex Serif", sans: "IBM Plex Sans", mono: "DejaVu Sans Mono", corpo: 9.5pt, interlinea: 0.75em,
  pagina: (19cm, 25.5cm), margini: (inside: 2.4cm, outside: 2.2cm, top: 2.4cm, bottom: 2.6cm),
  inchiostro: rgb("#1A1F2B"), accento: rgb("#E0A100"), scuro: rgb("#14202E"),
  chip: (D: rgb("#0E7C66"), S: rgb("#B45309"), O: rgb("#7C3AED")),
)
#let grigio = rgb("#6B6B6B")
#let griglia = rgb("#E3E3E3")
#let arancio-claude = rgb("#D97757")

// ---------- etichette, marcatori, codici ----------
// chip("D"), chip("D", q: "via stampa"), chip("D", q: "proiezione della fonte")
#let chip(l, q: none) = {
  text(font: st.sans, size: 0.66em, weight: "bold", fill: st.chip.at(l), "[" + l + "]")
  if q != none { text(font: st.sans, size: 0.66em, fill: grigio, " " + q) }
}
#let daconf(s) = highlight(fill: rgb("#FFF0A8"), extent: 1pt,
  text(font: st.sans, size: 0.68em, " da confermare: " + s + " "))
#let srcinline(s) = text(font: st.sans, size: 0.66em, fill: grigio, " " + s)

// compatibilità con pandoc (funzioni del suo modello completo)
#let blockquote(body) = quote(block: true, body)
#let horizontalrule = line(length: 100%, stroke: 0.5pt + griglia)

// ---------- marchio di Claude ----------
#let logo(col, h) = {
  let svg = read("/libro/risorse/claude-logo.svg").replace("#000000", col.to-hex())
  image(bytes(svg), format: "svg", height: h)
}

#let titolo-cop = [Data center\ in Italia\ e a Milano]

// ---------- copertina C1 ----------
#let copertina(m) = page(margin: 0pt, fill: st.scuro, header: none, footer: none)[
  // trama di punti: decorativa, non rappresenta dati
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
    #text(font: st.sans, size: 44pt, weight: "bold", fill: white, tracking: -0.02em, m.at("titolo-cop", default: titolo-cop))
    #v(0.7cm)
    #rect(width: 2.4cm, height: 3pt, fill: st.accento)
    #v(0.4cm)
    #text(font: st.sans, size: 15pt, weight: "light", fill: white.darken(15%), m.sotto)
  ])
  #place(bottom + left, dx: 2cm, dy: -1.9cm, block(width: 15cm)[
    #set text(font: st.sans)
    #grid(columns: (auto, 1fr), column-gutter: 0.3cm, align: horizon,
      logo(arancio-claude, 0.75cm),
      text(size: 10pt, weight: "medium", fill: white)[Realizzato con Claude])
    #v(0.2cm)
    #text(size: 7pt, fill: white.darken(35%))[Pubblicazione indipendente, non affiliata ad Anthropic né da essa approvata.]
  ])
  #place(bottom + left, dx: 2cm, dy: -0.9cm, block(width: 15cm)[
    #set text(font: st.sans, size: 7pt, fill: white.darken(40%))
    #(if m.nota != "" and m.filigrana != "" [#m.nota · #m.filigrana] else [#m.nota#m.filigrana])
  ])
]

// ---------- nota sulla realizzazione (retro del frontespizio) ----------
#let colofone(m) = page(header: none, footer: none)[
  #v(1fr)
  #text(font: st.sans, size: 8.5pt, weight: "bold", tracking: 0.12em, fill: st.accento.darken(15%), upper[Nota sulla realizzazione])
  #v(0.5em)
  #grid(columns: (auto, 1fr), column-gutter: 0.5cm,
    logo(arancio-claude, 0.9cm),
    block[
      #set text(size: 0.92em)
      #m.at("realizzazione", default: [*Come è stato fatto questo libro.* Ricerca delle fonti, schede, calcoli, stesura dei capitoli, controllo delle cifre e impaginazione sono stati eseguiti con Claude, l'assistente di intelligenza artificiale di Anthropic, sotto la direzione e la revisione di chi cura il volume. Le scelte editoriali, le domande e la revisione finale sono umane.])

      #m.at("non-e", default: [*Che cosa non è.* Questo libro non è una pubblicazione di Anthropic, non è stato commissionato, rivisto o approvato da Anthropic e non esprime posizioni di Anthropic. Il nome Claude e il relativo marchio compaiono solo per dichiarare lo strumento usato; sono marchi di Anthropic.])

      #m.at("lettura", default: [*Che cosa significa per chi legge.* Ogni affermazione quantitativa rimanda a una fonte in nota ed è etichettata come dato verificato [D], stima propria [S] od opinione di un attore [O]. Un modello di linguaggio può sbagliare: le cifre vanno lette con le loro fonti, non sulla fiducia.])
    ])
  #v(1.2em)
  #line(length: 100%, stroke: 0.4pt + griglia)
  #v(0.5em)
  #set text(font: st.sans, size: 7pt, fill: grigio)
  #m.titolo. #m.sotto. #m.edizione \
  Composto in IBM Plex Serif e IBM Plex Sans (SIL Open Font License) con Typst. \
  Claude e il marchio di Claude sono marchi di Anthropic, PBC, usati qui solo per indicare lo strumento impiegato.
]

// ---------- testata del capitolo ----------
// Il titolo del capitolo è un heading di livello 1 (per indice e testatine); l'etichetta "Capitolo N" è in supplement.
#let capitolo(num, titolo) = {
  pagebreak(weak: true)
  counter(footnote).update(0)
  heading(level: 1, supplement: [#num], outlined: true, titolo)
}

#let apparato(titolo) = {
  pagebreak(weak: true)
  counter(footnote).update(0)
  heading(level: 1, supplement: none, outlined: true, titolo)
}

// ---------- fonti di fine capitolo ----------
#let fonti(voci) = {
  heading(level: 2, outlined: false, "Fonti citate nel capitolo")
  set text(font: st.sans, size: 7.2pt)
  set par(justify: false, leading: 0.5em, hanging-indent: 1.2em, spacing: 0.7em)
  for (c, testo, url) in voci {
    par[#text(weight: "bold", fill: st.accento, c) #h(0.3em) #testo#if url != "" [. #link(url)[#text(fill: grigio, url)]] else [.]]
  }
}

// ---------- impostazione del libro ----------
#let libro(m, body) = {
  set document(title: m.titolo)
  set text(font: st.serif, size: st.corpo, lang: "it", hyphenate: true, fill: st.inchiostro)
  set par(justify: true, leading: st.interlinea, spacing: 1.05em)
  show raw: set text(font: st.mono, size: 0.82em)
  set page(width: st.pagina.at(0), height: st.pagina.at(1), margin: st.margini,
    header: context {
      let p = here().page()
      // nessuna testatina nella pagina d'apertura di un capitolo
      let aperture = query(heading.where(level: 1)).filter(h => h.location().page() == p)
      if aperture.len() == 0 {
        let prima = query(heading.where(level: 1).before(here()))
        if prima.len() > 0 {
          let cap = prima.last()
          set text(font: st.sans, size: 6.5pt, fill: grigio, tracking: 0.06em)
          upper(m.titolo); h(1fr)
          if cap.supplement != none [#cap.supplement · ]
          cap.body
        }
      }
    },
    footer: context {
      set text(font: st.sans, size: 6.5pt, fill: grigio)
      text(fill: st.accento.darken(10%), weight: "bold", m.filigrana); h(1fr)
      text(size: 8.5pt, fill: st.inchiostro, counter(page).display())
    })
  // titolo del capitolo: fascia scura
  show heading.where(level: 1): it => {
    set par(justify: false)
    set text(hyphenate: false)
    block(width: 100%, fill: st.scuro, inset: (x: 0.6cm, y: 0.6cm), below: 0.8cm)[
      #if it.supplement != none {
        text(font: st.sans, size: 8pt, weight: "bold", tracking: 0.14em, fill: st.accento, upper(it.supplement))
        v(0.1cm)
      }
      #text(font: st.sans, size: 20pt, weight: "bold", fill: white, it.body)
    ]
  }
  show heading: set par(justify: false)
  show heading: set text(hyphenate: false)
  show heading.where(level: 2): it => block(above: 1.7em, below: 0.7em, sticky: true,
    text(font: st.sans, size: 1.15em, weight: "bold", fill: st.inchiostro, it.body))
  show heading.where(level: 3): it => block(above: 1.3em, below: 0.5em, sticky: true,
    text(font: st.sans, size: 1em, weight: "bold", fill: st.accento.darken(10%), it.body))
  set footnote.entry(separator: line(length: 22%, stroke: 0.4pt + grigio), gap: 0.45em, clearance: 1em)
  show footnote.entry: set text(font: st.sans, size: 7pt, fill: st.inchiostro.lighten(15%))
  show footnote.entry: set par(justify: false, leading: 0.5em)
  show footnote: set text(fill: st.accento.darken(10%), weight: "bold")
  set list(indent: 0.6em, body-indent: 0.5em)
  set enum(indent: 0.6em, body-indent: 0.5em)
  // figure: la numerazione è già nella didascalia ("Figura 2.1."), niente numero automatico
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
  show align: it => if it.body.func() == table { it.body } else { it }  // pandoc centra le tabelle
  show quote.where(block: true): it => block(above: 1em, below: 1em, inset: (left: 0.9em, y: 0.3em),
    stroke: (left: 1.5pt + st.accento), text(font: st.sans, size: 0.9em, it.body))
  copertina(m)
  colofone(m)
  // indice
  page(header: none)[
    #show outline.entry.where(level: 1): it => {
      v(0.5em)
      link(it.element.location(), [
        #set text(font: st.sans, size: 9pt)
        #if it.element.supplement != none [#text(fill: st.accento.darken(10%), weight: "bold", it.element.supplement) #h(0.5em)]
        #it.element.body #box(width: 1fr, repeat[.]) #it.page()
      ])
    }
    #text(font: st.sans, size: 20pt, weight: "bold", "Indice")
    #v(1cm)
    #outline(title: none, depth: 1)
  ]
  counter(page).update(1)
  body
}
