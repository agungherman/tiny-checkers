import os,urllib.request as w,json
FL=0xAA55AA55AA55AA55
FA=0x0101010101010101
FH=FA<<7
MS={7:~FA,9:~FH,-7:~FH,-9:~FA}
def SH(b,d):
 return((b&MS[d])<<d if d>0 else(b&MS[d])>>-d)&FL
NB=[]
for s in range(64):
 L=[]
 for d in(7,9,-7,-9):
  m=s+d;l=s+2*d
  if 0<=m<64 and 0<=l<64 and abs((m&7)-(s&7))==1 and abs((l&7)-(s&7))==2:L.append((m,l))
 NB.append(L)
def ST2(m):
 p,c,_=m;n=c.bit_count()or 1;r=''
 for i in range(n+1):
  q=(p>>6*i)&63;r+=chr(97+(q&7))+str(q//8+1)
 return r
def G(B,t):
 o=t*2;e=2-o;om,ok,em,ek=B[o],B[o+1],B[e],B[e+1];E=em|ek;U=~(om|ok|E)&FL;cb=0
 ds=(7,9)if t==0 else(-7,-9)
 for d in ds:
  la=SH(SH(om,d)&E,d)&U;cb|=la>>2*d if d>0 else la<<-2*d
 for d in(7,9,-7,-9):
  la=SH(SH(ok,d)&E,d)&U;cb|=la>>2*d if d>0 else la<<-2*d
 mv=[]
 if cb:
  while cb:
   x=cb&-cb;s=x.bit_length()-1;cb^=x;J(B,t,s,s,0,1 if(ok>>s)&1 else 0,mv)
  return mv
 for d in ds:
  de=SH(om,d)&U
  while de:
   x=de&-de;l=x.bit_length()-1;de^=x;mv.append(((l-d)|(l<<6),0,1 if l>>3==7-7*t else 0))
 for d in(7,9,-7,-9):
  de=SH(ok,d)&U
  while de:
   x=de&-de;l=x.bit_length()-1;de^=x;mv.append(((l-d)|(l<<6),0,0))
 return mv
def J(B,t,s,pa,cp,k,mv):
 o=t*2;e=2-o;om,ok,em,ek=B[o],B[o+1],B[e],B[e+1];E=em|ek;U=~(om|ok|E)&FL;f=0
 for m,l in NB[s]:
  if(E>>m)&1 and(U>>l)&1 and(k or(t==0)==(l>s)):
   f=1;C=list(B)
   if(em>>m)&1:C[e]^=1<<m
   else:C[e+1]^=1<<m
   if k:C[o+1]^=(1<<s)|(1<<l)
   else:C[o]^=(1<<s)|(1<<l)
   q=pa|(l<<6*(cp.bit_count()+1));c=cp|(1<<m)
   if not k and l>>3==7-7*t:mv.append((q,c,1))
   else:J(C,t,l,q,c,k,mv)
 if not f and cp:mv.append((pa,cp,0))
def A(B,m,t):
 pa,cp,cr=m;o=t*2;e=2-o;C=list(B);f=pa&63;n=cp.bit_count()or 1;l=(pa>>6*n)&63
 C[e]&=~cp;C[e+1]&=~cp
 if(C[o+1]>>f)&1:C[o+1]^=(1<<f)|(1<<l)
 elif cr:C[o]^=1<<f;C[o+1]|=1<<l
 else:C[o]^=(1<<f)|(1<<l)
 return C
PM=[100+(s>>3)*7 for s in range(64)]
PK=(200,)*64
def VS(b,P,m):
 v=0
 while b:
  x=b&-b;v+=P[(x.bit_length()-1)^m];b^=x
 return v
def EV(B):
 return VS(B[0],PM,0)+VS(B[1],PK,0)-VS(B[2],PM,56)-VS(B[3],PK,0)
T={};N=[0]
def CK():
 N[0]+=1
 if N[0]>5000:raise StopIteration
def S(B,t,d,a,b,pl):
 CK();k=(B[0],B[1],B[2],B[3],t);e=T.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=b:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 mv=G(B,t)
 if not mv:return-9999+pl
 if d==0:return Q(B,t,a,b,pl)
 mv.sort(key=lambda m:(-m[1].bit_count(),-m[2]))
 if e and e[3] in mv:mv.remove(e[3]);mv.insert(0,e[3])
 a0=a;bv=-99999;bm=mv[0]
 for m in mv:
  v=-S(A(B,m,t),1-t,d-1,-b,-a,pl+1)
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=b:break
 if len(T)<100000:T[k]=(d,bv,1 if bv>=b else 2 if bv<=a0 else 0,bm)
 return bv
def Q(B,t,a,b,pl):
 CK();v=EV(B)if t==0 else-EV(B)
 if v>=b:return v
 if v>a:a=v
 if pl>=10:return a
 mv=[m for m in G(B,t)if m[1]];mv.sort(key=lambda m:-m[1].bit_count())
 for m in mv:
  v=-Q(A(B,m,t),1-t,-b,-a,pl+1)
  if v>=b:return v
  if v>a:a=v
 return a
def R(B,t,bn):
 mv=G(B,t)
 if len(mv)==1:return mv[0]
 mv=[m for m in mv if ST2(m)not in bn]or mv
 pc=sum(x.bit_count()for x in B);D=6+(pc<=16)+(pc<=10);best=mv[0]
 for d in range(1,D+1):
  N[0]=0;ib=None;bv=-99999;sc={}
  try:
   for m in mv:
    v=-S(A(B,m,t),1-t,d-1,-9999,9999,1);sc[m]=v
    if v>bv:bv=v;ib=m
  except StopIteration:break
  if ib is not None:best=ib;mv.sort(key=lambda m:-sc[m])
 return best
def P(p):
 B=[0,0,0,0];ds=[s for s in range(64)if(FL>>s)&1]
 for i,ch in enumerate(p[:32]):
  s=ds[i]
  if ch=='b':B[0]|=1<<s
  elif ch=='B':B[1]|=1<<s
  elif ch=='w':B[2]|=1<<s
  elif ch=='W':B[3]|=1<<s
 return B,0 if p[33]=='b' else 1
def main():
 u=os.environ['MAKEFUN_ENV_URL'];SN={}
 def post(p,d):
  r=w.Request(u+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'});return json.load(w.urlopen(r))
 while 1:
  g=post('/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':
   B,t=P(g['position']);k=g['position'][:34];bn=SN.get(k,[]);m=R(B,t,bn);s=ST2(m)
   if s not in g['legal_moves']:s=g['legal_moves'][0]
   SN.setdefault(k,[]).append(s);g=post('/move',{'game':g['game'],'move':s})
if __name__=='__main__':main()
