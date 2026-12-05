// Scopo: prove della copertina T3 con il marchio di Claude e l'avvertenza «realizzato con Claude, non è materiale
//        ufficiale Anthropic» (richiesta dell'utente, 2026-12-05), più la pagina degli apparati iniziali con l'avvertenza estesa.
// Input: scripts/typst/prova.typ (stile T3), libro/risorse/claude-logo.svg (marchio monocromatico, colore impostato qui).
// Output: report/prove_impaginazione/copertina_prove.pdf (tre varianti); con --input scelta=1, report/prove_impaginazione/copertina.pdf (C1, scelta dall'utente il 2026-12-05)
// Uso: typst compile --root . scripts/typst/prova_copertina.typ report/prove_impaginazione/copertina_prove.pdf

#import "prova.typ": stili, titolo-cop

// con --input scelta=1 esce solo la copertina scelta (C1) e la pagina degli apparati, senza etichette di variante
#let scelta = sys.inputs.at("scelta", default: "0") == "1"
#let st = stili.T3
#let arancio-claude = rgb("#D97757")

#let m = (
  titolo: "Data center in Italia e a Milano",
  sotto: "Che cosa dicono i dati",
  temi: "Domanda, energia, acqua, territorio, norme",
  nota: "Titolo e sottotitolo provvisori",
  filigrana: "PROVA DI COPERTINA · 5 dicembre 2026 · non per la diffusione",
)

// marchio di Claude, ricolorato
#let logo(col, h) = {
  let svg = read("/libro/risorse/claude-logo.svg").replace("#000000", col.to-hex())
  image(bytes(svg), format: "svg", height: h)
}

#let avv-breve = [Realizzato con Claude, l'assistente di intelligenza artificiale di Anthropic. Non è una pubblicazione di Anthropic né è da essa approvato.]

#let avv-estesa = [
  *Come è stato fatto questo libro.* Ricerca delle fonti, schede, calcoli, stesura dei capitoli, controllo delle cifre e impaginazione sono stati eseguiti con Claude, l'assistente di intelligenza artificiale di Anthropic, sotto la direzione e la revisione di chi cura il volume. Le scelte editoriali, le domande e la revisione finale sono umane.

  *Che cosa non è.* Questo libro non è una pubblicazione di Anthropic, non è stato commissionato, rivisto o approvato da Anthropic e non esprime posizioni di Anthropic. Il nome Claude e il relativo marchio compaiono solo per dichiarare lo strumento usato; sono marchi di Anthropic.

  *Che cosa significa per chi legge.* Ogni affermazione quantitativa rimanda a una fonte in nota ed è etichettata come dato verificato [D], stima propria [S] od opinione di un attore [O]. Un modello di linguaggio può sbagliare: le cifre vanno lette con le loro fonti, non sulla fiducia.
]

// trama di punti della T3 (decorativa)
#let trama(righe: 9) = for r in range(righe) {
  for c in range(14) {
    place(top + left, dx: 7.2cm + c * 0.8cm, dy: 1.6cm + r * 0.8cm,
      circle(radius: 1.1pt, fill: white.transparentize(if calc.rem(r + c, 5) == 0 { 40% } else { 82% })))
  }
}

#let blocco-titolo = block(width: 15cm)[
  #text(font: st.sans, size: 8.5pt, weight: "bold", tracking: 0.16em, fill: st.accento, upper(m.temi))
  #v(0.45cm)
  #set par(justify: false, leading: 0.16em)
  #text(font: st.sans, size: 44pt, weight: "bold", fill: white, tracking: -0.02em, titolo-cop)
  #v(0.7cm)
  #rect(width: 2.4cm, height: 3pt, fill: st.accento)
  #v(0.4cm)
  #text(font: st.sans, size: 15pt, weight: "light", fill: white.darken(15%), m.sotto)
]

#let etichetta-variante(s) = if not scelta { place(top + right, dx: -0.6cm, dy: 0.5cm,
  text(font: st.sans, size: 7pt, fill: white.darken(50%), s)) }

#set page(width: st.pagina.at(0), height: st.pagina.at(1), margin: 0pt)
#set text(lang: "it", font: st.sans)

// ---------- C1: marchio piccolo in basso, sopra la nota, con riga di avvertenza ----------
#page(fill: st.scuro)[
  #etichetta-variante[C1 · marchio in basso, arancio Claude]
  #trama()
  #place(top + left, dx: 2cm, dy: 10.4cm, blocco-titolo)
  #place(bottom + left, dx: 2cm, dy: -1.9cm, block(width: 15cm)[
    #grid(columns: (auto, 1fr), column-gutter: 0.3cm, align: horizon,
      logo(arancio-claude, 0.75cm),
      text(size: 10pt, weight: "medium", fill: white)[Realizzato con Claude])
    #v(0.2cm)
    #text(size: 7pt, fill: white.darken(35%), [Pubblicazione indipendente, non affiliata ad Anthropic né da essa approvata.])
  ])
  #place(bottom + left, dx: 2cm, dy: -0.9cm, block(width: 15cm)[
    #set text(size: 7pt, fill: white.darken(40%))
    #m.nota · #m.filigrana
  ])
]

#if not scelta [
// ---------- C2: marchio grande nella trama, in alto a destra ----------
#page(fill: st.scuro)[
  #etichetta-variante[C2 · marchio nella trama, in alto]
  #trama(righe: 7)
  #place(top + left, dx: 13.4cm, dy: 6.6cm, box(fill: st.scuro, inset: 0.35cm, logo(arancio-claude, 2.4cm)))
  #place(top + left, dx: 2cm, dy: 10.4cm, blocco-titolo)
  #place(bottom + left, dx: 2cm, dy: -1.3cm, block(width: 15cm)[
    #set text(size: 7pt, fill: white.darken(35%))
    #set par(leading: 0.5em)
    #avv-breve \
    #text(fill: white.darken(50%))[#m.nota · #m.filigrana]
  ])
]

// ---------- C3: fascia chiara al piede, marchio bianco su arancio ----------
#page(fill: st.scuro)[
  #etichetta-variante[C3 · fascia al piede]
  #trama()
  #place(top + left, dx: 2cm, dy: 10.4cm, blocco-titolo)
  #place(bottom + left, rect(width: 100%, height: 2.6cm, fill: white.darken(4%)))
  #place(bottom + left, dx: 2cm, dy: -0.85cm, block(width: 15cm)[
    #grid(columns: (auto, 1fr), column-gutter: 0.35cm, align: horizon,
      box(fill: arancio-claude, inset: 0.14cm, radius: 2pt, logo(white, 0.55cm)),
      [
        #set par(leading: 0.45em, justify: false)
        #text(size: 8.5pt, weight: "semibold", fill: st.inchiostro)[Generato con Claude] \
        #text(size: 6.8pt, fill: st.inchiostro.lighten(30%))[Non è una pubblicazione di Anthropic né è da essa approvato. #m.nota.]
      ])
  ])
  #place(bottom + right, dx: -0.6cm, dy: -0.25cm, text(size: 5.5pt, fill: st.inchiostro.lighten(50%), m.filigrana))
]

]

// ---------- apparati iniziali: retro del frontespizio (colophon) ----------
#page(fill: white, margin: st.margini)[
  #set text(font: st.serif, size: st.corpo, fill: st.inchiostro)
  #set par(justify: true, leading: st.interlinea, spacing: 1em)
  #place(top + right, dx: 1.6cm, dy: -1.9cm,
    if not scelta { text(font: st.sans, size: 7pt, fill: rgb("#6B6B6B"), [apparati iniziali · retro del frontespizio]) })
  #v(1fr)
  #text(font: st.sans, size: 8.5pt, weight: "bold", tracking: 0.12em, fill: st.accento.darken(15%), upper[Nota sulla realizzazione])
  #v(0.5em)
  #grid(columns: (auto, 1fr), column-gutter: 0.5cm,
    logo(arancio-claude, 0.9cm),
    block[#set text(size: 0.92em); #avv-estesa])
  #v(1.2em)
  #line(length: 100%, stroke: 0.4pt + rgb("#E3E3E3"))
  #v(0.5em)
  #set text(font: st.sans, size: 7pt, fill: rgb("#6B6B6B"))
  #m.titolo. #m.sotto. Bozza di dicembre 2026. \
  Composto in IBM Plex Serif e IBM Plex Sans (SIL Open Font License) con Typst. \
  Claude e il marchio di Claude sono marchi di Anthropic, PBC, usati qui solo per indicare lo strumento impiegato.
]
