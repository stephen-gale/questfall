from paths import W,HERE
import sys
from base import *
def draw(z):
    im=Image.open(W+f'maps/zones/{z}.jpg').convert('RGB').resize((IW,IH));d=ImageDraw.Draw(im,'RGBA')
    k=mask(z);e=k^nd.binary_erosion(k,iterations=1)
    a=np.array(im);a[e]=(255,0,255);im=Image.fromarray(a);d=ImageDraw.Draw(im,'RGBA')
    f=font(11)
    for i in range(1,10):
        d.line([(i*IW/10,0),(i*IW/10,IH)],fill=(0,0,0,110));d.line([(0,i*IH/10),(IW,i*IH/10)],fill=(0,0,0,110))
        d.text((i*IW/10+2,0),str(i*10),fill='yellow',font=f,stroke_width=2,stroke_fill='black');d.text((0,i*IH/10),str(i*10),fill='yellow',font=f,stroke_width=2,stroke_fill='black')
    for n,(name,w,h,x,y) in enumerate(subs(z)):
        d.text((x/100*IW,y/100*IH),str(n),fill='cyan',font=font(13),stroke_width=2,stroke_fill='black',anchor='mm')
    return im
for g in sys.argv[1:]:
    zs=g.split(',');o=Image.new('RGB',(IW,IH*len(zs)))
    for i,z in enumerate(zs):
        o.paste(draw(z),(0,i*IH));print(z,'%dx%d'%w_of(z),' '.join(f'{n}:{s[0]}({s[3]:.0f},{s[4]:.0f})' for n,s in enumerate(subs(z))))
    o.save(W+f'out/v_{zs[0]}.jpg',quality=88)
