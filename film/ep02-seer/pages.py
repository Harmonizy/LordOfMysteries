"""One page per shot around shots/NAME.js; lengths come from shots.json (film seconds, start of each shot)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); S = json.load(open(D + '/shots.json'))['starts']; V = '/.claude/skills/cinematic-3d-video/templates/starter/vendor/three/'
for i, (n, a) in enumerate(S[:-1]):
    open(f'{D}/{n}.html', 'w').write(f'''<!doctype html><html lang="th"><head><meta charset="utf-8"><title>{n}</title><link rel="stylesheet" href="../../style-tests/fonts/fonts.css"><link rel="stylesheet" href="../../style-tests/lib/page.css">
<script type="importmap">{{"imports":{{"three":"{V}build/three.module.min.js","three/addons/":"{V}examples/jsm/"}}}}</script></head><body><script>window.T0={a};window.DURATION={round(S[i+1][1]-a+.1,3)}</script><script type="module" src="shots/{n}.js"></script></body></html>
''')
