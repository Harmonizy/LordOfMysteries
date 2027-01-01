"""Narration takes. voice.py OUT.mp3 [first last]: script paragraphs first..last (all by default) in one request."""
import json, sys, os, urllib.request
S = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'script.json'))); a, b = map(int, sys.argv[2:4]) if len(sys.argv) > 3 else (0, len(S))
SAY = {'ทิงเก็น': 'Tingen', 'โนอาห์': 'โนอา', 'เอลซี': 'เอลซี่', 'ลาวอส': 'ลาวอส', 'ก้อย': 'ก้อย'}
txt = '\n\n'.join(s['th'] for s in S[a:b])
for x, y in SAY.items(): txt = txt.replace(x, y)
body = {'model': 'fish-audio/s3-pro:free', 'input': txt, 'voice': 'alloy', 'response_format': 'mp3', 'speed': .95}
r = urllib.request.Request('https://openrouter.ai/api/v1/audio/speech', json.dumps(body).encode(), {'Content-Type': 'application/json'})
try: open(sys.argv[1], 'wb').write(urllib.request.urlopen(r, timeout=280).read())
except urllib.error.HTTPError as e: print(e.code, e.read()[:300])
