# MakeHuman data (CC0, npm package ara3d-data, assets/) -> one rigged figure (.bin): build.py THIS_DIR ASSETS OUT outfit hair|- shoes|- NUMPY_DIR [target=k,...]; FIG=f in the environment builds on the female base
import sys,json,struct; W,A,OUT,OUTFIT,HAIR,SHOES=sys.argv[1:7]; sys.path.insert(0,W); sys.path.append(sys.argv[7])
import numpy as np; from pack import load
def arr(f):
    m,h,b=load(A+'/'+f); return h['meta'],{a['name']:np.frombuffer(b,dtype={'Uint32Array':'<u4','Uint16Array':'<u2','Uint8Array':'u1','Float32Array':'<f4'}[a['type']],count=a['length'],offset=a['offset']) for a in h['arrays']}
bm,B=arr('base.pack'); P=B['positions'].reshape(-1,3).astype('f8').copy(); tm,T=arr('targets.pack'); TT=tm['targets']
nv0=len(P)
def tgt(n,k):
    a,c,s=TT[n]; i=np.cumsum(T['idx'][a:a+c].astype('i8'))
    if k:
        assert i.max(initial=0)<nv0,(n,i.max())
        for ax,q in enumerate('xyz'): P[i,ax]+=(np.cumsum(T[q+'lo'][a:a+c].astype('i8')|(T[q+'hi'][a:a+c].astype('i8')<<8))&0xffff).astype('u2').view('<i2')*s*k
Y='macrodetails/'; U=Y+'universal-male-young-averagemuscle-'
import os; FEM=os.environ.get('FIG')=='f'; UF=Y+'universal-female-young-averagemuscle-'
MALE=[(Y+'caucasian-male-young',.7),(Y+'asian-male-young',.3),(U+'averageweight',.45),(U+'minweight',.55),(Y+'proportions/male-young-averagemuscle-minweight-idealproportions',.8),(Y+'height/male-young-averagemuscle-averageweight-maxheight',.25)]
FEMALE=[(Y+'caucasian-female-young',.6),(Y+'asian-female-young',.4),(UF+'averageweight',.4),(UF+'minweight',.6),(Y+'proportions/female-young-averagemuscle-minweight-idealproportions',.8)]
for n,k in (FEMALE if FEM else MALE): tgt(n,k)
if len(sys.argv)>8:
    for kv in sys.argv[8].split(','): n,k=kv.split('='); tgt(n,float(k))
J={k:P[v].mean(0) for k,v in bm['joints'].items()}; bones={b['name']:b for b in bm['bones']}
KEEP=['root','spine05','spine04','spine03','spine02','spine01','neck01','neck02','neck03','head']+[b+s for s in('.L','.R') for b in ['clavicle','shoulder01','upperarm01','upperarm02','lowerarm01','lowerarm02','wrist','metacarpal1','metacarpal2','metacarpal3','metacarpal4']+[f'finger{f}-{j}' for f in range(1,6) for j in(1,2,3)]+['pelvis','upperleg01','upperleg02','lowerleg01','lowerleg02','foot']]
ix={n:i for i,n in enumerate(KEEP)}; names=[b['name'] for b in bm['bones']]
def up(n):
    while n not in ix: n=bones[n]['parent']
    return n
# order parents first
def par(n):
    p=bones[n].get('parent'); return -1 if not p else ix[up(p)]
bmap=np.array([ix[up(n)] for n in names]); nv=len(P); NB=len(KEEP); WG=np.zeros((nv,NB),'f4')
for v in range(nv):
    for k in range(B['wOff'][v],B['wOff'][v+1]): WG[v,bmap[B['wBone'][k]]]+=B['wVal'][k]
parts=[]
def part(name,pos,wg,faces,fuv,uvs,mat=None):
    # split on uv seams, keep smooth normals from the unsplit mesh
    tri=[];tu=[]
    for f,u in zip(faces,fuv):
        for a,b,c in ([(0,1,2),(0,2,3)] if len(f)==4 and f[3]!=f[2] and f[3]!=f[0] else [(0,1,2)]): tri.append((f[a],f[b],f[c])); tu.append((u[a],u[b],u[c]))
    tri=np.array(tri);tu=np.array(tu); n=np.zeros_like(pos); fn=np.cross(pos[tri[:,1]]-pos[tri[:,0]],pos[tri[:,2]]-pos[tri[:,0]])
    for k in range(3): np.add.at(n,tri[:,k],fn)
    n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
    key=tri.reshape(-1).astype('i8')*1000003+tu.reshape(-1); _,first,inv=np.unique(key,return_index=True,return_inverse=True); vi=tri.reshape(-1)[first]; ui=tu.reshape(-1)[first]
    w=wg[vi]; o=np.argsort(-w,1)[:,:4]; ww=np.take_along_axis(w,o,1); ww/=ww.sum(1,keepdims=True)+1e-9
    parts.append(dict(name=name,p=pos[vi].astype('<f4'),n=n[vi].astype('<f4'),u=uvs[ui].astype('<f4'),j=o.astype('u1'),w=ww.astype('<f4'),i=inv.reshape(-1).astype('<u4'),mat=mat)); print(name,len(vi),len(tri),pos.min(0).round(2),pos.max(0).round(2))
def proxy(kind,name):
    m,X=arr(f'proxies/{kind}_{name}.pack'); r=X['refs'].reshape(-1,3).astype(int);w=X['weights'].reshape(-1,3);o=X['offsets'].reshape(-1,3); s=np.array([abs(P[a][ax]-P[b][ax])/d for ax,(a,b,d) in enumerate(m['scale'])]) if m.get('scale') else np.ones(3)
    pos=(P[r]*w[...,None]).sum(1)+o*s; wg=(WG[r]*w[...,None]).sum(1); wg=np.clip(wg,0,None); fs=X['faceSizes']; k=4; fv=X['faceVerts'].reshape(-1,k).astype(int); fu=X['faceUVs'].reshape(-1,k).astype(int); fv=[f[:n] for f,n in zip(fv,fs)]
    part(kind,pos,wg,fv,fu,X['uvs'].reshape(-1,2),(m.get('material') or {}).get('diffuse')); return set(X['deleteVerts'].tolist())
dele=proxy('outfit',OUTFIT)
if HAIR!='-': proxy('hair',HAIR)
if SHOES!='-': dele|=proxy('shoes',SHOES)
fv=B['faceVerts'].reshape(-1,4).astype(int);fu=B['faceUVs'].reshape(-1,4).astype(int); uv=B['uvs'].reshape(-1,2)
print('regions',np.unique(B['regions'],return_counts=True)); d=np.zeros(nv,bool); d[list(dele)]=1; dom=WG.argmax(1); vis=~d[fv].all(1)
hand=np.isin(dom,[ix[n] for n in KEEP if n.startswith(('finger','metacarpal','wrist'))]); head=np.isin(dom,[ix[n] for n in('head','neck01','neck02','neck03','spine01')])&(P[:,1]<9.3)
part('hands',P,WG,fv[vis&hand[fv].any(1)],fu[vis&hand[fv].any(1)],uv); part('head',P,WG,fv[vis&head[fv].all(1)],fu[vis&head[fv].all(1)],uv)
blob=b'';hd=dict(bones=[dict(n=n,p=par(n),h=J[bones[n]['head']].round(5).tolist(),t=J[bones[n]['tail']].round(5).tolist()) for n in KEEP],parts=[])
for q in parts:
    e=dict(name=q['name'],mat=q['mat'],nv=len(q['p']),ni=len(q['i']))
    for k,a in dict(p=q['p'],n=(q['n']*127).round().astype('i1'),u=q['u'],j=q['j'],w=(q['w']*255).round().astype('u1'),i=q['i'] if len(q['p'])>65535 else q['i'].astype('<u2')).items(): blob+=b'\0'*(-len(blob)%4); e[k]=len(blob); blob+=a.tobytes()
    hd['parts'].append(e)
h=json.dumps(hd,separators=(',',':')).encode(); h+=b' '*(-len(h)%4); open(OUT,'wb').write(struct.pack('<I',len(h))+h+blob); print(OUT,len(blob))
