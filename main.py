import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
D=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;L=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  r2,f2=r+dr,f+df
  if 0<=r2<8 and 0<=f2<8:
   j=r2*4+(f2-r2%2)//2;r3,f3=r+2*dr,f+2*df;k=r3*4+(f3-r3%2)//2 if 0<=r3<8 and 0<=f3<8 else -1;L.append((j,k,dr))
 D.append(L)
R=[i//4 for i in range(32)];C=[(i%4)*2+i//4%2 for i in range(32)]
CB=[6 if C[i] in(3,4)else 3 if C[i] in(2,5)else 0 for i in range(32)]
KB=[8 if R[i] in(3,4)and C[i] in(3,4)else 4 if R[i] in(2,5)and C[i] in(2,5)else 0 for i in range(32)]
V=([-(300+KB[i])for i in range(32)],[-(100+7*(7-R[i])+CB[i]+(4 if R[i]==7 else 0))for i in range(32)],[0]*32,[100+7*R[i]+CB[i]+(4 if R[i]==0 else 0)for i in range(32)],[300+KB[i]for i in range(32)])
TT={};N=[0];BUD=40000
class X(Exception):pass
def mid(a,c):
 ra=a//4;fa=(a%4)*2+ra%2;rc=c//4;fc=(c%4)*2+rc%2;rm=(ra+rc)//2;fm=(fa+fc)//2
 return rm*4+(fm-rm%2)//2
def sq(i):
 r=i//4
 return F[(i%4)*2+r%2]+str(r+1)
def idx(n):
 f=F.index(n[0]);r=int(n[1])-1
 return r*4+(f-r%2)//2
def jumps(b,i,p,path):
 r=[]
 for j,k,dr in D[i]:
  if k>=0 and b[j]*p<0 and not b[k] and(abs(p)==2 or dr*p>0):
   q=b[j];b[j]=0;b[i]=0;b[k]=p
   z=path+[k] if path else[i,k]
   if(p==1 and k>=28)or(p==-1 and k<4):r.append(z)
   else:
    s=jumps(b,k,p,z);r+=s if s else[z]
   b[k]=0;b[i]=p;b[j]=q
 return r
def gen(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:c+=jumps(b,i,p,[])
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for j,k,dr in D[i]:
    if not b[j] and(abs(p)==2 or dr*p>0):m.append([i,j])
 return m
def ap(b,m):
 c=b[:];p=c[m[0]];c[m[0]]=0
 for a2,c2 in zip(m,m[1:]):
  if abs(c2//4-a2//4)==2:c[mid(a2,c2)]=0
 c[m[-1]]=p
 if p==1 and m[-1]>=28:c[m[-1]]=2
 elif p==-1 and m[-1]<4:c[m[-1]]=-2
 return c
def ev(b,s):
 return s*sum(V[p+2][i]for i,p in enumerate(b)if p)
def qs(b,s,a,be):
 N[0]+=1
 if N[0]>BUD:raise X
 v=ev(b,s)
 if v>=be:return v
 if v>a:a=v
 for m in gen(b,s):
  if len(m)>2:
   v=-qs(ap(b,m),-s,-be,-a)
   if v>a:a=v
   if a>=be:break
 return a
def srch(b,s,d,a,be,ply):
 N[0]+=1
 if N[0]>BUD:raise X
 if d<=0:return qs(b,s,a,be)
 k=(tuple(b),s);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:be=min(be,e[1])
  if a>=be:return e[1]
 ms=gen(b,s)
 if not ms:return-10000+ply
 bm=e[3]if e else None
 ms.sort(key=lambda m:(m!=bm,-len(m)))
 best=-10**9;bv=None;fl=2
 for m in ms:
  v=-srch(ap(b,m),-s,d-1,-be,-a,ply+1)
  if v>best:best=v;bv=m
  if v>a:a=v;fl=0
  if a>=be:fl=1;break
 TT[k]=(d,best,fl,bv)
 return best
def post(p,body):
 q=u.Request(E+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q)as r:return json.load(r)
 except u.HTTPError as e:
  if e.code==400:return None
  raise
def choose(g):
 b=[0]*32
 for i,ch in enumerate(g["position"].split()[0]):b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(ch,0)
 s=1 if g["colour"]=="black" else-1
 ms=[[idx(mv[i:i+2])for i in range(0,len(mv),2)]for mv in g["legal_moves"]]
 N[0]=0;best=ms[0]
 for d in range(1,13):
  try:
   bm=TT.get((tuple(b),s),[0,0,0,None])[3]
   o=sorted(ms,key=lambda m:(m!=bm,-len(m)))
   bv=-10**9;bb=ms[0]
   for m in o:
    v=-srch(ap(b,m),-s,d-1,-10**9,10**9,1)
    if v>bv:bv=v;bb=m
   best=bb
  except X:break
 return "".join(sq(i)for i in best)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  mv=choose(g)
  h=post("/move",{"game":g["game"],"move":mv})
  if h is None:
   h=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
   if h is None:sys.exit("move refused")
  g=h
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
