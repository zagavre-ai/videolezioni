import asyncio, html, os, sys
from playwright.async_api import async_playwright
HERE=os.path.dirname(os.path.abspath(__file__))
FONTS=os.path.join(HERE,'fonts')
CSS=f"""
@font-face{{font-family:'Bricolage Grotesque';src:url('file://{FONTS}/BricolageGrotesque-ExtraBold.ttf');font-weight:800}}
@font-face{{font-family:'Figtree';src:url('file://{FONTS}/Figtree-Regular.ttf');font-weight:400}}
@font-face{{font-family:'Figtree';src:url('file://{FONTS}/Figtree-Medium.ttf');font-weight:500}}
@font-face{{font-family:'Figtree';src:url('file://{FONTS}/Figtree-SemiBold.ttf');font-weight:600}}
@font-face{{font-family:'Figtree';src:url('file://{FONTS}/Figtree-Bold.ttf');font-weight:700}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1920px;height:1080px;background:#fff;position:relative;overflow:hidden;color:#0B1530;font-family:Figtree}}
.hd{{position:absolute;left:30px;top:26px;font:700 22px Figtree;letter-spacing:2.4px;color:#2060AF}}
.rule{{position:absolute;left:30px;right:30px;top:68px;height:2px;background:#E3E7EE}}
.leg{{position:absolute;right:30px;top:24px;display:flex;gap:22px;font:500 19px Figtree}}
.leg span{{display:flex;align-items:center;gap:8px}}
.leg i{{display:block;width:30px;height:26px;border-radius:7px;border:3px solid}}
.ft{{position:absolute;left:30px;top:1034px;font:700 21px Figtree;letter-spacing:1.4px;color:#2060AF}}
.n{{position:absolute;border:5px solid;border-radius:20px;padding:14px 24px;box-shadow:0 4px 10px rgba(11,21,48,.14)}}
.c{{background:#FADBC7;border-color:#EE914E;font:800 38px/1.14 'Bricolage Grotesque'}}
.y{{background:#FFF4BC;border-color:#D7B20B}}
.g{{background:#D2F3E2;border-color:#3CA36E}}
.b{{background:#D3EAF8;border-color:#4797D4}}
.h{{font:800 40px/1.15 'Bricolage Grotesque';border-radius:22px;padding:12px 26px}}
.bd{{font:500 37px/1.3 Figtree}}
.bd ul{{list-style:none}}
.bd li{{position:relative;padding-left:36px;margin:3px 0}}
.bd li:before{{content:'';position:absolute;left:8px;top:.6em;width:11px;height:11px;border-radius:50%;background:#0B1530}}
.bd li ul{{margin-top:2px}}
.bd li li:before{{width:9px;height:9px;border-radius:2px;left:10px;top:.62em}}
.bd b{{font-weight:700}}
.bd .t{{font-weight:700;margin-bottom:4px;display:block}}
.hl{{border-color:#FFE600 !important;border-width:9px;padding:10px 20px;box-shadow:0 4px 12px rgba(11,21,48,.25)}}
.h.hl{{padding:8px 22px}}
.dot{{position:absolute;right:-16px;top:-16px;width:30px;height:30px;border-radius:50%;background:#FFE600;border:5px solid #0B1530}}
.ln{{position:absolute;background:#11132C}}
.ar{{position:absolute;width:0;height:0;border-left:11px solid transparent;border-right:11px solid transparent;border-top:18px solid #11132C}}
"""
LEG=[('#FADBC7','#EE914E','Concetto centrale'),('#D3EAF8','#4797D4','Date e sequenze'),('#FFF4BC','#D7B20B','Parole chiave'),('#D2F3E2','#3CA36E','Esempi e opere'),('#E4D9F7','#8C62D6','Conseguenze')]
E_=html.escape
def node(id,cls,x,y,w,inner,hl,extra=''):
    c=cls+(' hl' if hl==id else '')
    dot='<div class="dot"></div>' if hl==id else ''
    return f'<div class="n {c}" style="left:{x}px;top:{y}px;width:{w}px;{extra}">{inner}{dot}</div>'
def li(t,sub=None):
    s=''
    if sub: s='<ul>'+''.join(f'<li>{x}</li>' for x in sub)+'</ul>'
    return f'<li>{t}{s}</li>'
CENTER='Che cosa sono il frumento, gli sfarinati e la molitura?'
# geometry
CX,CY,CW=740,92,440   # center card (as original)
def page(screen,vis,hl):
    out=[]
    out.append('<div class="hd">IL FRUMENTO E IL VALORE NUTRITIVO · LA MOLITURA E LE FARINE</div>')
    out.append('<div class="rule"></div>')
    out.append('<div class="leg">'+''.join(f'<span><i style="background:{f};border-color:{b}"></i>{t}</span>' for f,b,t in LEG)+'</div>')
    out.append('<div class="ft">SCIENZA E CULTURA DELL\'ALIMENTAZIONE</div>')
    out.append(node('c','c',CX,CY,CW,E_(CENTER),hl,'height:208px;padding:14px 22px;display:flex;align-items:center'))
    BUS=330
    def bus(xs):
        if not xs: return
        out.append(f'<div class="ln" style="left:{min(xs+[CX+CW/2])}px;width:{max(xs+[CX+CW/2])-min(xs+[CX+CW/2])}px;top:{BUS}px;height:4px"></div>')
        out.append(f'<div class="ln" style="left:{CX+CW/2-2}px;top:{CY+208}px;height:{BUS-CY-208+4}px;width:4px"></div>')
    HY=BUS+20
    if screen=='A':
        L,R=(30,900),(990,900)
        xsL=L[0]+L[1]/2; xsR=R[0]+R[1]/2
        bus([x for x,k in ((xsL,'h1'),(xsR,'h2')) if k in vis])
        if 'h1' in vis:
            out.append(f'<div class="ar" style="left:{xsL-11}px;top:{BUS}px"></div>')
            out.append(node('h1','y h',L[0],HY,L[1],'Parametro tecnologico: forza W',hl))
        if 'b1' in vis:
            out.append(f'<div class="ar" style="left:{xsL-11}px;top:{HY+100}px"></div>')
            out.append(node('b1','y bd',L[0],HY+122,L[1],'<ul>'+li('Indica capacità della farina di:',['trattenere CO₂','assorbire liquidi'])+li('Tipi di farine:',['deboli → biscotti','medie → pane','forti → pizze','speciali → panettoni'])+'</ul>',hl))
        if 'h2' in vis:
            out.append(f'<div class="ar" style="left:{xsR-11}px;top:{BUS}px"></div>')
            out.append(node('h2','y h',R[0],HY,R[1],'Tipi di frumento',hl))
        if 'b2' in vis:
            out.append(f'<div class="ar" style="left:{xsR-11}px;top:{HY+100}px"></div>')
            out.append(node('b2','g bd',R[0],HY+122,R[1],'<ul>'+li('Grano tenero → chicchi rotondi → farine per pane e prodotti da forno')+li('Grano duro → chicchi allungati e vitrei → semole per pasta secca')+'</ul>',hl))
    else:
        L,R=(30,880),(970,920)
        xsL=L[0]+L[1]/2; xsR=R[0]+R[1]/2
        bus([x for x,k in ((xsL,'h3'),(xsR,'h4')) if k in vis])
        if 'h3' in vis:
            out.append(f'<div class="ar" style="left:{xsL-11}px;top:{BUS}px"></div>')
            out.append(node('h3','y h',L[0],HY,L[1],'Classificazione legale (DPR 187/2001)',hl))
        if 'b3' in vis:
            out.append(f'<div class="ar" style="left:{xsL-11}px;top:{HY+100}px"></div>')
            out.append(node('b3','y bd',L[0],HY+122,L[1],'<span class="t">Basata su ceneri e proteine:</span><ul>'+''.join(li(x) for x in ['Tipo 00 (più raffinata)','Tipo 0','Tipo 1','Tipo 2','Integrale'])+'</ul>',hl))
        if 'h4' in vis:
            out.append(f'<div class="ar" style="left:{xsR-11}px;top:{BUS}px"></div>')
            out.append(node('h4','b h',R[0],HY,R[1],'Processo di molitura',hl))
        if 'b4' in vis:
            out.append(f'<div class="ar" style="left:{xsR-11}px;top:{HY+100}px"></div>')
            out.append(node('b4','b bd',R[0],HY+122,R[1],'<ul>'+li('Pulitura e insilaggio → rimozione impurità, conservazione in silos')+li('Condizionamento → standardizzazione umidità')+li('Miscelazione → unione grani diversi')+li('Macinazione → triturazione')+li('Abburattamento → separazione farina/crusca tramite plansichter')+'</ul>',hl))
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(out)}</body></html>'
STATES={
 'A0':('A',[],None),'A0h':('A',[],'c'),
 'A1h':('A',['h1'],'h1'),'A1b':('A',['h1','b1'],'b1'),
 'A2h':('A',['h1','b1','h2'],'h2'),'A2b':('A',['h1','b1','h2','b2'],'b2'),
 'B0':('B',[],None),
 'B3h':('B',['h3'],'h3'),'B3b':('B',['h3','b3'],'b3'),
 'B4h':('B',['h3','b3','h4'],'h4'),'B4b':('B',['h3','b3','h4','b4'],'b4'),
 'Bend':('B',['h3','b3','h4','b4'],None),
}
async def main(outdir):
    os.makedirs(outdir,exist_ok=True)
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await br.new_page(viewport={'width':1920,'height':1080})
        for k,(s,v,h) in STATES.items():
            hp=os.path.join(outdir,k+'.html'); open(hp,'w').write(page(s,v,h))
            await pg.goto('file://'+hp); await pg.wait_for_timeout(300)
            await pg.screenshot(path=os.path.join(outdir,k+'.png'))
        await br.close()
asyncio.run(main(sys.argv[1]))
