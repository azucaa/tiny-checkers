import json,os,sys,urllib.request as U,urllib.error as UE
E=os.environ["MAKEFUN_ENV_URL"]
R=[i//4 for i in range(32)]
F=[(i%4)*2+(i//4)%2 for i in range(32)]
D=[(1,-1),(1,1),(-1,-1),(-1,1)]
S=[[-1]*4 for _ in range(32)]
J=[[-1]*4 for _ in range(32)]
for s in range(32):
 for d,(x,y) in enumerate(D):
  r,f=R[s]+x,F[s]+y
  if 0<=r<8 and 0<=f<8:S[s][d]=r*4+f//2
  r,f=r+x,f+y
  if 0<=r<8 and 0<=f<8:J[s][d]=r*4+f//2
MP={'.':0,'b':1,'B':2,'w':3,'W':4}
SQ={}
for s in range(32):SQ["abcdefgh"[F[s]]+str(R[s]+1)]=s
def nm(m):return "".join("abcdefgh"[F[s]]+str(R[s]+1) for s in m)
def dr(p):return range(4) if p%2==0 else (0,1) if p==1 else (2,3)
def caps(b,s,p,path,out):
 f=False
 for d in dr(p):
  m=S[s][d];l=J[s][d]
  if m<0 or l<0 or b[l]:continue
  v=b[m]
  if not v or (v<3)==(p<3):continue
  f=True;b[s]=0;b[m]=0;q=p
  cr=(p==1 and R[l]==7)or(p==3 and R[l]==0)
  if cr:q=p+1
  b[l]=q;n=len(out)
  if cr:out.append(path+[l])
  elif not caps(b,l,q,path+[l],out):out.append(path+[l])
  b[s]=p;b[m]=v;b[l]=0
 return f
def gen(b,sd):
 out=[]
 for s,p in enumerate(b):
  if p and (p<3)==(sd==0):caps(b,s,p,[s],out)
 if out:return out
 for s,p in enumerate(b):
  if p and (p<3)==(sd==0):
   for d in dr(p):
    t=S[s][d]
    if t>=0 and not b[t]:out.append([s,t])
 return out
def app(b,mv):
 b=b[:];p=b[mv[0]];b[mv[0]]=0;c=mv[0];cp=False
 for t in mv[1:]:
  if abs(R[t]-R[c])==2:
   b[((R[t]+R[c])//2)*4+((F[t]+F[c])//2)//2]=0;cp=True
  c=t
 if p==1 and R[c]==7:p=2
 if p==3 and R[c]==0:p=4
 b[c]=p;return b,cp
def ev(b):
 s=0
 for i,p in enumerate(b):
  if not p:continue
  r=R[i];c=2<=F[i]<=5
  if p==1:v=100+r*8+c*7+(16 if r==6 else 5 if r==0 else 0)
  elif p==3:v=100+(7-r)*8+c*7+(16 if r==1 else 5 if r==7 else 0)
  else:v=200+c*14+(6 if 2<=r<=5 else 0)
  s+=v if p<3 else -v
 return s
TT={}
ND=[0];CAP=10000
def key(b,sd):return bytes(b)+bytes([sd])
def neg(b,sd,q,d,a,be,ply):
 ND[0]+=1
 if ND[0]>CAP:raise TimeoutError
 if q>=40:return 0
 mv=gen(b,sd)
 if not mv:return -9999+ply
 ic=abs(R[mv[0][1]]-R[mv[0][0]])==2
 if d<=0 and not ic:return ev(b)if sd==0 else -ev(b)
 k=key(b,sd);tt=TT.get(k);bm=None
 if tt and tt[0]>=d and ply>0:
  if tt[2]==0:return tt[1]
  if tt[2]==1:a=max(a,tt[1])
  else:be=min(be,tt[1])
  if a>=be:return tt[1]
  bm=tt[3]
 def sc(m):
  z=0;c=m[0]
  for t in m[1:]:
   if abs(R[t]-R[c])==2:z+=10+(2 if b[((R[t]+R[c])//2)*4+((F[t]+F[c])//2)//2]%2==0 else 1)
   c=t
  if (b[m[0]]==1 and R[m[-1]]==7)or(b[m[0]]==3 and R[m[-1]]==0):z+=8
  return z
 mv.sort(key=sc,reverse=True)
 if bm and bm in mv:mv.remove(bm);mv.insert(0,bm)
 best=-100000;bst=mv[0];fl=2;aa=a
 for m in mv:
  nb,cp=app(b,m)
  v=-neg(nb,1-sd,0 if cp else q+1,d-1,-be,-a,ply+1)
  if v>best:best=v;bst=m
  if v>a:a=v
  if a>=be:fl=1;break
 else:fl=0 if best>aa else 2
 if ply>0:TT[k]=(d,best,fl,bst)
 return best
def choose(pos,legal):
 a=pos.split();b=[MP[c] for c in a[0]];sd=0 if a[1]=='b' else 1;q=int(a[2])
 ours={nm(m):m for m in gen(b,sd)}
 mv=[ours[x] for x in legal if x in ours]
 if not mv:return legal[0]
 if len(mv)==1:return nm(mv[0])
 TT.clear();ND[0]=0;best=mv[0]
 for d in range(4,13):
  try:
   bv=-100000;bm=mv[0];al=-100000
   for m in mv:
    nb,cp=app(b,m)
    v=-neg(nb,1-sd,0 if cp else q+1,d-1,-100000,-al,1)
    if v>bv:bv=v;bm=m
    if v>al:al=v
   best=bm;mv.remove(bm);mv.insert(0,bm)
  except TimeoutError:break
 return nm(best)
def post(p,bo):
 r=U.Request(E+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with U.urlopen(r) as x:return json.load(x)
 except UE.HTTPError as e:
  if e.code==400:return None
  raise
while True:
 g=post("/game",{})
 if not g or g["status"]=="done":break
 while g["status"]=="your_move":
  m=choose(g["position"],g["legal_moves"]);done=False
  for t in [m]+[x for x in g["legal_moves"] if x!=m]:
   g2=post("/move",{"game":g["game"],"move":t})
   if g2 is not None:g=g2;done=True;break
  if not done:break
 print("game",g.get("game"),g.get("outcome"),g.get("reason"),file=sys.stderr)
print("done",file=sys.stderr)
