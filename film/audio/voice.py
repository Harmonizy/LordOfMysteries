"""Narration takes: the whole script in one request keeps one voice. usage: voice.py OUT.mp3 [seed-text]"""
import json, sys, urllib.request
S = json.load(open(__file__.rsplit('/', 1)[0] + '/script.json')); tag = sys.argv[2] if len(sys.argv) > 2 else ''
SAY = {'ไคลน์ โมเร็ตติ': 'ไคล โมเรตตี้', 'ไคลน์': 'ไคล', 'ทิงเก็น': 'ทิงเก้น', 'แบ็กลันด์': 'แบ็กลั่น', 'โจวหมิงรุ่ย': 'โจว หมิงรุ่ย', 'เรือเหาะ โรงงาน': 'เรือเหาะ, โรงงาน'}
if 'en' in sys.argv: SAY = {'ไคลน์ โมเร็ตติ': 'Klein Moretti', 'ไคลน์': 'Klein', 'ทิงเก็น': 'Tingen', 'แบ็กลันด์': 'Backlund', 'โจวหมิงรุ่ย': 'โจว หมิงรุ่ย', 'เดอะฟูล': 'The Fool'}
txt = '\n\n'.join(s['th'] for s in S)
for a, b in SAY.items(): txt = txt.replace(a, b)
body = {'model': 'fish-audio/s3-pro:free', 'input': tag + txt, 'voice': 'alloy', 'response_format': 'mp3', 'speed': .92}
r = urllib.request.Request('https://openrouter.ai/api/v1/audio/speech', json.dumps(body).encode(), {'Content-Type': 'application/json'})
try: open(sys.argv[1], 'wb').write(urllib.request.urlopen(r, timeout=280).read())
except urllib.error.HTTPError as e: print(e.code, e.read()[:300])
