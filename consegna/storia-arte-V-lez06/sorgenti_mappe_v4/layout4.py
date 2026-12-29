# Layout a pagine (schermate intere, testo >= 34 px) delle due mappe. Stesse parole, stesse frecce di defs.py.
# Per ogni pagina: (primo_passo, ultimo_passo, {id:(x,y,w[,extra])}, [id di contesto], [frecce con orientamento/etichetta], override_passi)
# coordinate: x 60..1860, y 0..900 (area sotto il titolo)
O=lambda f,t,o,l=None:dict(f=f,t=t,o=o,l=l)
M1_PAGES=[
 # P1 · nascita e diffusione (passi 0-9)
 dict(steps=(0,9),
  place={'AN':(60,20,460),'mov':(660,57,600),'fr':(1440,57,420),'paesi':(60,235,1800),
   'pa1':(60,500,230),'pn1':(60,690,230),
   'pa2':(350,500,200),'pn2':(330,690,230),
   'pa3':(620,500,190),'pn3':(585,690,260),
   'pa4':(880,500,210),'pn4':(880,690,210),
   'pa5':(1160,500,290),'pn5':(1155,690,300),
   'pa6':(1540,500,320),'pn6':(1540,690,320)},
  ctx=[],
  arrows=[O('AN','mov',['r','l']),O('mov','fr',['r','l'],'che'),O('fr','paesi',['b','t'],'ma')]+
   [O('paesi',f'pa{i}',['b','t']) for i in range(1,7)]+[O(f'pa{i}',f'pn{i}',['b','t']) for i in range(1,7)]),
 # P2 · Vienna (passi 10-17)
 dict(steps=(10,17),
  place={'pn6':(60,30,400),'culla':(560,15,600),'av':(1260,15,600),
   'kg':(60,315,820),'kg2':(60,490,820),
   'sc':(1000,315,860),'sc2':(1000,490,860),'pal':(1000,762,860),'pal2':(60,762,820)},
  ctx=['pn6'],
  arrows=[O('pn6','culla',['r','l']),O('culla','av',['r','l']),O('av','kg',['b','t'],'la creazione della'),O('kg','kg2',['b','t']),
   O('av','sc',['b','t'],'la nascita della'),O('sc','sc2',['b','t']),dict(f='sc2',t='pal',o=['b','t'],l='Tra il 1898 e il 1899',ld=[270,0]),O('pal','pal2',['l','r'])]),
 # P3a · caratteristiche (passi 18-20)
 dict(steps=(18,20),
  place={'AN':(60,30,420),'seg':(800,20,1060),'feat':(460,250,1400),'coinv':(460,700,1400)},
  ctx=['AN'],
  arrows=[O('AN','seg',['r','l'],'caratteristiche'),O('seg','feat',['b','t']),O('feat','coinv',['b','t'],"l'Art Nouveau")]),
 # P3b · settori ed esempi (passi 21-26)
 dict(steps=(21,26),
  place={'coinv':(250,10,1420),
   's1':(60,190,220),'s2':(330,190,290),'s3':(700,190,300),'s4':(1070,190,270),'s5':(1400,190,200),'s6':(1670,190,180),
   'ar':(560,440,360),'pb':(980,440,300),'pt':(1340,440,280),'tx':(1680,440,180),
   'im_ar':(740,640,0,dict(ih=200,cx=1)),'im_pb':(1130,640,0,dict(ih=200,cx=1)),'im_pt':(1480,640,0,dict(ih=200,cx=1)),'im_tx':(1760,640,0,dict(ih=200,cx=1))},
  ctx=['coinv'],
  arrows=[O('coinv',f's{i}',['b','t']) for i in range(1,7)]+[dict(f='s3',t='ar',o=['b','t'],l='maggiori architetti',ld=[0,30]),O('ar','im_ar',['b','t']),
   dict(f='s4',t='pb',o=['b','t'],l='maggior cartellonista',ld=[0,-30]),O('pb','im_pb',['b','t']),dict(f='s5',t='pt',o=['b','t'],l='maggior pittore',ld=[0,30]),O('pt','im_pt',['b','t']),
   O('s6','tx',['b','t']),O('tx','im_tx',['b','t'])]),
 # P4a · i presupposti (passi 27-34)
 dict(steps=(27,34),
  place={'AN':(340,10,440),'pres':(395,210,330),'L1':(60,350,1000),'L2':(60,500,1000),
   'k1':(1260,330,520),'k2':(1260,440,520),'k3':(1260,550,520),'k4':(1260,660,520),'k5':(1260,770,520),'L3':(60,710,1000)},
  ctx=['AN'],
  arrows=[O('AN','pres',['b','t']),O('pres','L1',['b','t']),O('L1','L2',['b','t'])]+[O('L2',f'k{i}',['r','l']) for i in range(1,6)]+[O('L2','L3',['b','t'])]),
 # P4b · la risposta (passi 35-40)
 dict(steps=(35,40),
  place={'L3':(60,20,540),'L4':(690,20,540),'L5':(1320,20,540),'L6':(1180,330,680),'L7':(60,330,900),'L8':(60,590,900),'seg':(1140,590,720)},
  ctx=['L3'],
  arrows=[O('L3','L4',['r','l']),O('L4','L5',['r','l']),O('L5','L6',['b','t']),O('L6','L7',['l','r']),O('L7','L8',['b','t'],'affinché'),O('L6','seg',['b','t'],'In linea con questo movimento')],
  over={40:dict(boxes=['seg'])}),
]
M2_PAGES=[
 dict(steps=(0,9),
  place={'C':(60,20,600),'mov':(800,55,600),'fr':(1520,55,340),'eu':(760,230,880),'nomi':(760,390,880),'gusto':(1440,700,420),
   'campi':(60,260,220),'risp':(320,260,400),'wm':(370,640,300),'wml':(770,700,620)},
  ctx=[],
  arrows=[O('C','mov',['r','l']),O('mov','fr',['r','l']),O('mov','eu',['b','t']),O('eu','nomi',['b','t']),O('nomi','gusto',['b','t']),
   O('C','campi',['b','t']),O('C','risp',['b','t']),O('risp','wm',['b','t']),O('wm','wml',['r','l'])]),
 dict(steps=(10,13),
  place={'C':(60,20,560),'car':(760,20,1100),'esp':(60,260,600),
   'im_metro':(60,560,880,dict(ih=260,horiz=1)),'im_guell':(980,560,880,dict(ih=260,horiz=1))},
  ctx=['C'],
  arrows=[O('C','car',['r','l']),O('C','esp',['b','t']),O('esp','im_metro',['b','t']),O('esp','im_guell',['r','t'])]),
 dict(steps=(14,17),
  place={'C':(60,20,560),'ver':(760,20,1100),'kgs':(160,380,420),'vs':(760,380,360),'ww':(1280,380,400)},
  ctx=['C'],
  arrows=[O('C','ver',['r','l']),O('ver','kgs',['b','t']),O('ver','vs',['b','t']),O('ver','ww',['b','t'])]),
 dict(steps=(18,20),
  place={'ver':(60,20,1000),'ass':(60,260,560),'esp2':(60,450,560),'car2':(760,260,760)},
  ctx=['ver'],
  arrows=[O('ver','ass',['b','t']),O('ass','esp2',['b','t']),O('ver','car2',['b','t'])]),
 dict(steps=(21,24),
  place={'ver':(60,20,800),'esp2':(1260,20,600),
   'im_sec':(60,330,420,dict(ih=260)),'im_bacio':(560,330,420,dict(ih=260)),'im_adele':(1000,330,420,dict(ih=260)),'im_stoclet':(1440,330,420,dict(ih=260))},
  ctx=['ver','esp2'],
  arrows=[O('ver','im_sec',['b','t']),O('esp2','im_bacio',['b','t']),O('esp2','im_adele',['b','t']),O('esp2','im_stoclet',['b','t'])]),
]
