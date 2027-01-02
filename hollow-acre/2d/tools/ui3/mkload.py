#!/usr/bin/env python3
"""The loading screen's two pictures and its car, small enough to lie inside the page (src/load3.html): put together from the scenes' own painted sheets
(spr/v3/cut) and the red car's sheet (spr/v3/veh_red.png). python3 -I tools/ui3/mkload.py <spr/v3> <out.html>   (the code round them is load3.js beside this file)"""
import sys,io,json,base64,os
from PIL import Image
V,OUT=sys.argv[1].rstrip('/')+'/',sys.argv[2]
def im(n):return Image.open(V+n).convert('RGBA')
def put(b,i,x,y):l=Image.new('RGBA',b.size);l.paste(i,(x,y));b.alpha_composite(l)
def uri(i,n):
    o=io.BytesIO()
    if i.getextrema()[3][0]==255:i=i.convert('RGB').quantize(n,dither=Image.Dither.NONE)
    else:i=i.quantize(n,method=Image.Quantize.FASTOCTREE,dither=Image.Dither.NONE)
    i.save(o,'PNG',optimize=True);return 'data:image/png;base64,'+base64.b64encode(o.getvalue()).decode()
P={}
for name,w,h,box,lay in(('night',860,680,(92,82,792,522),[('night_sky',0,0),('night_clouds',0,60),('night_far',0,0),('night_hill',0,0)]),('acre',760,560,(30,60,730,500),[('acre_sky',0,0),('acre_stars',0,0),('acre_far',0,0),('acre_hill',0,0)])):
    b=Image.new('RGBA',(w,h),(8,8,14,255))
    for n,x,y in lay:put(b,im('cut/'+n+'.png'),x,y)
    P[name]=uri(b.crop(box),64)
# the car from the side, four pictures of a quarter turn of its wheels, by night
D=json.load(open(V+'veh.json'))['red'];sh=im('veh_red.png');W,H=140,96;st=Image.new('RGBA',(W*4,H))
for f in range(4):
    c=Image.new('RGBA',(W,H));X,Y=70,64
    def cell(q,x,y):
        if q:put(c,sh.crop((q[0],q[1],q[0]+q[2],q[1]+q[3])),x+q[4],y+q[5])
    import math
    cell(D['c']['u'][0],X,Y)
    for x,y,R,fr,_ in sorted(D['wh'],key=lambda w:w[1]):cell(D['c']['w%d'%(f if y>0 else (4-f)%4)][0 if y>0 else D['n']//2],X+math.floor(x),Y+math.floor(y*.75-R))
    cell(D['c']['b'][0],X,Y);st.paste(c,(f*W,0))
px=st.load()
for y in range(st.height):
    for x in range(st.width):
        r,g,b,a=px[x,y]
        if a:px[x,y]=(int(r*.52+4),int(g*.5+5),int(b*.62+14),255 if a>127 else 0)
for f in range(4):   # its lamps are lit
    c=Image.new('RGBA',(W,H));q=D['c']['h'][0];put(c,sh.crop((q[0],q[1],q[0]+q[2],q[1]+q[3])),70+q[4],64+q[5]);l=Image.new('RGBA',st.size);l.paste(c,(f*W,0));st.alpha_composite(l)
P['car']=uri(st,40)
# the letters of the name, from the menus' own type
from fontTools.ttLib import TTFont
from fontTools import subset
HERE=os.path.dirname(os.path.abspath(__file__));A=next(p for p in (HERE+'/skin3art.js',HERE+'/../../src/skin3art.js') if os.path.exists(p));A=open(A,encoding='utf-8').read()
f=TTFont(io.BytesIO(base64.b64decode(json.JSONDecoder().raw_decode(A[A.index('{"p"'):])[0]['f']['Acre Sign'])));s=subset.Subsetter();s.populate(text='Hollow Acre ');s.subset(f);o=io.BytesIO();f.save(o)
P['font']='data:font/ttf;base64,'+base64.b64encode(o.getvalue()).decode()
js=open(os.path.join(HERE,'load3.js'),encoding='utf-8').read()
open(OUT,'w',encoding='utf-8').write('<script>\n'+js.replace('{}/*PICS*/',json.dumps(P))+'</script>\n');print({k:len(v)//1024 for k,v in P.items()},'KB')
if len(sys.argv)>3:
    for k,v in list(P.items())[:3]:open(sys.argv[3]+'/load_'+k+'.png','wb').write(base64.b64decode(v.split(',')[1]))
