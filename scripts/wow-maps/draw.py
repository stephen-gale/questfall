from paths import W,HERE
"""The annotated copies: WoW's map with our notes over it (private), and our own redrawn plan (for the repo)."""
from build2 import *
import colorsys
from swap import swapped
ICOL={'settle':(255,205,70),'mark':(110,215,255),'camp':(255,95,80),'chest':(120,255,140),'road':(255,236,170),'exit':(220,160,255)}
def halo(d,xy,t,f,fill,anchor='mm',w=2):d.text(xy,t,font=f,fill=fill,anchor=anchor,stroke_width=w,stroke_fill=(15,12,8))
def notes(im,o,px,py,s,src=None,indoor=False):
    d=ImageDraw.Draw(im,'RGBA');f1,f2,f3=font(int(15*s)),font(int(11*s)),font(int(20*s))
    for p in o['pockets']:
        x,y=px(p['x']+.5),py(p['y']+.5);r=(p.get('lone') and 7 or 15)*s
        d.ellipse([x-r,y-r,x+r,y+r],fill=(255,80,60,60),outline=ICOL['camp']+(255,),width=max(1,int(1.6*s)))
    for m in o['marks']:
        x,y=px(m['x']),py(m['y']);r=6*s;d.polygon([(x,y-r),(x+r,y),(x,y+r),(x-r,y)],fill=ICOL['mark'],outline=(15,12,8))
    for x,y in o['chests']:
        x,y=px(x+.5),py(y+.5);r=4.5*s;d.rectangle([x-r,y-r*.8,x+r,y+r*.8],fill=ICOL['chest'],outline=(15,12,8))
    for e in o['exits']:
        a=e['at']+.5;x,y={'n':(px(a),py(3)),'s':(px(a),py(o['h']-3)),'w':(px(3),py(a)),'e':(px(o['w']-3),py(a))}[e['side']]
        nm=MK[e['to']]['name'] if e['to'] in MK else 'Kingsreach'
        halo(d,(x,y),{'n':'▲ ','s':'▼ ','w':'◀ ','e':''}[e['side']]+nm+(' ▶' if e['side']=='e' else ''),f2,ICOL['exit'],{'n':'mt','s':'mb','w':'lm','e':'rm'}[e['side']])
    x,y=px(o['settle'][0]),py(o['settle'][1]);r=9*s;d.rectangle([x-r,y-r*.8,x+r,y+r*.8],fill=ICOL['settle'],outline=(15,12,8),width=2)
    for p in o['pockets']:
        if not p.get('lone'):halo(d,(px(p['x']+.5),py(p['y']+.5)),NAMES[p['mob']],f2,(255,190,180))
    for m in o['marks']:halo(d,(px(m['x']),py(m['y'])+8*s),m['name'],f2,ICOL['mark'],'mt')
    halo(d,(x,y-10*s),o['sett'],f1,ICOL['settle'],'mb')
    lx,ly=px(o['lair'][0]+.5),py(o['lair'][1]+.5);r=8*s;d.ellipse([lx-r,ly-r,lx+r,ly+r],fill=(190,40,190),outline=(255,255,255),width=2);halo(d,(lx,ly+9*s),'Boss',f2,(255,150,255),'mt')
def legend(im,o,s,sub):
    d=ImageDraw.Draw(im);f=font(int(12*s));halo(d,(12*s,10*s),o['name'],font(int(24*s)),(255,235,190),'lt',3);halo(d,(12*s,38*s),sub,f,(230,220,200),'lt')
    x=12*s;y=im.height-16*s
    for t,c in(('Settlement',ICOL['settle']),('Road',ICOL['road']),('Landmark',ICOL['mark']),('Mob camp',ICOL['camp']),('Chest spot',ICOL['chest']),('Boss',(230,110,230)),('Way out',ICOL['exit'])):
        d.rectangle([x,y-6*s,x+12*s,y+6*s],fill=c,outline=(15,12,8));halo(d,(x+16*s,y),t,f,(255,255,255),'lm');x+=(26+len(t)*7.6)*s
def strip(im,s):
    a=Image.new('RGB',(im.width,im.height+int(32*s)),(26,22,18));a.paste(im,(0,0));return a
def onwow(z,o,wowname):
    s=1.9;im=Image.open(W+'maps/zones/%s.jpg'%z).convert('RGB').resize((int(IW*s),int(IH*s)),Image.LANCZOS)
    x0,y0,x1,y1=o['crop'];px=lambda x:((x-2)/(o['w']-4)*(x1-x0)+x0)/100*IW*s;py=lambda y:((y-2)/(o['h']-4)*(y1-y0)+y0)/100*IH*s
    d=ImageDraw.Draw(im,'RGBA')
    for r in ROADS[z]:
        L=[(p[0]/100*IW*s,p[1]/100*IH*s) for p in r];d.line(L,fill=(20,14,8,200),width=int(6*s),joint='curve');d.line(L,fill=ICOL['road']+(255,),width=int(3*s),joint='curve')
    notes(im,o,px,py,s*.92);im=strip(im,s*.9);legend(im,o,s*.9,'from WoW\'s '+wowname);return im
PAL={'plains':('#6f8f3f','#4c6b2c','#5b5a4a'),'forest':('#4f7a3a','#33552a','#4a5140'),'haunted':('#5a5f45','#3c4334','#35343a'),'snow':('#dfe6ec','#b9c7cf','#8794a2'),'hinterlands':('#6c8a44','#47652f','#5d5f55'),'swamp':('#5d6b3e','#445230','#3b3f33'),'canyons':('#b4643a','#93502e','#7a3e26'),'canyonsgrey':('#a39b86','#8a8370','#6d675a'),'peaks':('#6a5a50','#54463f','#3a302c'),'jungle':('#4f8a3c','#2f5f2a','#46543a'),'moonwood':('#57607e','#3f4668','#363a50'),'felwood':('#6b7040','#4a4f2c','#3e3d2c'),'cove':('#c7a869','#9a8a50','#7e7450'),'barrens':('#c39a4e','#a07f40','#8a6a40'),'plague':('#8a7a45','#6c6238','#57503a'),'desert':('#d9bd7c','#c0a368','#a58a5a'),'crater':('#5f8a44','#3f6a30','#6a5a40')}
def redrawn(o,s=7,dun=False):
    hx=lambda h:tuple(int(h[i:i+2],16) for i in(1,3,5))
    g=np.array([list(r) for r in o['rows']]);H,W=g.shape
    op,wd,rk=PAL.get(o['look'],('#7c756a','#5f594f','#2c2a2c')) if not dun else ('#8a7f6d','#6f6656','#2a2729')
    c=np.zeros((H,W,3),np.uint8)
    for ch,col in(('#',hx(rk)),('.',hx(op)),('w',hx(wd)),('~',(110,165,190)),('=',(222,200,150)),('%',(200,190,150)),('v',(52,96,130)),('l',(235,110,30))):c[g==ch]=col
    im=Image.fromarray(c).resize((W*s,H*s),Image.BICUBIC).filter(__import__('PIL.ImageFilter',fromlist=['x']).GaussianBlur(s*.5))
    # rock's rim, darker
    k=Image.fromarray(((g=='#')*255).astype(np.uint8)).resize((W*s,H*s),Image.BICUBIC);a=np.array(k).astype(np.int16);edge=(a>90)&(a<165);A=np.array(im);A[edge]=(A[edge]*.55).astype(np.uint8);im=Image.fromarray(A)
    notes(im,o,lambda x:x*s,lambda y:y*s,s/4.6);im=strip(im,s/4.6);legend(im,o,s/4.6,'Questfall plan, %d × %d m'%(W*4,H*4));return im
WOW=dict(alterac='Alterac Mountains',arathi='Arathi Highlands',ashenvale='Ashenvale',azshara='Azshara',badlands='Badlands',barrens='The Barrens',blastedlands='Blasted Lands',burningsteppes='Burning Steppes',darkshore='Darkshore',deadwind='Deadwind Pass',desolace='Desolace',dunmorogh='Dun Morogh',durotar='Durotar',duskwood='Duskwood',dustwallow='Dustwallow Marsh',epl='Eastern Plaguelands',elwynn='Elwynn Forest',felwood='Felwood',feralas='Feralas',hillsbrad='Hillsbrad Foothills',hinterlands='The Hinterlands',lochmodan='Loch Modan',moonglade='Moonglade',mulgore='Mulgore',redridge='Redridge Mountains',searinggorge='Searing Gorge',silithus='Silithus',silverpine='Silverpine Forest',stonetalon='Stonetalon Mountains',stranglethorn='Stranglethorn Vale',swampofsorrows='Swamp of Sorrows',tanaris='Tanaris',teldrassil='Teldrassil',thousandneedles='Thousand Needles',tirisfal='Tirisfal Glades',ungoro="Un'Goro Crater",wpl='Western Plaguelands',westfall='Westfall',wetlands='Wetlands',winterspring='Winterspring')
if SET:WOW=FARK.WOW
A1=W+'ann/';A2=W+'plans/'
def go(z):
    o=json.load(open(OUTD+z+'.json'))
    for p,m in zip(o['pockets'],swapped(z,[p['mob'] for p in o['pockets']])):p['mob']=m
    onwow(z,o,WOW[z]).save(A1+z+'.jpg',quality=88);redrawn(o).save(A2+z+'.jpg',quality=85);return z
if __name__=='__main__':
    os.makedirs(A1,exist_ok=True);os.makedirs(A2,exist_ok=True)
    from multiprocessing import Pool
    with Pool(4) as p:print(p.map(go,sys.argv[1:] or list(Z)))
