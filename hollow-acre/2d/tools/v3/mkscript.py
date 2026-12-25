#!/usr/bin/env python3
"""The written script -> what the game loads (src/chap3.js), one small file a chapter, fetched only when that chapter is near.
   python3 tools/v3/mkscript.py [CH02 CH03 ...] [--told CH05] [--draft CH03] [--check]
Reads   docs/script/CHxx.json     the script blocks, a list of {h, rows}
        docs/script/CHxx.q.json   the chapter's quests, checked by hand: gates, steps, goals, places (chap3.js says what a step can be)
        docs/script/INDEX.md      each quest's title, and whether the main line waits for it
Writes  spr/v3/script/chNN.json   {v, ch, t:title, c:card, q:[quests], b:{block id:[kind, who or place, rows]}, o:{person:[[when, face, line]...]}, ...}
A block's rows: [who, face, line] is said, ["", line] is told, ["?", [[answer, rows], ...]] is asked. A scene that stops for something
"in play" is cut there into parts, so its rows are a list of parts: the game plays part one, then the thing itself, then the next.
Staging is told in words where it can be (told()), for as long as a scene isn't staged; the quest table's "told" says it better by hand.
  --told CHxx    prints what the staging of that chapter's scenes comes out as, to read through
  --draft CHxx   prints a first quest table for a chapter that has none: ids, titles, goals and what is given, read out of the .md
  --check        writes nothing; fails if a file is out of date or a quest table names something that isn't there"""
import json, os, re, sys
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SC, OUT = os.path.join(R, 'docs/script'), os.path.join(R, 'spr/v3/script')
IDS = {'caitlyn': 'mae', 'everett': 'pip'}                     # the script's names -> the code's
FACE = {'neutral': 'n', 'warm': 'w', 'laughing': 'l', 'worried': 'o', 'afraid': 'a', 'cold': 'c'}
WHEN = {'morning', 'day', 'evening', 'rain', 'kept', 'dark', 'winter', 'spring', 'summer', 'fall'}   # what chap3.js knows by itself; the rest a chapter says in its table's "when"
who = lambda w: IDS.get(w, w)
cap = lambda s: s[:1].upper() + s[1:]
clean = lambda s: re.sub(r'\*(.+?)\*', r'\1', s).strip()


def spoken(t):
    """A line as it's shown: what is said in quotes, what the body does outside them."""
    out = []
    for i, p in enumerate(re.split(r'\(([^()]*)\)', clean(t))):
        p = p.strip()
        if not p: continue
        if i % 2 == 0: out.append('“%s”' % p)
        elif re.match(r'(To|From|Through|Behind|Over|Across|Into|Under)\b', p) and p.count('.') < 2: out.append(p.rstrip('.') + ':')
        else: out.append(cap(p))
    return ' '.join(out).rstrip(':')


KEY = r'(?:cam|walk|dir|pose|emo|hold|sfx|mus|light|wait|fade|shake|title|card)'
def told(t):
    """A staging row in words: what you'd see and hear, without the camera's own directions. '' if there's nothing to tell."""
    t = clean(re.sub(r'\(§\d+\)', '', t))
    if re.match(r'(To play|The chapter card|\d+ The card)', t): return ''
    seg = re.sub(r'^\d+\s+', '', t.split(' | ')[0]); keep = []
    for part in re.split(r'(?:;\s*|(?<=\.)\s+|^)(?=%s:)' % KEY, seg):
        m = re.match(r'(%s):\s*(.*)' % KEY, part, re.S); k, p = (m.group(1), m.group(2)) if m else ('', part)
        if k in ('emo', 'wait', 'hold', 'fade', 'shake', 'title', 'card'): continue
        L = re.findall(r'[^.!?]+(?:[.!?]+[”’]?|$)', p)
        if k and L:
            a = L[0].strip()
            if k == 'cam' and re.match(r'(wide|two|back to|from|up\b|down\b|close|inside|into|over\b|along|past|slow|as before)', a, re.I): L = L[1:]
            elif k == 'pose' and re.match(r'\w+ \w+( \(.*\))?\.?$', a): L = L[1:]
            elif k == 'walk' and re.match(r'(you|\w+)\b[^.]{0,28}\.?$', a) and len(a.split()) < 7 and not re.search(r'\b(goes|comes|runs|walks)\b', a): L = L[1:]
            elif k in ('mus', 'light', 'sfx') and (len(L) < 2 or len(a.split()) < 2): L = L[1:]
        s = cap(' '.join(x.strip() for x in L if x.strip()))
        if s: keep.append(s)
    s = ' '.join(keep).strip()
    return s if not s or s[-1] in '.!?”…:' else s + '.'


def rows(L, say, name):
    """One block's rows -> a list of parts."""
    parts, cur, i, say = [[]], None, 0, dict(say or {}); n = 0
    def tell(x):
        for q in ([x] if isinstance(x, str) else x or []): parts[-1].append(['', q] if isinstance(q, str) else q)
    while i < len(L):
        r = L[i]
        if r[0] == 'l': parts[-1].append([who(r[1]), FACE[r[2]], spoken(r[3])]); i += 1
        elif r[0] == '?':
            A = []
            while i < len(L) and L[i][0] == '?':
                a = [spoken(L[i][1]), []]; i += 1
                while i < len(L) and L[i][0] == 'r': a[1].append([who(L[i][1]), FACE[L[i][2]], spoken(L[i][3])]); i += 1
                A.append(a)
                if len(A) == 2 and i < len(L) and L[i][0] == '?' and A[0][1]:
                    # two answers are one question; a third belongs to them only when none of them has a reply of its own yet
                    if any(a[1] for a in A): break
            parts[-1].append(['?', A])
        elif r[0] == '*':
            n += 1; m = re.match(r'(\d+)\s', r[1]); k = m.group(1) if m else '#%d' % n; i += 1
            if re.search(r'\bin play\b', r[1], re.I):
                tell(say.pop(k + '<', None)); parts.append([]); tell(say.pop(k, None))
            elif k in say: tell(say.pop(k))
            else: tell(told(r[1]) or None)
        else: raise SystemExit('%s: a row I do not know: %r' % (name, r))
    if say: raise SystemExit('%s: told rows that match nothing: %s' % (name, list(say)))
    return parts


def index():
    """Quest id -> [title, main]. From the tables of INDEX.md."""
    I = {}
    for l in open(os.path.join(SC, 'INDEX.md'), encoding='utf-8'):
        m = re.match(r'\|\s*([●○])\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|', l)
        if m:
            for i, q in enumerate(re.findall(r'`(\w+)`', m.group(2))): I[q] = dict(t=clean(m.group(3)), main=m.group(1) == '●', gate=m.group(4), opens=m.group(5))
    return I


def build(name, I):
    L = json.load(open(os.path.join(SC, name + '.json'), encoding='utf-8')); qf = os.path.join(SC, name + '.q.json')
    T = json.load(open(qf, encoding='utf-8')) if os.path.exists(qf) else {}
    tells = T.pop('told', {}); n = int(re.sub(r'\D', '', name) or {'ENDINGS': 13, 'EPILOGUE': 14}[name]); B, O = {}, {}
    for b in L:
        h = [x.strip() for x in b['h'].split(' | ')]; k, a, *z = h[0].split(' ', 2)
        if k == '@own':
            P = O.setdefault(who(a), [])
            for r in b['rows']: P.append([r[4], FACE[r[2]], spoken(r[3])])
        elif k == '@talk':
            i = z[0]; P = rows(b['rows'], tells.pop(i, None), i); assert len(P) == 1, i; B[i] = ['t', who(a), P[0]]
        elif k == '@scene': B[a] = ['s', h[-1] if len(h) > 1 else '', rows(b['rows'], tells.pop(a, None), a)]
        else: raise SystemExit('%s: a block I do not know: %s' % (name, b['h']))
    if tells: raise SystemExit('%s.q.json: told for scenes that are not there: %s' % (name, list(tells)))
    D = dict(v=1, ch=n); Q = T.pop('quests', [])
    for q in Q:
        x = I.get(q['id']);
        if not x: raise SystemExit('%s.q.json: %s is not in INDEX.md' % (name, q['id']))
        q.setdefault('t', x['t'].replace("'", '’'))
        if x['main']: q['main'] = 1
    D.update(T); D['q'] = Q; D['b'] = B; D['o'] = O; check(name, D, I)
    # what an earlier chapter gave you keeps its name and its picture: after a reload only the chapter you're in is fetched
    for k in ('items', 'odd'):
        for e in ['CH%02d' % i for i in range(2, min(n, 13))] + (['ENDINGS'] if n > 13 else []):
            f = os.path.join(SC, e + '.q.json')
            if os.path.exists(f):
                for i, v in json.load(open(f, encoding='utf-8')).get(k, {}).items(): D.setdefault(k, {}).setdefault(i, v)
    odd = sorted({r[0] for P in O.values() for r in P} - WHEN - set(D.get('when', {})))
    if odd: print('%s: everyday lines nobody will say yet, for want of a "when" in its table: %s' % (name, ' '.join(odd)), file=sys.stderr)
    return D


def check(name, D, I):
    """Every block, quest and flag a table names is there."""
    B, bad, ids = D['b'], [], {q['id'] for q in D['q']}
    def blk(i, w):
        if isinstance(i, list): return   # rows as they stand
        j, _, p = str(i).partition('/')
        if j not in B or (p and (B[j][0] != 's' or int(p) > len(B[j][2]))): bad.append('%s: no block %s' % (w, i))
    def walk(x, w):
        if isinstance(x, dict):
            for k, v in x.items():
                if k in ('play', 'lines'): blk(v, w)
                elif k in ('alt', 'before'): blk(v[1], w)
                elif k in ('wait', 'later') and isinstance(v, dict):
                    for i in v.values(): blk(i, w)
                elif k in ('done', 'begun', 'past', 'step', 'after', 'spot') and not isinstance(v, (int, float)) and w != 'x':
                    for i in (v if isinstance(v, list) else [v]):
                        if isinstance(i, str) and i not in I: bad.append('%s: no quest %s' % (w, i))
                walk(v, w)
        elif isinstance(x, list):
            for v in x: walk(v, w)
    for q in D['q']:
        walk(q, q['id'])
        for s in q.get('steps', []):
            if s.get('g') and len(re.sub(r'\{\w+\}', '1', s['g']).split()) > 20: bad.append('%s: a goal of over 20 words: %s' % (q['id'], s['g']))
    walk({k: v for k, v in D.items() if k not in 'qbo'}, name)
    miss = [i for i in I if i.startswith('ch%d_' % D['ch']) and i not in ids] if D['q'] else []
    if miss: bad.append('quests in the index but not in the table: ' + ' '.join(miss))
    if bad: raise SystemExit(name + '.q.json\n  ' + '\n  '.join(bad))


def draft(name, I):
    """A first quest table out of the .md, to be checked by hand. '?' marks what a person has to decide."""
    md = open(os.path.join(SC, name + '.md'), encoding='utf-8').read(); Q = []
    for m in re.finditer(r'^### (\w+)(?:, `?\w+`?)* · (.+?)\n(.*?)(?=^### |^---|\Z)', md, re.S | re.M):
        q, body = m.group(1), m.group(3)
        if q not in I: continue
        g = re.search(r'\*\*(?:Goals?):\*\*\s*(.+)', body); f = lambda k: (re.search(r'\*\*%s:?\*\*:?\s*(.+)' % k, body) or [None, ''])[1]
        Q.append({'id': q, 'gate': {'?': I[q]['gate']}, 'at?': re.findall(r'`(\w+)`', f(r'Who, where, when')), 'mine': clean(f('In your hand')).strip('"“” '),
                  'steps': [{'g': clean(x).strip(), 'do': '?'} for x in (g.group(1).split('→') if g else [])], 'gives?': clean(f('Gives'))[:160]})
    print(json.dumps({'t': clean(re.search(r'# .*?: (.+)', md)[1]), 'quests': Q}, ensure_ascii=False, indent=1))


def main():
    A = sys.argv[1:]; I = index(); names = [a for a in A if not a.startswith('--')]
    if '--draft' in A: return draft(names[0], I)
    names = names or sorted(f[:-5] for f in os.listdir(SC) if re.fullmatch(r'[A-Z]+\d*\.json', f)); tot = 0; old = []
    for n in names:
        D = build(n, I); s = json.dumps(D, ensure_ascii=False, separators=(',', ':')); f = os.path.join(OUT, 'ch%02d.json' % D['ch'])
        if '--told' in A:
            for i, b in D['b'].items():
                if b[0] == 's':
                    for j, p in enumerate(b[2]):
                        for r in p:
                            if r[0] == '': print('%s%s  %s' % (i, '/%d' % (j + 1) if j else '', r[1]))
            continue
        import gzip; z = len(gzip.compress(s.encode())); tot += len(s.encode())
        if '--check' in A:
            if not os.path.exists(f) or open(f, encoding='utf-8').read() != s: old.append(f)
            continue
        os.makedirs(OUT, exist_ok=True); open(f, 'w', encoding='utf-8').write(s)
        print('%-9s %3d quests  %3d blocks  %4d everyday lines  %6.1f KB, %5.1f KB sent' % (n, len(D['q']), len(D['b']), sum(map(len, D['o'].values())), len(s.encode()) / 1024, z / 1024))
    if old: raise SystemExit('out of date (run tools/v3/mkscript.py): ' + ' '.join(map(os.path.basename, old)))
    if '--told' not in A and '--check' not in A: print('all of it: %.0f KB on disk, none of it in the page' % (tot / 1024))


if __name__ == '__main__': main()
