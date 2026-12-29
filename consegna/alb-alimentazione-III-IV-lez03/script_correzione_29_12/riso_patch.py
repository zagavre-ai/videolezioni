from PIL import Image, ImageDraw, ImageFilter
src=Image.open('mat/img86.png').convert('RGB')
cells={ 'tondo':(9,13,283,123),'medio':(288,13,561,123),'lungoA':(9,234,283,344),'lungoB':(288,234,561,344)}
cards={'tondo':(62,202),'medio':(740,202),'lungoA':(62,620),'lungoB':(740,620)}
FILL=(244,245,249)
patch=Image.new('RGBA',(1920,1080),(0,0,0,0))
d=ImageDraw.Draw(patch)
BW,BH=600,241
for k,box in cells.items():
    cx,cy=cards[k]
    d.rectangle((cx+6,cy+6,cx+642,cy+252),fill=FILL+(255,))
    c=src.crop(box)
    c=c.resize((c.width*4,c.height*4),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2.2,percent=70,threshold=2))
    c=c.resize((BW,BH),Image.LANCZOS)
    m=Image.new('L',(BW,BH),0); ImageDraw.Draw(m).rounded_rectangle((0,0,BW-1,BH-1),radius=14,fill=255)
    x,y=cx+24,cy+10
    patch.paste(c,(x,y),m)
    ImageDraw.Draw(patch).rounded_rectangle((x,y,x+BW-1,y+BH-1),radius=14,outline=(200,208,220),width=2)
patch.save('build/riso_patch.png')
f=Image.open('f/f2948.jpg').convert('RGBA'); f.alpha_composite(patch); f.convert('RGB').save('build/riso_test.png')
