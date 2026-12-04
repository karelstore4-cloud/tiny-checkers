import json,os,urllib.request as U
E=os.environ['MAKEFUN_ENV_URL']
ST=[-1]*128;JP=[-1]*128;PM=[];PK=[]
for q in range(32):
 r=q//4;f=2*(q%4)+(r&1);v=(0,0,2,4,7,11,16,0)[r]-(f in(0,7))
 if 2<=r<=5 and 2<=f<=5:v+=3
 if r==0:v+=8 if f in(2,6)else 4 if f==4 else 0
 PM+=[v];PK+=[3*min(f,7-f,r,7-r)-6]
 for d,(x,y)in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  a,b=r+x,f+y
  if 0<=a<8 and 0<=b<8:
   ST[4*q+d]=4*a+b//2;a+=x;b+=y
   if 0<=a<8 and 0<=b<8:JP[4*q+d]=4*a+b//2
ND=[0];CAPN=0;TT={}
class X(Exception):pass
def bt(m):
 while m:yield(m&-m).bit_length()-1;m&=m-1
def cp(fr,q,kg,lo,hi,occ,th,tk,cr,out):
 n=len(out)
 for d in range(lo,hi+1):
  ld=JP[4*q+d]
  if ld<0 or occ>>ld&1:continue
  md=ST[4*q+d]
  if not th>>md&1:continue
  t=tk|1<<md
  if not kg and cr>>ld&1:out+=[(fr,ld,t,1)]
  else:cp(fr,ld,kg,lo,hi,occ&~(1<<md),th&~(1<<md),t,cr,out)
 if tk and len(out)==n:out+=[(fr,q,tk,0)]
def gn(us,th,kg,sd):
 occ=us|th;cr=(0xF0000000,15)[sd];lo=2*sd;out=[]
 for q in bt(us):
  k=kg>>q&1;cp(q,q,k,0 if k else lo,3 if k else lo+1,occ&~(1<<q),th,0,cr,out)
 if out:return list({m[:3]:m for m in out}.values())
 for q in bt(us):
  k=kg>>q&1
  for d in range(0 if k else lo,4 if k else lo+2):
   t=ST[4*q+d]
   if t>=0 and not occ>>t&1:out+=[(q,t,0,0 if k else cr>>t&1)]
 return out
def ap(b,w,kg,sd,mv):
 fr,to,cx,cr=mv;us,th=(b,w)if sd==0 else(w,b);nk=kg&~cx
 if kg>>fr&1:nk=nk&~(1<<fr)|1<<to
 elif cr:nk|=1<<to
 x=us&~(1<<fr)|1<<to;y=th&~cx
 return(x,y,nk)if sd==0 else(y,x,nk)
def ev(b,w,kg):
 mat=0;pos=0
 for s,sgn in((b,1),(w,-1)):
  for q in bt(s):
   if kg>>q&1:mat+=170*sgn;pos+=sgn*(PK[q]if sgn>0 else PK[31-q])
   else:mat+=100*sgn;pos+=sgn*(PM[q]if sgn>0 else PM[31-q])
 return mat+pos+mat*(24-(b|w).bit_count())//96
def qs(b,w,kg,sd,al,be,qt,ex):
 ND[0]+=1
 if ND[0]>CAPN:raise X
 if qt>=40:return 0
 us,th=(b,w)if sd==0 else(w,b);mv=gn(us,th,kg,sd)
 if not mv:return-100000
 st=ev(b,w,kg)*(1-2*sd)
 if not mv[0][2]or ex<=0:return st
 if st>=be:return st
 if st>al:al=st
 for z in mv:
  nb,nw,nk=ap(b,w,kg,sd,z);v=-qs(nb,nw,nk,1-sd,-be,-al,0,ex-1)
  if v>al:
   al=v
   if al>=be:break
 return al
def ab(b,w,kg,sd,dep,al,be,qt):
 ND[0]+=1
 if ND[0]>CAPN:raise X
 if qt>=40:return 0
 if dep<=0:return qs(b,w,kg,sd,al,be,qt,6)
 key=(b,w,kg,sd);ent=TT.get(key);bm=None
 if ent and ent[0]>=dep:
  val,fl,bm=ent[1:]
  if fl==0:return val
  if fl==1:al=max(al,val)
  else:be=min(be,val)
  if al>=be:return val
 us,th=(b,w)if sd==0 else(w,b);mv=gn(us,th,kg,sd)
 if not mv:return-100000
 if bm in mv:mv.remove(bm);mv.insert(0,bm)
 elif mv[0][2]:mv.sort(key=lambda m:-((m[2]&kg).bit_count()*3+(m[2]).bit_count()))
 best=-1e9;bmv=mv[0];a0=al
 for z in mv:
  nb,nw,nk=ap(b,w,kg,sd,z);v=-ab(nb,nw,nk,1-sd,dep-1,-be,-al,0 if z[2]else qt+1)
  if v>best:best=v;bmv=z
  if v>al:al=v
  if al>=be:break
 TT[key]=(dep,best,2 if best<=a0 else 1 if best>=be else 0,bmv)
 return best
def dc(s,sd):
 ix=[]
 for i in range(0,len(s),2):
  r=int(s[i+1])-1;ix+=[4*r+(ord(s[i])-97-(r&1))//2]
 cx=0
 for a,c in zip(ix,ix[1:]):
  if abs(a//4-c//4)==2:
   for d in range(4):
    if JP[4*a+d]==c:cx|=1<<ST[4*a+d]
 return ix[0],ix[-1],cx,int(sd==0 and ix[-1]>=28 or sd==1 and ix[-1]<4)
def pk(pos,legal):
 global CAPN
 pt=pos.split();sd=0 if pt[1]=='b'else 1;qt=int(pt[2]);b=w=kg=0
 for i,ch in enumerate(pt[0]):
  if ch in'bB':b|=1<<i
  if ch in'wW':w|=1<<i
  if ch in'BW':kg|=1<<i
 mv=[(s,dc(s,sd))for s in legal]
 if len(mv)==1:return mv[0][0]
 pc=(b|w).bit_count();CAPN=(4000,10000,25000)[(pc<=10)+(pc<=6)];TT.clear();best=mv[0][0]
 for dep in(*range(2,11),12,14):
  ND[0]=0
  try:
   cv=al=-1e9
   for s,m in mv:
    nb,nw,nk=ap(b,w,kg,sd,m);v=-ab(nb,nw,nk,1-sd,dep-1,-1e9,-al,0 if m[2]else qt+1)
    if v>cv:cv=v;cur=s
    if v>al:al=v
   best=cur
  except X:break
 return best
def cl(pth,body):
 rq=U.Request(E+pth,data=json.dumps(body).encode(),headers={'content-type':'application/json'})
 with U.urlopen(rq)as rs:return json.load(rs)
while True:
 g=cl('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':g=cl('/move',{'game':g['game'],'move':pk(g['position'],g['legal_moves'])})
