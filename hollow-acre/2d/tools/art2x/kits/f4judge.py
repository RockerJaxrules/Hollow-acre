#!/usr/bin/env python3
"""f4judge.py: build one F4 drill's critic folder (tools/art2x/judge/f4_<kit>_r<N>/, gitignored), as plan §4 asks:

    SH_LIB=<library> python3 -I f4judge.py <kit> <round> <ours.png> [more.png ...] --cat furniture --query crate barrel
            [--refs Name1 Name2 ...] [--brief "text"]

writes sh_ref.png (Sun Haven pieces at x2 beside ours at the same game scale, by shref.py), ours_1x.png, ours_4x.png, a
grey and a night check (rules.grade_night, gain 1), measures.json (shmeasure.py --scale 2) and brief.txt. The hidden Sun
Haven comparison is added by the coordinator, never here. Sun Haven pixels only ever land in the gitignored judge folder.
"""
import argparse, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import kcore as K  # noqa: E402
import rules as R  # noqa: E402

SH = os.path.join(HERE, '..', 'sh')
JUDGE = os.path.join(HERE, '..', 'judge')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('kit')
    ap.add_argument('round', type=int)
    ap.add_argument('ours', nargs='+')
    ap.add_argument('--cat', required=True)
    ap.add_argument('--query', nargs='*', default=None)
    ap.add_argument('--n', type=int, default=3)
    ap.add_argument('--brief', default='')
    ap.add_argument('--extra', nargs='*', default=[], help='more of our sheets to copy in (stages, seasons)')
    ap.add_argument('--measure', nargs='*', default=None,
                    help='the sprites to measure, when the shown pieces carry a contact shadow layer (measure without it)')
    a = ap.parse_args()
    out = os.path.abspath(os.path.join(JUDGE, f'f4_{a.kit}_r{a.round}'))
    os.makedirs(out, exist_ok=True)
    py = [sys.executable, '-I']
    cmd = py + [os.path.join(SH, 'shref.py'), a.cat, '--n', str(a.n), '--scale', '2', '--out', os.path.join(out, 'sh_ref.png'),
                '--ours'] + [os.path.abspath(p) for p in a.ours]
    if a.query:
        cmd += ['--query'] + a.query
    print(subprocess.run(cmd, capture_output=True, text=True).stdout.strip())
    from PIL import Image
    imgs = [np.array(Image.open(p).convert('RGBA')) for p in a.ours]
    K.save(K.row([K.on_bg(i) for i in imgs]), os.path.join(out, 'ours_1x.png'))
    K.save(K.row([K.on_bg(i, scale=4) for i in imgs]), os.path.join(out, 'ours_4x.png'))
    K.save(K.row([K.on_bg(K.grey(i), scale=2) for i in imgs] + [K.on_bg(R.grade_night(i), bg=(14, 16, 26), scale=2) for i in imgs]),
           os.path.join(out, 'ours_grey_night_2x.png'))
    meas = []
    for p in (a.measure or a.ours):
        js = os.path.join(out, '_m.json')
        r = subprocess.run(py + [os.path.join(SH, 'shmeasure.py'), os.path.abspath(p), '--cat', a.cat, '--scale', '2', '--json', js],
                           capture_output=True, text=True)
        print(r.stdout.strip().splitlines()[-2])
        meas.append(json.load(open(js)))
        os.remove(js)
    json.dump(meas if len(meas) > 1 else meas[0], open(os.path.join(out, 'measures.json'), 'w'), indent=1)
    for e in a.extra:
        im = np.array(Image.open(e).convert('RGBA'))
        K.save(im, os.path.join(out, os.path.basename(e)))
    if a.brief:
        open(os.path.join(out, 'brief.txt'), 'w').write(a.brief.strip() + '\n')
    print('wrote', out)


if __name__ == '__main__':
    main()
