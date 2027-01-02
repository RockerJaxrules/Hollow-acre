"""port_check.py [strict]: who speaks in the story without a new talking picture (decision 165)? Reads the chapters (spr/v3/script), the scenes (src/cut3scenes.js, chapter files) and the
small talk (src/talk3.js) and holds them against spr/v3/portraits: a person needs <id>.png and index.json's line, six faces of 128 x 200 in every sheet, a night sheet, and the two funeral
sheets if a scene dresses them in black. Prints one line per person who lacks something, most lines first; with 'strict' it ends with 1 while anybody is missing. A sheet that is broken always ends with 1."""
import json,re,glob,os,struct,sys,collections
R=os.path.dirname(os.path.abspath(__file__))+'/../../';P=R+'spr/v3/portraits/'
NOBODY={'you','voice','crowd','?','all'}  # the player, a voice from the dark, many at once: no picture on purpose
YOUNG={'pip','finn','ruth','tobias','edwin','bram','vera','wes'}
MOOD=set('nwloca');L=collections.defaultdict(collections.Counter);BLACK=set()
def line(o):return isinstance(o,list) and len(o)>=3 and all(isinstance(x,str) for x in o[:3]) and o[1] in MOOD and re.fullmatch(r'[a-z][a-z_]*',o[0])
def walk(o,ch):
    if line(o):L[o[0]][ch]+=1
    elif isinstance(o,list):
        for x in o:walk(x,ch)
    elif isinstance(o,dict):
        for x in o.values():walk(x,ch)
for f in sorted(glob.glob(R+'spr/v3/script/ch*.json')):
    d=json.load(open(f,encoding='utf-8'));ch=re.search(r'ch(\d+)',os.path.basename(f)).group(1)
    for k,v in d.items():
        if k=='o':  # small talk: {person: [[when, mood, words] ...]}
            for who,q in v.items():L[who][ch]+=sum(1 for x in q if line(x))
        else:walk(v,ch)
for f in ['src/cut3scenes.js']+sorted(glob.glob(R+'src/ch0*.js')):
    s=open(f if os.path.isabs(f) else R+f,encoding='utf-8').read()
    for w in re.findall(r"say:\['([a-z_]+)'",s):L[w]['scenes']+=1
    BLACK|=set(re.findall(r"\b([a-z_]+):\{[^{}]*skin:'black'",s))
s=open(R+'src/talk3.js',encoding='utf-8').read()
for w in re.findall(r"^\s*(?:[a-z_]+:\[.*?\],)*([a-z_]+):\['“",s,re.M):L[w]['greeting']+=1
have=json.load(open(P+'index.json'));bad=[];miss=[]
def size(p):
    with open(p,'rb') as h:b=h.read(24)
    return struct.unpack('>II',b[16:24])
for w,k in have.items():
    for q in ['']+k:
        p=P+w+('_'+q if q else '')+'.png'
        if not os.path.exists(p):bad.append(f'{w}: index.json names {os.path.basename(p)}, no such file')
        elif size(p)!=((512,200) if q=='wrong' else (768,200)):bad.append(f'{os.path.basename(p)}: {size(p)}, not '+('512 x 200' if q=='wrong' else '768 x 200'))
    if 'wrong' in k and w in YOUNG:bad.append(f'{w}: a cursed face for somebody under eighteen')   # (OWNER_QUEUE 170, 177: grown people only)
    if 'night' not in k:bad.append(f'{w}: no night sheet')
    if w in BLACK and not {'mourning','mourning_night'}<=set(k):bad.append(f'{w}: in black in a scene, but no funeral sheets')
for w,c in sorted(L.items(),key=lambda t:-sum(t[1].values())):
    if w not in NOBODY and w not in have and sum(c.values()):miss.append((w,sum(c.values()),' '.join(c)))
alln=sum(sum(c.values()) for w,c in L.items() if w not in NOBODY);old=sum(m[1] for m in miss)
print(f'{len(have)} people with a new talking picture speak {alln-old} of {alln} lines; {len(miss)} people without one speak {old}:')
for w,n,c in miss:print(f'  {w:12}{n:4}  in {c}')
for b in bad:print('BROKEN',b)
sys.exit(1 if bad or (miss and 'strict' in sys.argv) else 0)
