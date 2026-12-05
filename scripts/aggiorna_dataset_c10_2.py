#!/usr/bin/env python3
# Nota: dopo l'esecuzione F206 e F209 sono stati rimossi a mano (duplicati di F013 e F195).
# Scopo: aggiornamento una tantum (blocco C10.2) di registro fonti e dataset dei progetti, dalle schede F188-F212.
# Input: fonti/registro.csv, dati/progetti_data_center.csv. Output: gli stessi file aggiornati (non rieseguire).
import csv
from pathlib import Path
R=Path(__file__).resolve().parent.parent
def leggi(p):
    with p.open(newline="",encoding="utf-8") as f:
        d=csv.DictReader(f); return d.fieldnames,list(d)
def scrivi(p,c,r):
    t=p.with_suffix(".tmp")
    with t.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=c,lineterminator="\n" if b"\r\n" not in p.read_bytes() else "\r\n"); w.writeheader(); w.writerows(r)
    t.replace(p)

reg=R/"fonti/registro.csv"; c,r=leggi(reg)
assert not any(x["id"]=="F204" for x in r)
L="https://www.regione.lombardia.it/ambiente-e-territorio/"
G="https://www.ilgiorno.it/"
nuove=[
("F204","Red procedimenti autorizzatori progetti data center","Regione Lombardia",L+"red-procedimenti-autorizzatori-progetti-data-center","primaria","2026-09-02","alta","Data = ultimo aggiornamento della pagina; nessun elenco di progetti."),
("F205","Data center in arrivo, Segrate è pronta: Impatto limitato, nuova vita ad aree dismesse e lavoro","Il Giorno",G+"milano/cronaca/segrate-data-center--dc575f56","stampa","2024-07-07","media","Intervista al sindaco; nessun atto citato."),
("F206","Procedimento Unico Centri Dati (procedimenti in corso)","Regione Lombardia",L+"autorizzazione-ambientali/autorizzazione-integrata-ambientale-aia/procedimento-unico-centri-dati","primaria","2026-11-24","alta","Data = aggiornamento della pagina; tabella dei procedimenti senza righe."),
("F207","Data center in Italia, 14 progetti già approvati: quali sono","L'Indipendente","https://www.lindipendente.online/2025/11/15/data-center-in-italia-14-progetti-gia-approvati-quali-sono/?pdf=164593","stampa","2025-11-15","bassa","Riepilogo senza atti; non usato per dati o stato."),
("F208","Milano nel cuore della corsa al gigawatt: la mappa dell'assedio dei data center","Affaritaliani","https://www.affaritaliani.it/milano/milano-nel-cuore-della-corsa-al-gigawatt-la-mappa-dellassedio-dei-data-center.html","stampa","2026-11-10","media","Nessun atto citato."),
("F209","Guerra al data center, CasaleRespira: chiediamo risposte a nome dei cittadini","Il Giorno (Lodi)",G+"lodi/cronaca/guerra-al-data-center-casalerespira-chiediamo-risposte-a-nome-dei-cittadini-jkhi9hjj","stampa","2026-08-06","media","Identificazione con P007 da confermare."),
("F210","Data center Casalpusterlengo: il comitato CasaleRespira chiede approfondimenti dopo la risposta della Regione","Il Giorno (Lodi)",G+"lodi/cronaca/data-center-casalpusterlengo-2ce7120f","stampa","2026-09-13","media","Risposta regionale riferita dal comitato, atto non letto."),
("F211","Adriatic DC: Brindisi","Baxtel (database commerciale)","https://baxtel.com/data-center/adriatic-dc-brindisi","secondaria","non indicata","bassa","Aggregatore senza fonti; non usare per dati."),
("F212","Techbau: Trino Campus","Baxtel (database commerciale)","https://baxtel.com/data-center/techbau-trino-campus","secondaria","non indicata","bassa","Aggregatore senza fonti; non usare per dati."),
]
for n in nuove:
    r.append(dict(zip(c,[n[0],n[1],n[2],n[3],n[4],n[5],"2026-12-05",n[6],n[7]+" Scheda da sotto-agente (haiku)."])))
scrivi(reg,c,r)

ds=R/"dati/progetti_data_center.csv"; c,r=leggi(ds)
P={x["id_progetto"]:x for x in r}
assert "P028" not in P
NV="non verificato"
def nota(i,t): P[i]["note"]=P[i]["note"].rstrip(". ")+". "+t
def fonti(i,*f): P[i]["fonti"]=";".join(P[i]["fonti"].split(";")+list(f))

P["P003"].update(proponente="CyrusOne (secondo la stampa, 2024)",
 posizioni_enti_locali="Sindaco di Segrate (luglio 2024): favorevole; impatto minore dell'ipotesi logistica precedente, recupero di volumetrie esistenti [O]",
 posizioni_comitati_e_altri="Segrate Libera (blog di un attivista): contrario; chiede di valutare insieme le fasi e il secondo edificio [O]",
 tipo_fonte="primaria (solo titolo); stampa; advocacy_contro")
fonti("P003","F189","F205")
nota("P003","C10.2: il blog F189 attribuisce 132 MWt della fase 1 al decreto MASE 470/2025 (non letto); stato non verificato. La pagina regionale dei procedimenti unici non elenca progetti al 24/11/2026 [F206]")
fonti("P004","F190"); P["P004"]["tipo_fonte"]="primaria (solo titolo); advocacy_pro"
P["P004"]["posizioni_comitati_e_altri"]="Noovle (proponente): presenta il recupero di calore per il teleriscaldamento, oltre 5.000 abitazioni servite [O]"
nota("P004","C10.2: il proponente dichiara un sito di circa 90.000 mq (perimetro non precisato) e circa 3.500 t/anno di CO2 evitate, sua stima [O] [F190]; non verificati sugli atti")
nota("P005","C10.2: la stampa descrive a Bornasco anche i progetti di P029 e P030 [F188]; relazione con questo procedimento non provata. Un riepilogo di stampa senza atti riporta un'altra soglia di potenza termica [F207], non usata")
fonti("P006","F208")
P["P006"].update(data_stato="2026-11-10",
 posizioni_enti_locali="Presidente Municipio 5: preoccupazione per la vicinanza alle case, tema prematuro [O]; Municipio 5: contrario secondo Affaritaliani (10/11/2026), senza nome della persona [O]; capogruppo PD in Regione (non ente locale): contrario [O]; Comune di Milano: nessuna posizione riportata",
 posizioni_comitati_e_altri="Redazione de Il Sud Milano: contraria alla vicinanza alle case [O]; comitati di quartiere: contrari secondo Affaritaliani, senza nomi [O]")
nota("P006","C10.2: F208 parla di trattativa con un fondo internazionale non nominato e di potenza di «decine di MW» (non quantificata, senza atto); nessuna istanza riportata")
fonti("P007","F209","F210")
nota("P007","C10.2: secondo la stampa la verifica di assoggettabilità a VAS era in corso ad agosto 2026 [F209]; a settembre 2026 il comitato riferisce una risposta della Regione che chiede di approfondire energia, acqua, suolo e ambiente [F210] [D via stampa]. Esito non trovato. F209 chiama l'area Lever Gibbs e non cita Cimi: identificazione da confermare")
fonti("P017","F212")
nota("P017","C10.2: nessun atto o notizia datata dopo il 24/7/2026 trovata; un aggregatore indica il 2029 [F212], diverso dal 2028 sopra, senza fonte")
fonti("P021","F211")
nota("P021","C10.2: nessun atto del 2026 trovato; un aggregatore riferisce che a luglio 2026 non risultavano domande formali [F211], senza atti citati: non verificato")

def riga(i,**k):
    x={f:NV for f in c}; x["id_progetto"]=i; x["regione"]="Lombardia"; x.update(k); r.append(x)
riga("P028",nome="Amazon, Zibido San Giacomo (via Longarone)",proponente="Amazon",comune="Zibido San Giacomo",provincia="MI",
 potenza_altra_valore="61,9",potenza_altra_definizione="MW, definizione non specificata (stampa)",stato="istanza",data_stato="2026-09-01",
 fonti="F191",tipo_fonte="stampa",prova="D via stampa",note="C10.2: in fase di VIA secondo la stampa; fascicolo non letto. Possibile parte di P013: relazione non provata")
riga("P029",nome="Data center Bornasco (progetto Microsoft)",proponente="Microsoft",comune="Bornasco",provincia="PV",
 fonti="F188",tipo_fonte="stampa",prova="D via stampa",note="C10.2: lotto di circa 165.000 mq secondo la stampa (28/5/2025). Relazione con P005 non provata: possibile sovrapposizione")
riga("P030",nome="Data center Bornasco (progetto Vld)",proponente="Vld",comune="Bornasco",provincia="PV",
 potenza_altra_valore="inferiore a 50",potenza_altra_definizione="MW indicativi dichiarati dal proponente, contestati; definizione non specificata",
 fonti="F188",tipo_fonte="stampa",prova="D via stampa",note="C10.2: lottizzazione approvata in giunta il 3/4/2025 secondo la stampa (non è un'autorizzazione del data center). Relazione con P005 non provata")
riga("P031",nome="Data center MIL03, Settimo Milanese",proponente="Microsoft 4825 Italy S.r.l.",comune="Settimo Milanese",provincia="MI",
 potenza_altra_valore="64",potenza_altra_definizione="MW termici dei generatori di emergenza",stato="istanza",data_stato="2023-02-20",
 fonti="F142;F182",tipo_fonte="primaria",prova="D",note="C10.2: verifica di assoggettabilità a VIA; esito non verificato, lo stato è quello del documento del 2023. Potenze elettriche dei documenti (definizioni diverse) non inserite in potenza_prelievo_mw")
riga("P032",nome="Data center ML9, Settimo Milanese",proponente="Equinix Hyperscale 2 (ML9) S.r.l.",comune="Settimo Milanese",provincia="MI",
 stato="istanza",fonti="F153",tipo_fonte="primaria",prova="D",note="C10.2: verifica di assoggettabilità a VIA (VER0037-MA); data ed esito non verificati. Possibile parte di P016: relazione non provata")
riga("P033",nome="Data center Intred, Brescia (via Milano)",proponente="Data Center Intred SpA",comune="Brescia",provincia="BS",
 fonti="F183",tipo_fonte="primaria",prova="D",note="C10.2: noto da una valutazione di impatto acustico allegata a una variante al PGT (documento di parte); potenza e stato non verificati")
scrivi(ds,c,r)
