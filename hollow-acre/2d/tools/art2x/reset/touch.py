"""touch.py: where a piece touches the ground, in its own pixels: [[x0, x1, y], ...], one run for each leg, wall or stone that stands on it. It is written beside
the foot in every table we hand over, so the map's checker can tell whether what a thing stands on is ground."""
import numpy as np


def touch(c, foot, reach=3, least=2):
    """the bottoms of a picture's columns that end within `reach` px over its foot (or under it), gathered into runs that lie side by side"""
    m = c.a[..., 3] > 0 if hasattr(c, 'a') else np.asarray(c)[..., 3] > 0
    h = m.shape[0]
    low = np.where(m.any(0), h - 1 - m[::-1].argmax(0), -99)
    on = np.abs(low - foot[1]) <= reach
    runs, x = [], 0
    while x < len(on):
        if on[x]:
            a = x
            while x < len(on) and on[x] and abs(int(low[x]) - int(low[max(a, x - 1)])) <= 3:
                x += 1
            if x - a >= least:
                runs.append([int(a), int(x - 1), int(np.median(low[a:x]))])
        else:
            x += 1
    return runs


def tables(src):
    """every standing picture of spr/v3 with its size and its foot, as the game's own tables have them: valley3.js's VAL3_ART, swap3.js's SWAP3, rooms3.js's RM3"""
    import json, subprocess
    js = r"""
const fs=require('fs'),d=process.argv[1]+'/',V=fs.readFileSync(d+'valley3.js','utf8').split('\n'),a=V.findIndex(l=>l.startsWith('const VAL3_ART=')),b=V.findIndex((l,i)=>i>a&&/^for\(const k of Object\.keys\(VAL3_ART\)\)if/.test(l));
let out={};const T=eval('(()=>{'+V.slice(a,b).join('\n')+'\nreturn VAL3_ART;})()');for(const k in T)out[k]=T[k].slice(0,4);
for(const [f,n] of [['swap3.js','SWAP3'],['rooms3.js','RM3']]){if(!fs.existsSync(d+f))continue;const s=fs.readFileSync(d+f,'utf8'),i=s.indexOf('const '+n+'='),e=s.indexOf('\n};',i);const O=eval('('+s.slice(i+7+n.length,e+2)+')');
  if(n==='SWAP3')for(const k in O){out[O[k][0]]=O[k].slice(1,5);const m=O[k][5];if(m&&m.n)out[m.n]=O[k].slice(1,5);}else for(const k in O)Object.assign(out,O[k].art);}
{const s=fs.readFileSync(d+'swap3.js','utf8');for(const n of ['HOUSE3','ADD3']){const i=s.indexOf('const '+n+'=['),e=s.indexOf(']];',i);if(i>0)for(const r of eval(s.slice(i+7+n.length,e+2))){out[r[0]]=r.slice(1,5);if(n==='HOUSE3')out[r[0]+'_lit']=r.slice(1,5);}}}
{const s=fs.readFileSync(d+'swap3.js','utf8'),i=s.indexOf('const MORE3={'),e=s.indexOf('};',i);if(i>0)Object.assign(out,eval('('+s.slice(i+12,e+1)+')'));}
if(out.empty){out.empty_open=out.empty;out.empty_open_lit=out.empty;}
console.log(JSON.stringify(out));"""
    return json.loads(subprocess.run(['node', '-e', js, src], capture_output=True, text=True, check=True).stdout)


BACK = ('forge', 'parsonage', 'agnes')                                      # sorted by their back wall: what they stand on is the bottom of the picture


def write(root):
    """spr/v3/touch.json: {picture: [[x0, x1, y], ...]}; a thing that lies flat or hangs has an empty list"""
    import json, os
    from PIL import Image
    J = {}
    for k, (w, h, fx, fy) in sorted(tables(os.path.join(root, 'src')).items()):
        p = os.path.join(root, 'spr/v3', k + '.png')
        if not os.path.exists(p):
            continue
        a = np.asarray(Image.open(p).convert('RGBA'))[:h, :w]
        J[k] = touch(a, (fx, fy))
        if not J[k] and k.replace('_shut', '').replace('_lit', '').replace('_out', '') in BACK:
            J[k] = touch(a, (fx, int(np.nonzero(a[..., 3].any(1))[0].max()) - 1))
    with open(os.path.join(root, 'spr/v3/touch.json'), 'w') as f:
        f.write('{\n' + ',\n'.join('%s:%s' % (json.dumps(k), json.dumps(v, separators=(',', ':'))) for k, v in J.items()) + '\n}\n')
    print('%d pictures, %d of them touch the ground' % (len(J), sum(1 for v in J.values() if v)))


if __name__ == '__main__':
    import os
    write(os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')))
