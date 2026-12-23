from paths import W,HERE
from PIL import Image,ImageDraw
import sys,json
def sheet(d,L,out,cw,ch,n):
    r=(len(L)+n-1)//n;S=Image.new('RGB',(cw*n,ch*r))
    for i,z in enumerate(L):
        im=Image.open(d+z+'.jpg');im.thumbnail((cw,ch));S.paste(im,((i%n)*cw,(i//n)*ch));
    S.save(out,quality=82)
if __name__=='__main__':
    from zones import Z
    L=list(Z)
    for k in range(0,40,10):sheet(sys.argv[1],L[k:k+10],W+'out/s%d.jpg'%(k//10),640,520,4 if 0 else 3)
