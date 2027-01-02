"""Draws spr/v3/items.png. The order is ITM3.list in src/items3.js, eight to a row, cells of 32.
   python3 tools/px/items3/make.py              the sheet
   python3 tools/px/items3/make.py look out.png [names]   the pictures on the bar's own slot at 4x with their names, then at 1x and in grey"""
import os,re,sys,glob,math,importlib
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H);B=os.path.join(H,'../../..')
from PIL import Image,ImageDraw
for f in sorted(glob.glob(H+'/items_*.py')):importlib.import_module(os.path.basename(f)[:-3])
import items_a
js=open(B+'/src/items3.js').read();LIST=''.join(re.findall(r"'([^']*)'",re.search(r"list:\((.*?)\)\.split",js,re.S).group(1))).split()
def pic(n):
    im=Image.new('RGBA',(32,32))
    for (x,y),c in items_a.T[n]().done().items():
        if 0<=x<32 and 0<=y<32:im.putpixel((x,y),tuple(int(c[i:i+2],16) for i in (1,3,5))+(255,))
    return im
def look(out,names):
    c=140;W=8*(c+10)+6;R=math.ceil(len(names)/8);S=Image.new('RGB',(W,R*(c+22)+12+84*math.ceil(len(names)/29)),(46,30,18));d=ImageDraw.Draw(S)
    def slot(x,y,im,k,p,g=0):
        n=32*k+2*p;T=Image.new('RGB',(n,n),(226,152,58));ImageDraw.Draw(T).rectangle((2,2,n-3,n-3),fill=(104,58,26));q=im.resize((32*k,32*k),0);T.paste(q,(p,p),q);S.paste(T.convert('L').convert('RGB') if g else T,(x,y))
    for i,n in enumerate(names):
        im=pic(n);x=6+i%8*(c+10);y=6+i//8*(c+22);slot(x,y,im,4,6);d.text((x+2,y+c+3),n,fill=(240,224,190))
        for g in (0,1):slot(6+i%29*41,8+R*(c+22)+i//29*84+g*42,im,1,3,g)
    S.save(out);print(out,S.size)
if __name__=='__main__':
    if sys.argv[1:2]==['look']:look(sys.argv[2],sys.argv[3:] or [n for n in LIST if not n.endswith('_s')])
    else:
        S=Image.new('RGBA',(256,32*math.ceil(len(LIST)/8)))
        for i,n in enumerate(LIST):S.paste(pic(n),(i%8*32,i//8*32))
        S.save(B+'/spr/v3/items.png',optimize=True);print(len(LIST),'pictures',S.size)
