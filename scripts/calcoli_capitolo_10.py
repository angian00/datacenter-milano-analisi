#!/usr/bin/env python3
"""Conteggi [S] del capitolo 10 (blocco C10.3, bozza della rassegna dei progetti).

Scopo: contare le righe della rassegna per stato, regione, provincia, tipo di prova,
grandezza di potenza e completezza dei campi, per i conteggi citati nel capitolo 10.
Non somma potenze ne' investimenti (grandezze e perimetri diversi; programmi e siti
si sovrappongono): conta solo righe.
Input: dati/progetti_data_center.csv (33 righe; congelato in C10.2, corretto in C10.4: P019 senza investimento).
Output: scenari/capitolo_10_calcoli.json.
Uso: python3 scripts/calcoli_capitolo_10.py
"""
import csv, json, collections, os

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
NV = 'non verificato'
righe = list(csv.DictReader(open(R + 'dati/progetti_data_center.csv', encoding='utf-8')))
PROGRAMMI = {'P013', 'P014', 'P015', 'P016'}
calc = []


def add(id, descr, formula, avv, ris):
    calc.append(dict(id=id, descrizione=descr, formula=formula,
                     fonti=['dati/progetti_data_center.csv'], avvertenze=avv, risultati=ris))


def ha(r, c):
    return r[c].strip() not in ('', NV)


def conta(chiave, sottoinsieme=None):
    rr = righe if sottoinsieme is None else sottoinsieme
    return dict(sorted(collections.Counter(chiave(r) for r in rr).items()))


lomb = [r for r in righe if r['regione'] == 'Lombardia']

add('C10-righe-totali', 'Righe della rassegna, programmi multi-sito e singoli progetti',
    'conteggio delle righe; programmi = P013-P016',
    'Righe, non siti: programmi e siti si sovrappongono.',
    {'righe': len(righe), 'programmi': sum(r['id_progetto'] in PROGRAMMI for r in righe),
     'altre_righe': sum(r['id_progetto'] not in PROGRAMMI for r in righe)})

add('C10-stato-regione', 'Righe per stato e per regione',
    'conteggio per coppia (stato, regione)',
    'Lo stato e' "'" 'e quello attestato dalla fonte alla data indicata, spesso dalla sola stampa.',
    {'per_regione': conta(lambda r: r['regione']),
     'per_stato': conta(lambda r: r['stato']),
     'per_stato_lombardia': conta(lambda r: r['stato'], lomb),
     'per_stato_altre_regioni': conta(lambda r: r['stato'], [r for r in righe if r['regione'] != 'Lombardia'])})

add('C10-province', 'Righe lombarde per provincia (campo provincia del dataset)',
    'conteggio per valore del campo provincia',
    'Due programmi sono registrati tra Milano e Lodi (MI; LO). I comuni lombardi non milanesi senza righe non sono progetti assenti.',
    {'per_provincia_lombardia': conta(lambda r: r['provincia'], lomb),
     'lombardia_in_MI_LO_PV': sum(r['provincia'] in ('MI', 'LO', 'PV', 'MI; LO') for r in lomb),
     'per_provincia_altre_regioni': conta(lambda r: r['provincia'], [r for r in righe if r['regione'] != 'Lombardia'])})

add('C10-prova', 'Righe per tipo di prova (campo prova)',
    'conteggio per valore del campo prova',
    'D = fonte primaria letta (puo' "'" ' essere una dichiarazione del proponente); D (solo titolo) = solo il titolo della pagina del procedimento.',
    {'per_prova': conta(lambda r: r['prova']),
     'per_prova_lombardia': conta(lambda r: r['prova'], lomb)})

campi = {'proponente': 'proponente', 'potenza_it_mw': 'potenza IT', 'potenza_prelievo_mw': 'potenza di prelievo',
         'potenza_altra_valore': 'altra grandezza di potenza', 'investimento_mld_eur': 'investimento dichiarato',
         'stato': 'stato', 'data_stato': 'data dello stato', 'posizioni_enti_locali': 'posizioni di enti locali',
         'posizioni_comitati_e_altri': 'posizioni di comitati e altri'}
add('C10-completezza', 'Righe con un valore diverso da "non verificato", per campo',
    'conteggio delle righe con campo valorizzato',
    'Un valore presente non e' "'" ' un valore verificato su atti: vedi il campo prova e le note.',
    {campi[c]: {'righe_con_valore': sum(ha(r, c) for r in righe), 'su': len(righe)} for c in campi})

termici = [r['id_progetto'] for r in righe if ha(r, 'potenza_altra_valore') and 'termic' in r['potenza_altra_definizione']]
altre = [r['id_progetto'] for r in righe if ha(r, 'potenza_altra_valore') and 'termic' not in r['potenza_altra_definizione']]
nessuna = [r['id_progetto'] for r in righe if not (ha(r, 'potenza_altra_valore') or ha(r, 'potenza_it_mw') or ha(r, 'potenza_prelievo_mw'))]
add('C10-grandezze-potenza', 'Righe per grandezza di potenza registrata',
    'classificazione per definizione della colonna potenza_altra_definizione ("termic" = MWt dei gruppi di emergenza)',
    'Grandezze diverse: non si sommano ne' "'" ' si convertono. P023 ha sia una potenza IT sia una potenza totale di sito.',
    {'potenza_IT': [r['id_progetto'] for r in righe if ha(r, 'potenza_it_mw')],
     'MWt_gruppi_emergenza': termici, 'MW_altra_o_non_definita': altre,
     'nessuna_potenza': nessuna, 'n_MWt': len(termici), 'n_altra': len(altre), 'n_nessuna': len(nessuna)})

inv_prog = [r['id_progetto'] for r in righe if ha(r, 'investimento_mld_eur') and r['id_progetto'] in PROGRAMMI]
inv_siti = [r['id_progetto'] for r in righe if ha(r, 'investimento_mld_eur') and r['id_progetto'] not in PROGRAMMI]
add('C10-investimenti', 'Righe con investimento dichiarato, programmi e siti',
    'conteggio; nessuna somma',
    'Gli importi non si sommano: i programmi possono includere siti con una riga propria (P014/P024, P014/P009). C10.4: P019 senza importo (i 2 mld erano citati da una consigliera di opposizione, non dichiarati).',
    {'programmi': inv_prog, 'altre_righe': inv_siti})

date = sorted(r['data_stato'] for r in righe if ha(r, 'data_stato'))
add('C10-date', 'Date dello stato: estremi e distribuzione per anno',
    'minimo, massimo, conteggio per anno del campo data_stato',
    'La data e' "'" ' quella a cui la fonte attesta lo stato (spesso la data dell\'articolo), non la data dell\'atto.',
    {'righe_con_data': len(date), 'prima': date[0], 'ultima': date[-1],
     'per_anno': dict(sorted(collections.Counter(d[:4] for d in date).items())),
     'righe_2026_da_settembre': sum(d >= '2026-09-01' for d in date)})

COPPIE = [
    ('P024/P014', 'provata', 'F044 colloca MXP2 a Settimo Milanese nel programma Vantage; F049 chiama MXP2 il secondo campus milanese dell\'operatore (sigla comune)'),
    ('P009/P014', 'probabile', 'F025 (integrazione R2 non riscontrata, A014) mette Tavazzano nel programma Vantage; F032 attribuisce a Vantage il campus della centrale EP con riconoscimento strategico; F044 non cita Tavazzano'),
    ('P027/P013', 'probabile', 'F045: proponente Amazon Data Services Italy a Rho/Pero; F025 (R2) e F046 (stampa) mettono Rho/Pero nel programma Amazon; F174 (Comune di Rho) cita l\'art. 13 DL 104/2023 per l\'intervento Rho/Pero senza nominare Amazon'),
    ('P028/P013', 'probabile', 'F191: Amazon a Zibido, via Longarone; F025 (R2) e F046 mettono Zibido nel programma Amazon; nessuna fonte collega la via Longarone al programma'),
    ('P010/P015', 'probabile', 'F032: EdgeConneX a Bertonico, interesse strategico nazionale e autorizzazione 2025; F025 (R2) mette Bertonico nel programma EdgeConneX'),
    ('P019/P015', 'probabile', 'F041: EdgeConneX a Opera; F025 (R2) mette Opera nel programma EdgeConneX; l\'articolo non cita il programma'),
    ('P032/P016', 'probabile', 'F153: Equinix Hyperscale 2 (ML9) a Settimo Milanese; F025 (R2) e F039 mettono Settimo Milanese nel programma Equinix; nessuna fonte cita ML9 nel programma'),
    ('P005/P029', 'incerta', 'F029: titolo senza proponente; F207 (riepilogo di stampa senza atti, affidabilita\' bassa) attribuisce a Microsoft i generatori di Bornasco, con una soglia diversa dal titolo'),
    ('P005/P030', 'incerta', 'nessuna fonte collega Vld al procedimento MASE 8791; F188 da\' per Vld meno di 50 MW indicativi, F029 oltre 50 MWt (grandezze diverse)'),
    ('P001/P002', 'incerta', 'F191 tratta K2 e Apto come progetti distinti; F046 non cita il procedimento 11503; nessun atto letto'),
    ('P008/P009', 'incerta', 'F032 tratta Tavazzano 5.0 e il campus Vantage come iniziative distinte senza escludere un collegamento'),
]
add('C10-sovrapposizioni', 'Coppie di righe con possibile sovrapposizione segnalata nel dataset',
    'elenco dalle note del dataset e da dati/LEGGIMI_progetti.md; per ogni coppia che cosa dicono le fonti (controllo C10.4)',
    'Nessuna sovrapposizione e' "'" ' provata su atti, salvo P024 parte di P014 per la sigla MXP2 comune al decreto e al comunicato dell\'operatore. "Probabile" = stesso proponente e stesso comune di un programma; non e' "'" ' una prova.',
    {'coppie': [c[0] for c in COPPIE], 'n': len(COPPIE),
     'per_grado': dict(collections.Counter(c[1] for c in COPPIE)),
     'dettaglio': [dict(coppia=c[0], grado=c[1], fonti=c[2]) for c in COPPIE]})

add('C10-IT-su-installato', 'Potenze IT dichiarate dai proponenti per un sito rispetto alla potenza IT installata (F091, fine 2025)',
    'q [%] = 100 * MW IT dichiarati / MW IT installati (414 per Milano, 609 per l\'Italia)',
    'Stessa grandezza (MW IT), ma il numeratore e' "'" ' una capacita' "'" ' di progetto dichiarata [O] (MXP2: due edifici, prima fase attesa nella primavera 2026; Sulcis: fase 1, "fino a circa 30 MW") e il denominatore lo stock installato a fine 2025 [D, F091]: ordine di grandezza, non crescita ne' "'" ' quota futura. Il perimetro di "Milano" in F091 non e' "'" ' precisato (A017). C10.4: tolto il rapporto 96/414 (MXP1+MXP2), perche' "'" ' lo stato di esercizio di MXP1 a fine 2025 non e' "'" ' verificato e il numeratore potrebbe essere gia' "'" ' in parte nel denominatore. Fonti: F049, F051, F091.',
    {'P024_32_su_414_pct': round(100 * 32 / 414, 1),
     'P023_30_su_609_pct': round(100 * 30 / 609, 1)})
calc[-1]['fonti'] = ['F049', 'F051', 'F091']

out = dict(capitolo=10, generato_da='scripts/calcoli_capitolo_10.py', calcoli=calc)
os.makedirs(R + 'scenari', exist_ok=True)
json.dump(out, open(R + 'scenari/capitolo_10_calcoli.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for c in calc:
    print(c['id'], json.dumps(c['risultati'], ensure_ascii=False))
