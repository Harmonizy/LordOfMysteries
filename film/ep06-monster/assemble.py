"""Grade the shots into one palette and lay the mix under them, 12 pictures a second throughout. assemble.py SHOTS_DIR MIX.wav OUT.mp4 (needs plan.json: node render.cjs plan > SHOTS_DIR/plan.json)"""
import json, math, subprocess, sys
D, MIX, OUT = sys.argv[1:4]; S = json.load(open(D + '/plan.json')); FPS = 12; k = len(S) - 1; at = [math.ceil(s[1] * FPS - 1e-4) for s in S]
BASE = "colorbalance=rs=.015:gs=-.006:bs=-.008:rh=.010:gm=-.008:bh=-.014,curves=all='0/0.018 0.25/0.24 0.75/0.768 1/0.972'"
FADE = {'s01-thanks': (.35, 0), 's05-title': (.17, 0), 's09-sense': (.25, 0), 's23-house': (.17, 0), 's28-deeper': (0, .1), 's44-true': (.3, 0), 's47-ask': (.25, 0), 's49-scale': (.25, 0), 's52-attic': (.35, 0), 's54-end': (.35, 1.4)}
cmd, fc = ['ffmpeg', '-v', 'error', '-y'], ''
for i in range(k):
    n = S[i][0]; f = at[i + 1] - at[i]; a, b = FADE.get(n, (0, 0)); L = f / FPS; cmd += ['-i', f'{D}/{n}.mp4']
    fc += f'[{i}:v]trim=end_frame={f},setpts=PTS-STARTPTS,format=yuv444p,{BASE}' + (f',fade=t=in:d={a}:color=0x0e0b09' if a else '') + (f',fade=t=out:st={L - b}:d={b}:color=0x0e0b09' if b else '') + f'[v{i}];'
fc += ''.join(f'[v{i}]' for i in range(k)) + f'concat=n={k}:v=1,format=yuv420p[v]'
cmd += ['-i', MIX, '-filter_complex', fc, '-map', '[v]', '-map', f'{k}:a', '-r', '12', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-tune', 'animation', '-g', '24', '-maxrate', '30M', '-bufsize', '60M', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-shortest', OUT]
sys.exit(subprocess.run(cmd).returncode)
