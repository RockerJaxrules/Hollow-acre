#!/usr/bin/env python3
"""Four fallen twigs for the wild field (src/field3.js), 1x, on the palette of the felled logs (spr/v3/plants/log_maple.png).
Every stick is a list of runs placed by hand: (x0, x1, y of its top px, thickness). Light from the upper left.
  python3 twigs.py            writes spr/v3/plants/twig_a..d.png
  python3 twigs.py <sheet>    and a sheet at 6x to look at"""
import os,sys
from PIL import Image
P={'k':'2e1a01','d':'2d2229','b':'46383a','m':'66554f','l':'857267','h':'a89584','c':'a67d55','w':'c9a173','v':'e2c697'}
RGB={k:tuple(int(v[i:i+2],16) for i in(0,2,4)) for k,v in P.items()}
TONE={1:'m',2:'lb',3:'lmd',4:'lmbd'}
def draw(w,h,sticks,dots):
    px={}
    for runs in sticks:                                   # later sticks lie on top, with their own outline over the one below
        own={}
        for x0,x1,y,t in runs:
            for x in range(x0,x1+1):
                for j in range(t):own[(x,y+j)]=TONE[t][j]
        for (x,y) in list(own):
            for q in((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                if q not in own:px[q]='k'
        px.update(own)
    for x,y,c in dots:px[(x,y)]=c
    im=Image.new('RGBA',(w,h))
    for (x,y),c in px.items():
        if c!='.' and 0<=x<w and 0<=y<h:im.putpixel((x,y),RGB[c]+(255,))
    return im
T={}
# a: a long limb, a shoot going up from its middle, a stub under its thick end; sawn on the left, snapped on the right
T['a']=(34,22,[[(13,13,17,2),(12,12,16,2)],
  [(3,7,14,4),(8,12,13,4),(13,17,12,3),(18,22,11,3),(23,26,10,2),(27,29,9,2),(30,30,8,1)],
  [(18,18,10,2),(19,19,8,3),(20,20,6,3),(21,21,5,2),(22,23,4,1),(24,24,3,1)]],
  [(3,14,'w'),(3,15,'v'),(3,16,'w'),(3,17,'c'),(4,14,'c'),(9,13,'h'),(10,13,'h'),(15,12,'h'),(20,11,'h'),(6,16,'d'),(7,15,'d'),(14,14,'k'),(17,13,'d'),(16,13,'d'),(18,12,'b'),(24,3,'c'),(30,8,'w'),(13,18,'c')])
# b: two thin ones, crossed
T['b']=(32,22,[[(2,5,7,2),(6,10,8,2),(11,15,9,3),(16,20,10,3),(21,25,11,2),(26,28,12,2),(29,29,13,1)],
  [(5,6,17,2),(7,8,16,2),(9,10,15,2),(11,12,13,3),(13,14,11,3),(15,16,9,3),(17,18,8,2),(19,20,6,2),(21,22,5,1),(23,23,4,1)],[(21,21,9,2),(22,22,8,2),(23,24,7,1)]],
  [(2,7,'w'),(2,8,'c'),(5,17,'w'),(5,18,'c'),(8,8,'h'),(11,13,'h'),(13,11,'h'),(15,9,'h'),(18,10,'h'),(23,4,'c'),(24,7,'c'),(29,13,'c'),(23,12,'d'),(12,15,'d')])
# c: a fork, thick at the break, its two arms open to the right
T['c']=(34,22,[[(12,14,12,3),(15,17,13,3),(18,20,14,2),(21,24,15,2),(25,27,16,1),(28,28,17,1)],
  [(3,6,11,4),(7,11,10,4),(12,14,9,3),(15,16,8,3),(17,18,7,2),(19,21,6,2),(22,24,5,2),(25,27,4,1),(28,28,3,1)],[(22,22,13,2),(23,23,12,1),(24,24,11,1)]],
  [(3,11,'c'),(3,12,'v'),(3,13,'w'),(3,14,'c'),(4,12,'w'),(4,13,'c'),(8,10,'h'),(9,10,'h'),(13,9,'h'),(20,6,'h'),(6,13,'d'),(7,12,'d'),(8,12,'d'),(28,3,'c'),(28,17,'c'),(24,11,'c'),(16,13,'h')])
# d: a short thick piece, snapped at both ends, bark gone in one place
T['d']=(30,20,[[(4,8,8,4),(9,15,9,4),(16,21,10,4),(22,23,11,3)],[(12,12,7,2),(13,13,5,2),(14,14,4,1)]],
  [(3,9,'c'),(4,8,'w'),(4,9,'v'),(4,10,'w'),(4,11,'c'),(23,11,'w'),(23,12,'v'),(23,13,'c'),(24,12,'c'),(10,9,'h'),(11,9,'h'),(16,11,'w'),(17,11,'c'),(18,11,'w'),(19,11,'c'),(17,12,'c'),(7,10,'d'),(8,10,'d'),(14,4,'c')])
if __name__=='__main__':
    D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../spr/v3/plants');L=[]
    for k,(w,h,s,d) in T.items():
        im=draw(w,h,s,d);im.save(os.path.join(D,f'twig_{k}.png'),optimize=True);L.append(im);print(k,im.size,im.getbbox())
    if len(sys.argv)>1:
        O=[Image.open(os.path.join(D,n+'.png')).convert('RGBA') for n in('weeds_a','rock_a')];Z=6;s=Image.new('RGB',(960,330),(92,104,62));x=8
        for im in L:s.paste(im.resize((im.width*Z,im.height*Z),0),(x,8),im.resize((im.width*Z,im.height*Z),0));x+=im.width*Z+20
        x=8
        for im in O+L:s.paste(im.resize((im.width*3,im.height*3),0),(x,190),im.resize((im.width*3,im.height*3),0));x+=im.width*3+12
        s.save(sys.argv[1])
