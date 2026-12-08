#!/usr/bin/env python3
# Scopo: controllare le regole formali della guida divulgativa (guida/LEGGIMI.md): niente etichette [D]/[S]/[O],
#        niente codici Fxxx o calcoli Cx-..., niente marcatori ⟦DA CONFERMARE⟧; note richiamate e definite,
#        al massimo 5 note per file; conteggio di parole, cifre e figure per capitolo.
# Input: guida/*.md (escluse indice.md e LEGGIMI.md), oppure i file passati come argomenti.
# Output: una riga per file su stdout; codice di uscita 1 se c'è almeno una violazione.
import pathlib, re, sys

RADICE = pathlib.Path(__file__).resolve().parent.parent
ESCLUSI = {"indice.md", "LEGGIMI.md"}
VIETATI = {
    "etichetta": re.compile(r"\[(?:D|S|O)(?:[ ,;\]])"),
    "codice fonte": re.compile(r"\bF\d{3}\b"),
    "codice calcolo": re.compile(r"\bC\d{1,2}-[A-Za-z]"),
    "marcatore": re.compile(r"⟦"),
}
RICHIAMO = re.compile(r"(?<!^)\[\^([^\]]+)\]", re.M)  # richiamo: non a inizio riga
DEFINIZIONE = re.compile(r"^\[\^([^\]]+)\]:", re.M)
CIFRA = re.compile(r"\b\d[\d.,]*\b")


def controlla(p):
    t = p.read_text(encoding="utf-8")
    corpo = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    problemi = []
    for nome, rx in VIETATI.items():
        n = len(rx.findall(corpo))
        if n:
            problemi.append(f"{nome} x{n}")
    rich, defi = set(RICHIAMO.findall(corpo)), set(DEFINIZIONE.findall(corpo))
    if rich - defi:
        problemi.append("note senza definizione: " + ",".join(sorted(rich - defi)))
    if defi - rich:
        problemi.append("definizioni non richiamate: " + ",".join(sorted(defi - rich)))
    if len(defi) > 5:
        problemi.append(f"note {len(defi)} > 5")
    testo = DEFINIZIONE.sub("", corpo)
    parole = len(re.findall(r"\w+", testo))
    cifre = len(CIFRA.findall(re.sub(r"^#.*$", "", testo, flags=re.M)))
    figure = len(re.findall(r"!\[", corpo))
    stato = "OK" if not problemi else "ERRORI: " + "; ".join(problemi)
    print(f"{p.name}: {parole} parole, {cifre} cifre, {len(defi)} note, {figure} figure — {stato}")
    return not problemi


def main():
    files = [pathlib.Path(a) for a in sys.argv[1:]] or sorted(
        f for f in (RADICE / "guida").glob("*.md") if f.name not in ESCLUSI)
    ok = all([controlla(f) for f in files])
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
