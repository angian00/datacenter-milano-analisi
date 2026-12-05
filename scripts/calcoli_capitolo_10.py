#!/usr/bin/env python3
"""Conteggi [S] del capitolo 10 (blocco C10.3, bozza della rassegna dei progetti).

Scopo: contare le righe della rassegna per stato, regione, provincia, tipo di prova,
grandezza di potenza e completezza dei campi, per i conteggi citati nel capitolo 10.
Non somma potenze ne' investimenti (grandezze e perimetri diversi; programmi e siti
si sovrappongono): conta solo righe.
Input: dati/progetti_data_center.csv (33 righe, congelato in C10.2).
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
    'Gli importi non si sommano: i programmi possono includere siti con una riga propria (P014/P024, P014/P009, P015/P019).',
    {'programmi': inv_prog, 'altre_righe': inv_siti})

date = sorted(r['data_stato'] for r in righe if ha(r, 'data_stato'))
add('C10-date', 'Date dello stato: estremi e distribuzione per anno',
    'minimo, massimo, conteggio per anno del campo data_stato',
    'La data e' "'" ' quella a cui la fonte attesta lo stato (spesso la data dell\'articolo), non la data dell\'atto.',
    {'righe_con_data': len(date), 'prima': date[0], 'ultima': date[-1],
     'per_anno': dict(sorted(collections.Counter(d[:4] for d in date).items())),
     'righe_2026_da_settembre': sum(d >= '2026-09-01' for d in date)})

add('C10-sovrapposizioni', 'Coppie di righe con possibile sovrapposizione segnalata nel dataset',
    'elenco dalle note del dataset e da dati/LEGGIMI_progetti.md',
    'Nessuna sovrapposizione e' "'" ' provata su atti, salvo P024 dichiarata parte di P014 dall\'operatore e dal decreto (sigla MXP2).',
    {'coppie': ['P024/P014', 'P009/P014', 'P027/P013', 'P028/P013', 'P010/P015', 'P019/P015', 'P032/P016',
                'P005/P029', 'P005/P030', 'P001/P002', 'P008/P009'], 'n': 11})

add('C10-IT-su-installato', 'Potenze IT dichiarate dagli operatori rispetto alla potenza IT installata (F091, fine 2025)',
    'q [%] = 100 * MW IT dichiarati / MW IT installati (414 per Milano, 609 per l\'Italia)',
    'Ordine di grandezza, non crescita: le potenze dichiarate sono di progetto (esercizio non verificato), 414 MW IT e' "'" ' una ricostruzione (A017); il perimetro di "Milano" in F091 non e' "'" ' precisato. Fonti: F049, F051, F091.',
    {'P024_32_su_414_pct': round(100 * 32 / 414, 1), 'MXP1_MXP2_96_su_414_pct': round(100 * 96 / 414, 1),
     'P023_30_su_609_pct': round(100 * 30 / 609, 1)})
calc[-1]['fonti'] = ['F049', 'F051', 'F091']

out = dict(capitolo=10, generato_da='scripts/calcoli_capitolo_10.py', calcoli=calc)
os.makedirs(R + 'scenari', exist_ok=True)
json.dump(out, open(R + 'scenari/capitolo_10_calcoli.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for c in calc:
    print(c['id'], json.dumps(c['risultati'], ensure_ascii=False))
