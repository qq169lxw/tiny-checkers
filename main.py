import json,os,random,urllib.request as u,urllib.error as E
U=os.environ["MAKEFUN_ENV_URL"]
G=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;g=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  a=r+dr;b=f+df
  if 0<=a<8 and 0<=b<8:
   j=a*4+(b-a%2)//2;c=r+2*dr;d=f+2*df
   g.append((j,c*4+(d-c%2)//2 if 0<=c<8 and 0<=d<8 else -1,dr))
 G.append(g)
K=(0,4,6,2,4,8,6,2,4,8,10,6,8,12,10,6,6,10,12,8,6,10,8,4,2,6,8,4,2,6,4,0)
R=random.Random(1)
Z=[[R.getrandbits(64)for _ in range(5)]for __ in range(32)]
ZS=R.getrandbits(64)
TT={};KL={};H={};ND=0;BUD=26000
class CB(Exception):pass
def V(b,m):return sum((100,130)[abs(b[c])-1]for c in m[1])
def jmp(b,i,p,t,c,o):
 a=0
 for j,k,dr in G[i]:
  if k>=0 and b[j] and b[j]*p<0 and not b[k] and (p*p==4 or p*dr>0):
   a=1;n=b[:];n[i]=0;n[j]=0
   if p==1 and k>27 or p==-1 and k<4:o.append((t+(k,),c+(j,)))
   else:n[k]=p;jmp(n,k,p,t+(k,),c+(j,),o)
 if not a and len(t)>1:o.append((t,c))
def gen(b,s):
 o=[];q=[]
 for i,p in enumerate(b):
  if p*s>0:
   jmp(b,i,p,(i,),(),o)
   for j,k,dr in G[i]:
    if not b[j] and (p*p==4 or p*dr>0):q.append(((i,j),()))
 return o or q
def do(b,m,key):
 t,c=m;n=b[:];p=n[t[0]];k=key^Z[t[0]][p+2];n[t[0]]=0
 for x in c:k^=Z[x][n[x]+2];n[x]=0
 q=t[-1]
 if p==1 and q>27:p=2
 if p==-1 and q<4:p=-2
 n[q]=p;return n,k^Z[q][p+2]^ZS
def ev(b):
 s=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1
   if p==1:s+=100+i//4*5
   elif p==-1:s-=100+(7-i//4)*5
   elif p==2:s+=130+K[i]
   else:s-=130+K[31-i]
 return s*(100+max(0,24-n)*3)//100
def qs(b,s,a,be,nc,key,ht,pl):
 global ND;ND+=1
 if ND>BUD:raise CB
 if nc>=40 or key in GH or key in ht:return 0
 kk=(key,nc);e=TT.get(kk)
 if e and(e[2]==0 or e[2]==1 and e[1]>=be):return e[1]
 st=ev(b)*s
 if st>=be:return st
 a=max(a,st)
 al=gen(b,s)
 if not al:return -10000+pl
 cp=[m for m in al if m[1]]
 if not cp:return st
 cp.sort(key=lambda m:-V(b,m))
 for m in cp:
  nb,nk=do(b,m,key)
  v=-qs(nb,-s,-be,-a,0,nk,ht+(key,),pl+1)
  if v>a:a=v
  if a>=be:break
 TT[kk]=(-1,a,0 if a>st else 1,None)
 return a
def srch(b,s,d,a,be,nc,key,ht,pl):
 global ND;ND+=1
 if ND>BUD:raise CB
 if nc>=40 or key in GH or key in ht:return 0
 kk=(key,nc);e=TT.get(kk)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 mv=gen(b,s)
 if not mv:return -10000+pl
 if d<=0:return qs(b,s,a,be,nc,key,ht,pl)
 tm=e[3] if e else None
 mv.sort(key=lambda m:9999 if m==tm else 500 if KL.get(pl)==m else V(b,m)*10+H.get(m,0) if m[1] else H.get(m,0),reverse=True)
 ao=a;bst=-10**9;bm=mv[0]
 for m in mv:
  nb,nk=do(b,m,key)
  v=-srch(nb,-s,d-1,-be,-a,0 if m[1] else nc+1,nk,ht+(key,),pl+1)
  if v>bst:bst=v;bm=m
  if bst>a:a=bst
  if a>=be:
   if not m[1]:KL[pl]=m;H[m]=H.get(m,0)+d*d
   break
 TT[kk]=(d,bst,1 if bst>=be else 0 if bst>ao else 2,bm)
 return bst
def choose(b,s,nc,key):
 mv=gen(b,s)
 if len(mv)<2:return mv[0]
 global ND;ND=0
 mv.sort(key=lambda m:-V(b,m))
 bst=mv[0];d=1
 while d<13:
  try:
   sc=[]
   for m in mv:
    nb,nk=do(b,m,key)
    sc.append((-srch(nb,-s,d-1,-10**9,10**9,0 if m[1] else nc+1,nk,(key,),1),m))
   sc.sort(key=lambda x:-x[0]);bst=sc[0][1];mv=[m for _,m in sc]
  except CB:break
  d+=1
 return bst
def parse(p):
 f=p.split();b=[0]*32
 for i,ch in enumerate(f[0]):b[i]=(0,1,2,-1,-2)[".bBwW".index(ch)]
 return b,1 if f[1]=="b" else -1,int(f[2])
def post(p,bo):
 r=u.Request(U+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except E.HTTPError as ex:raise SystemExit(f"{p}: HTTP {ex.code}")
GH=set()
def ms(m):return "".join("abcdefgh"[(i%4)*2+(i//4)%2]+str(i//4+1)for i in m[0])
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  GH=set();TT={};KL={};H={}
  while g["status"]=="your_move":
   b,s,nc=parse(g["position"]);key=0
   for i,p in enumerate(b):
    if p:key^=Z[i][p+2]
   if s<0:key^=ZS
   GH.add(key)
   g=post("/move",{"game":g["game"],"move":ms(choose(b,s,nc,key))})
  print(g['game'],g['outcome'],g['plies'])
 print("done:",g['wins'],g['draws'],g['losses'])
