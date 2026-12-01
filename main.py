import json,os,urllib.request as u
U=os.getenv('MAKEFUN_ENV_URL')or exit('no env')
BG=12000
N=[0];TT={};KL=[0]*64
class X(Exception):pass
PM=(8,4,4,8)+tuple(v for x in(3,7,13,21,31,45)for v in[x]*4)+(0,)*4
PK=(0,2,2,0,2,6,6,2,2,8,8,2,4,10,10,4,4,10,10,4,2,8,8,2,2,6,6,2,0,2,2,0)
MW=[PM[31-i]for i in range(32)];KW=[PK[31-i]for i in range(32)]
JU=[[]for _ in range(32)];JD=[[]for _ in range(32)];SU=[[]for _ in range(32)];SD=[[]for _ in range(32)]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:
   j=x*4+(y-x%2)//2;(SU if a>0 else SD)[i].append(j);x+=a;y+=b
   if 0<=x<8 and 0<=y<8:(JU if a>0 else JD)[i].append((j,x*4+(y-x%2)//2))
def G(bm,bk,wm,wk,sd):
 if sd:me,mk,oe,ok=wm,wk,bm,bk;J=JD;T=SD;c=0
 else:me,mk,oe,ok=bm,bk,wm,wk;J=JU;T=SU;c=7
 oc=me|mk|oe|ok;en=oe|ok;cp=[]
 def jp(z,s,oc,en,cap,kg):
  d=0
  for m,l in(J[s] if kg==0 else JU[s]+JD[s]):
   if en>>m&1 and not oc>>l&1:
    q=cap|1<<m;o2=oc^1<<m^1<<s|1<<l;e2=en^1<<m
    if kg==0 and l//4==c:cp.append(z|l<<5|q<<10|1<<42);d=1
    elif jp(z,l,o2,e2,q,kg):d=1
    else:cp.append(z|l<<5|q<<10);d=1
  return d
 p=me|mk
 while p:
  b=p&-p;s=b.bit_length()-1;p^=b;jp(s,s,oc,en,0,(mk>>s)&1)
 if cp:return cp
 q=[];p=me|mk
 while p:
  b=p&-p;s=b.bit_length()-1;p^=b;kg=(mk>>s)&1
  for l in(T[s] if kg==0 else SU[s]+SD[s]):
   if not oc>>l&1:q.append(s|l<<5|(1<<42 if kg==0 and l//4==c else 0))
 return q
def A(bm,bk,wm,wk,sd,m):
 s=m&31;e=m>>5&31;c=m>>10&4294967295;n=m>>42&1
 if sd:
  k=wk>>s&1;wm&=~(1<<s);wk&=~(1<<s);bm&=~c;bk&=~c
  if k or n:wk|=1<<e
  else:wm|=1<<e
 else:
  k=bk>>s&1;bm&=~(1<<s);bk&=~(1<<s);wm&=~c;wk&=~c
  if k or n:bk|=1<<e
  else:bm|=1<<e
 return bm,bk,wm,wk
def E(bm,bk,wm,wk,sd):
 s=0
 for m,v,t in((bm,100,PM),(bk,250,PK),(wm,-100,MW),(wk,-250,KW)):
  while m:
   b=m&-m;m^=b;s+=v+t[b.bit_length()-1]
 return s if sd==0 else -s
def Q(bm,bk,wm,wk,sd,a,b):
 N[0]+=1
 if N[0]>BG:raise X
 v=E(bm,bk,wm,wk,sd)
 ms=G(bm,bk,wm,wk,sd)
 if not ms:return-10000
 ms=[m for m in ms if m>>10]
 if not ms:return max(a,v)
 if v>=b:return b
 if v>a:a=v
 ms.sort(key=lambda m:-(m>>10).bit_count())
 for m in ms:
  v=-Q(*A(bm,bk,wm,wk,sd,m),1-sd,-b,-a)
  if v>=b:return b
  if v>a:a=v
 return a
def S(bm,bk,wm,wk,sd,d,a,b,pl):
 N[0]+=1
 if N[0]>BG:raise X
 k=bm|bk<<32|wm<<64|wk<<96|sd<<128
 t=TT.get(k);tm=0
 if t:
  tm=t[3]
  if t[0]>=d:
   v=t[1]
   if t[2]==0:return v
   if t[2]==1:
    if v>a:a=v
   elif v<b:b=v
   if a>=b:return v
 if d<=0:return Q(bm,bk,wm,wk,sd,a,b)
 ms=G(bm,bk,wm,wk,sd)
 if not ms:return-10000-d
 ms.sort(key=lambda m:(m!=tm,-(m>>10).bit_count(),m!=KL[pl]))
 f=0;bv=-99999
 for m in ms:
  v=-S(*A(bm,bk,wm,wk,sd,m),1-sd,d-1,-b,-a,pl+1)
  if v>bv:bv=v;tm=m
  if v>a:a=v
  if a>=b:
   if not m>>10:KL[pl]=m
   f=1;break
 TT[k]=(d,bv,f,tm)
 return bv
def R(bm,bk,wm,wk,sd,ms):
 TT.clear();best=ms[0]
 for d in range(1,14):
  N[0]=0
  try:
   ms.sort(key=lambda m:m!=best);bv=-99999
   for m in ms:
    v=-S(*A(bm,bk,wm,wk,sd,m),1-sd,d-1,-99999,99999,1)
    if v>bv:bv=v;best=m
  except X:break
 return best
def P(p,b):
 q=u.Request(U+p,json.dumps(b).encode(),{'content-type':'application/json'})
 with u.urlopen(q)as r:return json.load(r)
def si(n):
 f=ord(n[0])-97;r=int(n[1])-1
 return r*4+(f-r%2)//2
def mc(mv):
 sq=[si(mv[i:i+2])for i in range(0,len(mv),2)];c=0
 for a,b in zip(sq,sq[1:]):
  ra=a//4;rb=b//4
  if abs(ra-rb)==2:
   fa=(a%4)*2+ra%2;fb=(b%4)*2+rb%2;rm=(ra+rb)//2;fm=(fa+fb)//2;c|=1<<(rm*4+(fm-rm%2)//2)
 return c
def choose(g):
 pos=g['position'].split();lg=g['legal_moves']
 if len(lg)==1:return lg[0]
 B=[0]*4
 for i,ch in enumerate(pos[0]):
  z='bBwW'.find(ch)
  if z>=0:B[z]|=1<<i
 bm,bk,wm,wk=B
 sd=0 if pos[1]=='b' else 1
 ms=G(bm,bk,wm,wk,sd)
 if not ms:return lg[0]
 z=R(bm,bk,wm,wk,sd,ms)
 for mv in lg:
  if si(mv[:2])==z&31 and si(mv[-2:])==z>>5&31 and mc(mv)==z>>10&4294967295:return mv
 return lg[0]
while 1:
 g=P('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  g=P('/move',{'game':g['game'],'move':choose(g)})
