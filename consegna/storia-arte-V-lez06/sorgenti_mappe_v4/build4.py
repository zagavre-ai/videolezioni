import json,sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from defs import MAPS
from layout4 import M1_PAGES,M2_PAGES
PAGES={'M1':M1_PAGES,'M2':M2_PAGES}
def data(nome,pagina=1):
    M=MAPS[nome]; J=json.load(open(f'{HERE}/map_{nome}.json'))
    BX={b['id']:b for b in M['boxes']}
    pages=[]
    for pi,pg in enumerate(PAGES[nome]):
        a,b=pg['steps']; steps=[]
        for si in range(a,b+1):
            s=J['steps'][si]; ov=pg.get('over',{}).get(si,{})
            steps.append(dict(t0=s['t0'],t1=s['t1'],boxes=ov.get('boxes',s['boxes']),arrows=[tuple(x) for x in s['arrows']],hl=s['hl']))
        boxes=[]
        for id,v in pg['place'].items():
            x,y,w=v[:3]; ex=v[3] if len(v)>3 else {}
            if ex.get('cx'):
                from PIL import Image
                iw,ih_=Image.open(f'{HERE}/img/{BX[id]["img"]}.jpg').size; w=round(ex['ih']*iw/ih_)+34; x=x-w//2
            src=BX[id]; bx=dict(id=id,x=x,y=y,w=w,cls=src['cls'],html=src['html'],img=src.get('img'),ih=ex.get('ih',260),horiz=ex.get('horiz',0),ctx=id in pg['ctx'])
            boxes.append(bx)
        # le frecce: quelle del layout; devono coprire le frecce dei passi
        have={(a_['f'],a_['t']) for a_ in pg['arrows']}
        for st in steps:
            for f,t in st['arrows']:
                assert (f,t) in have,(nome,pi,f,t)
        for st in steps:
            for bid in st['boxes']: assert bid in pg['place'],(nome,pi,bid)
        pages.append(dict(boxes=boxes,arrows=pg['arrows'],steps=steps,t_in=steps[0]["t0"]-0.3 if pi else 0))
    return dict(titolo=M['titolo'],pagina=pagina,pages=pages,end=J['end'])
def write(nome):
    d=data(nome); h=open(f'{HERE}/tpl4.html').read().replace('__DATA__',json.dumps(d,ensure_ascii=False))
    p=f'{HERE}/map4_{nome}.html'; open(p,'w').write(h); json.dump(d,open(f'{HERE}/map4_{nome}.json','w'),ensure_ascii=False,indent=1); return p,d
if __name__=='__main__':
    for n in sys.argv[1:]: print(write(n)[0])
