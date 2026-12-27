"""python pack.py YYYY-MM-DD batch.json indice.json  (Python + cryptography).
Input is a JSON list. Output is YYYY-MM-DD.enc and an updated indice.json.
Keep only the encrypted batch and index in Git. Never include a password.
"""
import base64,datetime,hashlib,json,os,re,sys
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.serialization import Encoding,PublicFormat
PUBLIC='04003e8f8b9b0dc9a9905c0455d880b32d531cdf9f91b6d7ca4093e551b83dd121c9ef4a0ad3236105cc599ba61b2d8ea5dd4224beb3f101017ddc752b77d6dd4e'
def seal(item):
    key=ec.generate_private_key(ec.SECP256R1())
    peer=ec.EllipticCurvePublicKey.from_encoded_point(ec.SECP256R1(),bytes.fromhex(PUBLIC))
    point=key.public_key().public_bytes(Encoding.X962,PublicFormat.UncompressedPoint)
    shared=key.exchange(ec.ECDH(),peer)
    iv=os.urandom(12)
    cipher=AESGCM(hashlib.sha256(shared+point).digest())
    data=cipher.encrypt(iv,json.dumps(item,ensure_ascii=False).encode(),None)
    return dict(zip('eic',[base64.b64encode(x).decode() for x in (point,iv,data)]))
def require(ok,msg):
    if not ok: raise ValueError(msg)
def check(t):
    multi=t['tipo']=='t23'
    require(t['tipo'] in ('t1','t23') and t['nivel'] in ('B2+','C1','C1+'),'tipo/nivel')
    require(t['t'] and t['sub'] and t['o'] and all(len(z)==4 and z[2].startswith('https://') and datetime.date.fromisoformat(z[3]) for z in t['o']),'fuente')
    if multi:
        a=t['textos']['A']
        texts={'A':' '.join([a['titulo'],*[' '.join(z) for z in a['datos']],a['nota']]),**{k:t['textos'][k]['texto'] for k in 'BCD'}}
        require(len(a['datos'])>=3 and all(len(texts[k].split())>=100 for k in 'BCD'),'textos')
        require(len(t['q4'])==5 and all(k in texts and c and c in texts[k] and w for s,k,c,w in t['q4']),'q4')
        require(200<=sum(len(p.split()) for p,w in t['mod'])<=230 and len(t['mod'])>=3,'modelo')
        require(len(t['f'])>=4 and len(t['d'])>=2 and all(len(z['o'])==3 and sum(x[1] for x in z['o'])==1 for z in t['d']),'ideas')
        require(len(t['quien'])==3 and sum(z[1] for z in t['quien'])==1 and all(t['uso'][k] for k in 'ABCD'),'lector y uso')
        require(t['gen'] in ['report','essay','article','email','letter','review'] and 2<=t['q'].count('<p>')<=3 and '<g>' in t['q'] and '<r>' in t['q'],'writing')
        tf,g=t['q5'],t['q6']
    else:
        texts=dict(enumerate(t['p']))
        require(len(texts)==5 and all(len(v.split())>=85 for v in texts.values()),'p')
        require(set(t['h'])==set('ABCDEF') and len(set(t['h'].values()))==6 and len(t['a'])==len(set(t['a']))==5 and set(t['a'])<=set(t['h']),'títulos')
        require(len(t['w'])==len(t['k'])==5 and all(c and c in texts[i] for i,c in enumerate(t['k'])),'citas')
        tf,g=t['tf'],t['g']
    words=sum(len(v.split()) for v in texts.values())
    require(650<=words<=750,f"{t['t']} {words} palabras")
    require(len(tf)==8 and sum(z[1] for z in tf)==5 and len(set(z[0] for z in tf))==8,'afirmaciones')
    for z in tf:
        require(z[1] in (0,1) and z[-1] and z[-2] and any(z[-2] in v for v in ([texts[z[2]]] if multi else texts.values())),'evidencia '+str(z))
    require(len(g)==5 and len({z['a'][0].lower() for z in g})==5,'huecos')
    for z in g:
        v=texts[z['x' if multi else 'p']]
        require(z['s'].count('___')==1 and z['w'] and all(1<=len(a.split())<=3 and re.search(r'(?<!\\w)'+re.escape(a)+r'(?!\\w)',v,re.I) for a in z['a']),'hueco '+str(z))
    require(len(t['v'])>=8 and all(a and b and any(a in v for v in texts.values()) for a,b in t['v']),'vocabulario')
    print(t['t'],words)
def main(day,src,idx):
    date=datetime.date.fromisoformat(day)
    index=json.loads(Path(idx).read_text())
    batch=json.loads(Path(src).read_text())
    require(day not in index,'ya existe')
    kinds=['t1','t1']+(['t23'] if date.weekday() in (0,2,4) or day=='2026-12-27' else [])
    require([t['tipo'] for t in batch]==kinds,'lote incompleto')
    used={h for hashes in index.values() for h in hashes}
    hashes=[]
    for i,t in enumerate(batch):
        check(t)
        t.update(id='di'+day.replace('-','')+str(i),dia=day)
        for z in t['o']:
            h=hashlib.sha256(z[2].split('?')[0].rstrip('/').encode()).hexdigest()[:24]
            require(h not in used and h not in hashes,'fuente repetida')
            hashes.append(h)
    index[day]=hashes
    Path(day+'.enc').write_text(json.dumps({'n':[seal(t) for t in batch]},separators=(',',':')))
    Path(idx).write_text(json.dumps(index,sort_keys=True))
if __name__=='__main__':main(*sys.argv[1:])
