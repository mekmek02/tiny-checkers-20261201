import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
M=100000
R=[s//4 for s in range(32)]
F=[(s%4)*2+R[s]%2 for s in range(32)]
A=["abcdefgh"[F[x]]+str(R[x]+1)for x in range(32)]
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)];Y=((1,-1),(1,1),(-1,-1),(-1,1))
for q in range(32):
 for d in range(4):
  a,b=Y[d];r=R[q]+a;f=F[q]+b
  if 0<=r<8 and 0<=f<8:S[q][d]=r*4+f//2
  r+=a;f+=b
  if 0<=r<8 and 0<=f<8:J[q][d]=r*4+f//2
P=[];K=[]
for q in range(32):
 r=R[q];f=F[q]
 P.append((0,0,2,5,9,14,20,0)[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(2 if f in(0,7) else 0)+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0))
 K.append(3*(min(f,7-f)+min(r,7-r))-6)
z=12345;Z=[]
for _ in range(161):
 z=(z*1103515245+12345)&0xFFFFFFFFFFFFFFFF;Z.append(z)
N=18000
T={};H=[0]*2048
n=[0,0]
D2={"b":1,"B":2,"w":-1,"W":-2}
def G(b,q,p,s,cp,o,v,f):
 k=p==2 or p==-2;d=range(4)if k else(range(0,2)if s>0 else range(2,4));w=7 if s>0 else 0;a=False
 for t in d:
  l=J[q][t]
  if l<0 or b[l]:continue
  y=S[q][t];x=b[y]
  if not x or(x>0)==(s>0):continue
  a=True;b[y]=0;cp.append(y);v2=v+(300 if abs(x)==2 else 100)
  if not k and R[l]==w:o.append((f,l,tuple(cp),True,v2+200))
  else:G(b,l,p,s,cp,o,v2,f)
  cp.pop();b[y]=x
 if not a and cp:o.append((f,q,tuple(cp),False,v))
def V(b,s):
 c=[];o=[]
 for q in range(32):
  p=b[q]
  if p and(p>0)==(s>0):
   k=p==2 or p==-2;d=range(4)if k else(range(0,2)if s>0 else range(2,4));w=7 if s>0 else 0
   for t in d:
    y=S[q][t]
    if y>=0 and not b[y]:
     z=not k and R[y]==w;o.append((q,y,(),z,200 if z else 0))
   b[q]=0;G(b,q,p,s,[],c,0,q);b[q]=p
 return c if c else o
def W(b,s,q):
 e=m=t=0
 for i,p in enumerate(b):
  if p==1:e+=100+P[i];m+=100;t+=1
  elif p==2:e+=300+K[i];m+=300;t+=1
  elif p==-1:e-=100+P[31-i];m-=100;t+=1
  elif p==-2:e-=300+K[31-i];m-=300;t+=1
 v=e+m*(24-t)//96
 if v>=100:v-=q
 elif v<=-100:v+=q
 return v if s>0 else-v
def D(b,v,s,h):
 f,t,c,w,_=v;p=b[f];h^=Z[(p+2)*32+f];y=[]
 for z in c:
  x=b[z];y.append((z,x));b[z]=0;h^=Z[(x+2)*32+z]
 b[f]=0;x=(2 if s>0 else-2)if w else p;b[t]=x;h^=Z[(x+2)*32+t];h^=Z[160]
 return(f,t,y,p),h
def U(b,g):
 f,t,y,p=g;b[t]=0;b[f]=p
 for q,x in y:b[q]=x
def O(b,v,s,g):
 return sorted(v,key=lambda m:-100000 if m==g else-(m[4]+H[(0 if s>0 else 1024)+m[0]*32+m[1]]//16))
def C(b,s,d,a,y,pl,q,h):
 n[0]+=1
 if n[0]>N:n[1]=1;return 0
 if q>=40:return 0
 e=T.get(h)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=y:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 v=V(b,s)
 if not v:return-M+pl
 if d<=0 and not v[0][2]:return W(b,s,q)
 v=O(b,v,s,e[3]if e else None);B=-M;g=None;f=2;x=a
 for m in v:
  u,h2=D(b,m,s,h)
  z2=-C(b,-s,d-1,-y,-x,pl+1,0 if m[2] else q+1,h2)
  U(b,u)
  if n[1]:return 0
  if z2>B:B=z2;g=m
  if z2>x:x=z2;f=0
  if x>=y:
   f=1
   if not m[2]:H[(0 if s>0 else 1024)+m[0]*32+m[1]]+=d*d
   break
 if g:T[h]=(d,B,f,g)
 return B
def Q(b,s,q):
 v=V(b,s)
 if len(v)==1:return v[0]
 h=0
 for i,p in enumerate(b):
  if p:h^=Z[(p+2)*32+i]
 if s<0:h^=Z[160]
 n[0]=0;n[1]=0;B=v[0]
 for d in range(2,13):
  c=None;e=-M;x=-M
  for m in O(b,v,s,None):
   u,h2=D(b,m,s,h)
   z2=-C(b,-s,d-1,-M,-x,1,0 if m[2] else q+1,h2)
   U(b,u)
   if n[1]:break
   if z2>e:e=z2;c=m
   if z2>x:x=z2
  if n[1] or c is None:break
  B=c
 return B
def X(p,d):
 r=u.Request(E+p,data=json.dumps(d).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as y:return json.load(y)
 except Exception:return{"error":1}
while True:
 g=X("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  t=g["position"].split();b=[0]*32
  for i,ch in enumerate(t[0]):b[i]=D2.get(ch,0)
  s=1 if t[1]=="b" else-1
  if len(T)>200000:T.clear()
  m=Q(b,s,int(t[2]));p=[m[0]];c=m[0]
  for y in m[2]:c=J[c][S[c].index(y)];p.append(c)
  if p[-1]!=m[1]:p.append(m[1])
  v="".join(A[x]for x in p)
  if v not in g["legal_moves"]:v=g["legal_moves"][0]
  g=X("/move",{"game":g["game"],"move":v})
  if g.get("error"):
   g=X("/move",{"game":g["game"],"move":g["legal_moves"][0]})
   if g.get("error"):X("/resign",{"game":g["game"]});break
