"""Grade every shot into one palette, cut them to the score and lay the mix under them. assemble.py SHOTS_DIR MIX.wav OUT.mp4"""
import json, os, subprocess, sys
D, MIX, OUT = sys.argv[1:4]; J = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shots.json'))); FPS = J['fps']
# warm paper lights, brown-black shadows; only the horror shot is pushed darker
BASE = "colorbalance=rs=.02:gs=-.008:bs=-.01:rh=.012:gm=-.012:bh=-.02,curves=all='0/0.022 0.25/0.235 0.75/0.765 1/0.965'"
GRADE = {'07-monster': 'eq=contrast=1.06:brightness=-.02', '09-theatre': 'eq=saturation=.84', '10-clown': 'eq=saturation=.78:contrast=1.02', '11-table': 'eq=saturation=.80:contrast=1.07:brightness=-.02', '12-card': 'eq=saturation=.95:brightness=.01'}
FADE = {'08-scales': (.5, 0), '09-theatre': (.5, 0), '11-table': (.5, .35), '12-card': (.4, .3), '15-mirror': (.0, .0), '16-title': (0, 1.5)}
cmd, fc = ['ffmpeg', '-v', 'error', '-y'], ''
for i, (n, f) in enumerate(J['shots']):
    cmd += ['-i', f'{D}/{n}.mp4']; a, b = FADE.get(n, (0, 0)); L = f / FPS
    fc += f'[{i}:v]fps={FPS},trim=end_frame={f},setpts=PTS-STARTPTS,format=yuv444p,' + (GRADE[n] + ',' if n in GRADE else '') + BASE + (f',fade=t=in:d={a}:color=0x0e0b09' if a else '') + (f',fade=t=out:st={L - b}:d={b}:color=0x0e0b09' if b else '') + f'[v{i}];'
k = len(J['shots']); fc += ''.join(f'[v{i}]' for i in range(k)) + f'concat=n={k}:v=1,vignette=PI/9,format=yuv420p[v]'
cmd += ['-i', MIX, '-filter_complex', fc, '-map', '[v]', '-map', f'{k}:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '22', '-tune', 'animation', '-maxrate', '24M', '-bufsize', '48M', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-shortest', OUT]
sys.exit(subprocess.run(cmd).returncode)
