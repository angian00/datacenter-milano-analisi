#!/usr/bin/env python3
"""Elenca o estrae singoli file da un archivio zip remoto senza scaricarlo tutto.

Scopo: leggere un solo documento da archivi pubblici molto grandi (per esempio gli «Elaborati PTUA 2025»,
       circa 342 MB) usando richieste HTTP Range: legge la fine dell'archivio, l'indice centrale e poi i
       soli byte del file richiesto. Richiede che il server accetti «Accept-Ranges: bytes».
Input: URL dello zip; facoltativi una parte del nome del file da estrarre e il percorso di uscita.
Output: senza argomenti aggiuntivi, l'elenco «dimensione nome»; altrimenti il file estratto.
Uso: python3 scripts/estrai_da_zip_remoto.py URL                      (elenco)
     python3 scripts/estrai_da_zip_remoto.py URL Elaborato_5.pdf out.pdf  (estrazione)
Nota: i file scaricati vanno in una cartella temporanea, non in git (fonti/raw/ è escluso).
"""
import sys,struct,zlib,urllib.request
URL=sys.argv[1]
def rng(a,b):
    r=urllib.request.Request(URL,headers={'Range':f'bytes={a}-{b}','User-Agent':'Mozilla/5.0'})
    return urllib.request.urlopen(r,timeout=120).read()
size=int(urllib.request.urlopen(urllib.request.Request(URL,method='HEAD',headers={'User-Agent':'Mozilla/5.0'}),timeout=60).headers['Content-Length'])
tail=rng(size-70000,size-1)
i=tail.rfind(b'PK\x05\x06')
cd_size,cd_off=struct.unpack('<II',tail[i+12:i+20])
z64=tail.rfind(b'PK\x06\x06')
if cd_off==0xFFFFFFFF and z64>=0:
    cd_size,cd_off=struct.unpack('<QQ',tail[z64+40:z64+56])
cd=rng(cd_off,cd_off+cd_size-1)
ents=[];p=0
while cd[p:p+4]==b'PK\x01\x02':
    meth,=struct.unpack('<H',cd[p+10:p+12]); csz,usz=struct.unpack('<II',cd[p+20:p+28])
    nl,el,cl=struct.unpack('<HHH',cd[p+28:p+34]); off,=struct.unpack('<I',cd[p+42:p+46])
    name=cd[p+46:p+46+nl]
    try: name=name.decode('utf-8')
    except: name=name.decode('cp437')
    ents.append((name,meth,csz,usz,off)); p+=46+nl+el+cl
if len(sys.argv)<4:
    for e in ents: print(e[3],e[0])
else:
    pat=sys.argv[2]; out=sys.argv[3]
    e=[e for e in ents if pat in e[0]][0]; name,meth,csz,usz,off=e
    h=rng(off,off+29); nl,el=struct.unpack('<HH',h[26:30])
    data=rng(off+30+nl+el,off+30+nl+el+csz-1)
    data=zlib.decompress(data,-15) if meth==8 else data
    open(out,'wb').write(data); print('estratto',name,len(data))
