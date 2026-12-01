import os,json
from http.client import HTTPConnection
K=200
B=40000
S=[[]for _ in range(32)]
J=[[]for _ in range(32)]
PM=[0]*32
PK=[0]*32
NM=['']*32
for i in range(32):
 r,f=i//4,2*(i%4)+(i//4&1)
 NM[i]=chr(97+f)+str(r+1)
 for a in(-1,1):
  for b in(-1,1):
   x,y=r+a,f+b
   if 0<=x<8 and 0<=y<8:
    S[i].append((x*4+y//2,a))
    x2,y2=r+2*a,f+2*b
    if 0<=x2<8 and 0<=y2<8:J[i].append((x*4+y//2,x2*4+y2//2,a))
 c=7-abs(2*f-7);d=7-abs(2*r-7)
 PM[i]=r*0+c+(10 if i<4 else 0)
 PK[i]=c+d
def jp(b,s,i,p,pa,ca,o):
 for m,t,a in J[i]:
  q=b[m]
  if q and(q>2)==(s>0) and not b[t] and(p%2==0 or a==s):
   c=bytearray(b);c[i]=0;c[m]=0
   if(p==1 and t>27)or(p==3 and t<4):
    c[t]=p+1;o.append((pa+(t,),ca+(m,)))
   else:
    c[t]=p;n=bytes(c);k=len(o);jp(n,s,t,p,pa+(t,),ca+(m,),o)
    if len(o)==k:o.append((pa+(t,),ca+(m,)))
def gn(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and(p>2)!=(s>0):jp(b,s,i,p,(i,),(),o)
 if o:return o
 for i,p in enumerate(b):
  if p and(p>2)!=(s>0):
   for t,a in S[i]:
    if not b[t] and(p%2==0 or a==s):o.append(((i,t),()))
 return o
def ap(b,m):
 c=bytearray(b);p=c[m[0][0]];c[m[0][0]]=0
 for x in m[1]:c[x]=0
 t=m[0][-1]
 if(p==1 and t>27)or(p==3 and t<4):p+=1
 c[t]=p
 return bytes(c)
def ev(b,s):
 v=0
 for i,p in enumerate(b):
  if p:
   q=(100 if p%2 else K)+(PM[i] if p==1 else PM[31-i] if p==3 else PK[i])
   v+=q*(s if p<3 else -s)
 if v>0:v+=v//6
 return v
class X(Exception):pass
TT={}
KL=[0]*128
HS=[0]*1024
ND=0
def qs(b,s,a,e,p):
 global ND
 ND+=1
 if ND>B:raise X
 v=ev(b,s)
 if v>=e:return e
 if v>a:a=v
 m=gn(b,s)
 if not m:return -99999+p
 if m[0][1]:
  m.sort(key=lambda z:-sum(100 if b[c]%2 else K for c in z[1]))
  for z in m:
   v=-qs(ap(b,z),-s,-e,-a,p+1)
   if v>=e:return e
   if v>a:a=v
 return a
def sr(b,s,d,a,e,p):
 global ND
 ND+=1
 if ND>B:raise X
 if d<=0:return qs(b,s,a,e,p)
 k=(b,s)
 t=TT.get(k)
 bm=0
 if t and t[0]>=d:
  if t[2]==0:return t[1]
  if t[2]==1 and t[1]>=e:return t[1]
  if t[2]==2 and t[1]<=a:return t[1]
  bm=t[3]
 m=gn(b,s)
 if not m:return -99999+p
 def ok(z):
  if z==bm:return 99999
  if z[1]:return 10000+sum(100 if b[c]%2 else K for c in z[1])
  q=z[0][0]*32+z[0][-1]
  if q==KL[p*2] or q==KL[p*2+1]:return 5000
  return HS[q]
 m.sort(key=ok,reverse=True)
 ao=a;bv=m[0]
 for n,z in enumerate(m):
  nb=ap(b,z)
  if n:
   v=-sr(nb,-s,d-1,-a-1,-a,p+1)
   if v>a and v<e:v=-sr(nb,-s,d-1,-e,-a,p+1)
  else:v=-sr(nb,-s,d-1,-e,-a,p+1)
  if v>a:
   a=v;bv=z
   if a>=e:
    if not z[1]:
     q=z[0][0]*32+z[0][-1]
     if KL[p*2]!=q:KL[p*2+1]=KL[p*2];KL[p*2]=q
     HS[q]+=d*d
    break
 if a<=ao:f=2
 elif a>=e:f=1
 else:f=0
 TT[k]=(d,a,f,bv)
 return a
def rt(b,s,nc):
 global ND
 ND=0
 m=gn(b,s)
 if len(m)<2:return m[0]
 if len(TT)>200000:TT.clear()
 bs=m[0];sc=[]
 for d in range(2,13):
  try:
   o=m[:]
   if bs in o:o.remove(bs);o.insert(0,bs)
   a=-10**9;bb=bs;ss=[]
   for n,z in enumerate(o):
    nb=ap(b,z)
    if n:
     v=-sr(nb,-s,d-1,-a-1,-a,1)
     if v>a:v=-sr(nb,-s,d-1,-10**9,-a,1)
    else:v=-sr(nb,-s,d-1,-10**9,-a,1)
    ss.append((v,z))
    if v>a:a=v;bb=z
   bs=bb;sc=ss
  except X:break
 if sc:
  bt=max(v for v,z in sc)
  cc=[(v,z) for v,z in sc if z[1] and v>=bt-20]
  if cc and((abs(bt)<=40 and nc>=20)or bt>120):return max(cc)[1]
 return bs
MP={'.':0,'b':1,'B':2,'w':3,'W':4}
w=os.environ['MAKEFUN_ENV_URL'][7:].split(':')
h=(w[0],int(w[1])if len(w)>1 else 80)
c=HTTPConnection(*h)
def ps(p,o):
 global c
 for _ in'abc':
  try:
   c.request('POST',p,json.dumps(o),{'Content-Type':'application/json'})
   r=c.getresponse()
   return json.loads(r.read())
  except Exception:
   c=HTTPConnection(*h)
 raise SystemExit
def main():
 g=ps('/game',{})
 while g.get('status')!='done':
  if g.get('status')=='your_move':
   lm=g.get('legal_moves') or []
   mv=lm[0]if len(lm)==1 else''
   if not mv:
    po=g['position']
    b=bytes(MP[x] for x in po[:32])
    s=1 if po[33]=='b' else -1
    z=rt(b,s,int(po[35:]))
    mv=''.join(NM[x] for x in z[0])
    if mv not in lm:mv=lm[0]
   g=ps('/move',{'game':g['game'],'move':mv})
  else:g=ps('/game',{})
main()
