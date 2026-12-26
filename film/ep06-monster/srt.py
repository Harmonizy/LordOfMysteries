"""Thai subtitles from the script, timed by the narration transcript. srt.py WHISPER.json OUT.srt"""
import json, sys, os, difflib
H = os.path.dirname(os.path.abspath(__file__)); W = json.load(open(sys.argv[1]))['words']; S = json.load(open(H + '/audio/script.json')); C = json.load(open(H + '/audio/cuts.json')); ids = list(C)
# two lines the transcript skipped, timed by the pauses in the voice
HAND = {'pip': [(181.5, 'มีแค่พิป ที่ถามว่า พี่กลัวไหม'), (184.6, 'ไม่เคยมีใครถามเธอ'), (185.8, 'เรื่องที่เกิดขึ้นแล้วเลย')], 'sum': [(187.8, 'สรุป ข้อเด่น'), (189.55, 'เห็นก่อน รู้ภัยก่อน หลบได้ก่อน'), (193.05, 'ข้อด้อย เห็นไม่ครบ ไม่มีคนเชื่อ'), (196.2, 'และยิ่งอยากรู้ ก็ยิ่งอันตราย'), (198.6, 'ใช้มันเพื่อขยับตัว'), (200.2, 'อย่าใช้มันเพื่อจ้องมอง')]}
ch = [(c, w['start'] + (w['end'] - w['start']) * i / len(w['word'])) for w in W for i, c in enumerate(w['word']) if c != ' ']; out = []
for k, s in zip(ids, S):
    a, b, f = C[k]
    if k in HAND:
        H_ = HAND[k]; out += [(t - a + f, (H_[j + 1][0] if j + 1 < len(H_) else b) - a + f - .04, p) for j, (t, p) in enumerate(H_)]; continue
    seg = [(c, t) for c, t in ch if a - .15 <= t < b + .1]; ph = s['th'].split(' '); txt = ''.join(ph)
    T = [None] * (len(txt) + 1); m = difflib.SequenceMatcher(None, txt, ''.join(c for c, _ in seg), False)
    for x, y, n in m.get_matching_blocks():
        for i in range(n): T[x + i] = seg[y + i][1]
    T[0] = a if T[0] is None else T[0]; T[-1] = min(b, seg[-1][1] + .35); known = [i for i, t in enumerate(T) if t is not None]
    for i in range(len(T)):
        if T[i] is None: p = max(q for q in known if q < i); n = min(q for q in known if q > i); T[i] = T[p] + (T[n] - T[p]) * (i - p) / (n - p)
    rows, i = [], 0  # join short phrases into lines of at most ~40 characters
    for p in ph:
        if rows and len(rows[-1][0]) + len(p) < 34: rows[-1][0] += ' ' + p
        else: rows.append([p, T[i]])
        i += len(p)
    for j, (p, t) in enumerate(rows): e = rows[j + 1][1] if j + 1 < len(rows) else T[-1]; out.append((t - a + f, e - a + f - .04, p))
F = lambda t: f'{int(t // 3600):02d}:{int(t // 60) % 60:02d}:{int(t % 60):02d},{int(t * 1000) % 1000:03d}'
open(sys.argv[2], 'w').write('\n'.join(f'{i}\n{F(a)} --> {F(b)}\n{p}\n' for i, (a, b, p) in enumerate(out, 1)))
