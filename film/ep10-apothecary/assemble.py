"""Grade the shots into one palette and lay the mix under them, 12 pictures a second throughout. assemble.py SHOTS_DIR MIX.wav OUT.mp4 (needs plan.json: node render.cjs plan > SHOTS_DIR/plan.json, and the three pages/ rendered into SHOTS_DIR by pages.sh)"""
import json, math, subprocess, sys
D, MIX, OUT = sys.argv[1:4]; S = json.load(open(D + '/plan.json')); FPS = 12; k = len(S) - 1; at = [math.ceil(s[1] * FPS - 1e-4) for s in S]
BASE = "colorbalance=rs=.015:gs=-.006:bs=-.008:rh=.010:gm=-.008:bh=-.014,curves=all='0/0.018 0.25/0.24 0.75/0.768 1/0.972'"
FADE = {'s01-hook': (.35, 0), 's05-card': (0, .12), 's09-aura': (.25, 0), 's12-room': (.3, 0), 's13-sight': (.25, 0), 's16-empty': (.2, 0), 's17-eli': (.2, 0), 's19-pierce': (.35, 0), 's21-wrong': (.3, 0), 's22-quiet': (.35, 0), 's24-dead': (.4, 0), 's25-twist': (.3, 0), 's29-harrow': (.25, 0), 's31-well': (.35, 0), 's32-sum': (.25, 0), 's33-bottles': (.25, 0), 's35-dark': (.4, .3), 's36-end': (.4, 1.3)}
# the end card is printed in spot blue; her medicine is green
D_ = "between(X,700,1200)*between(Y,300,640)*clip((b(X,Y)-r(X,Y)+34)/34,0,1)"  # the liquid only, soft at the edges
TINT = {'s36-end': f",avgblur=sizeX=5:planes=6,format=gbrp,geq=r='r(X,Y)*(1-.42*{D_})':g='g(X,Y)*(1-.04*{D_})':b='b(X,Y)*(1-.42*{D_})',format=yuv444p"}
cmd, fc = ['ffmpeg', '-v', 'error', '-y'], ''
for i in range(k):
    n = S[i][0]; f = at[i + 1] - at[i]; a, b = FADE.get(n, (0, 0)); L = f / FPS; cmd += ['-i', f'{D}/{n}.mp4']
    fc += f'[{i}:v]trim=end_frame={f},setpts=PTS-STARTPTS,format=yuv444p' + TINT.get(n, '') + f',{BASE}' + (f',fade=t=in:d={a}:color=0x0e0b09' if a else '') + (f',fade=t=out:st={L - b}:d={b}:color=0x0e0b09' if b else '') + f'[v{i}];'
fc += ''.join(f'[v{i}]' for i in range(k)) + f'concat=n={k}:v=1,format=yuv420p[v]'
cmd += ['-i', MIX, '-filter_complex', fc, '-map', '[v]', '-map', f'{k}:a', '-r', '12', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-tune', 'animation', '-g', '24', '-maxrate', '8M', '-bufsize', '16M', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '320k', '-cutoff', '18000', '-movflags', '+faststart', '-shortest', OUT]
sys.exit(subprocess.run(cmd).returncode)
