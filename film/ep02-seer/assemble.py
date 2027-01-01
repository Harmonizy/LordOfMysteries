"""Grade the shots into one palette and lay the mix under them. assemble.py SHOTS_DIR MIX.wav OUT.mp4"""
import json, os, subprocess, sys
D, MIX, OUT = sys.argv[1:4]; S = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shots.json')))['starts']; FPS = 24
BASE = "colorbalance=rs=.02:gs=-.008:bs=-.01:rh=.012:gm=-.012:bh=-.02,curves=all='0/0.022 0.25/0.235 0.75/0.765 1/0.965'"
GRADE = {'s06-aura': 'eq=saturation=.84:contrast=1.03', 's07-fish': 'eq=saturation=.84', 's15-dread': 'eq=saturation=.80:contrast=1.02', 's03-card': 'eq=saturation=.95:brightness=.01', 's25-clown': 'eq=saturation=.95:brightness=.01'}
FADE = {'s01-search': (.4, 0), 's06-aura': (.2, 0), 's08-glove': (.35, 0), 's13-dream': (.4, 0), 's19-home': (.5, 0), 's21-paths': (.4, .3), 's26-end': (0, 1.6)}
cmd, fc = ['ffmpeg', '-v', 'error', '-y'], ''; k = len(S) - 1
for i in range(k):
    n = S[i][0]; f = round((S[i + 1][1] - S[i][1]) * FPS); a, b = FADE.get(n, (0, 0)); L = f / FPS; cmd += ['-i', f'{D}/{n}.mp4']
    fc += f'[{i}:v]fps={FPS},trim=end_frame={f},setpts=PTS-STARTPTS,format=yuv444p,' + (GRADE[n] + ',' if n in GRADE else '') + BASE + (f',fade=t=in:d={a}:color=0x0e0b09' if a else '') + (f',fade=t=out:st={L - b}:d={b}:color=0x0e0b09' if b else '') + f'[v{i}];'
fc += ''.join(f'[v{i}]' for i in range(k)) + f'concat=n={k}:v=1,vignette=PI/9,format=yuv420p[v]'
cmd += ['-i', MIX, '-filter_complex', fc, '-map', '[v]', '-map', f'{k}:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '22', '-tune', 'animation', '-maxrate', '24M', '-bufsize', '48M', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-shortest', OUT]
sys.exit(subprocess.run(cmd).returncode)
