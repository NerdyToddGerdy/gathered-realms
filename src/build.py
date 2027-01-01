import math, random, heapq, json
import data1, data2, data3, data4, data5, greenwold as gw, files, campaigns
D=36
up=lambda pts:[(a,b+D) for a,b in pts]
random.seed(11)
W,H=128,98
R3=math.sqrt(3)
def ctr(c,r): return (R3*(c+0.5*(r&1)), 1.5*r)
def nb(c,r):
    o=((1,0),(0,-1),(-1,-1),(-1,0),(-1,1),(0,1)) if not r&1 else ((1,0),(1,-1),(0,-1),(-1,0),(0,1),(1,1))
    return [(c+a,r+b) for a,b in o if 0<=c+a<W and 0<=r+b<H]
def cube(c,r):
    x=c-(r-(r&1))//2; return x,r,-x-r
def dist(a,b):
    A,B=cube(*a),cube(*b); return max(abs(A[i]-B[i]) for i in range(3))
# value noise
_g={}
def g(i,j,s):
    k=(i,j,s)
    if k not in _g: _g[k]=random.random()
    return _g[k]
def noise(x,y,s):
    i,j=math.floor(x),math.floor(y);u,v=x-i,y-j;u=u*u*(3-2*u);v=v*v*(3-2*v)
    return (g(i,j,s)*(1-u)+g(i+1,j,s)*u)*(1-v)+(g(i,j+1,s)*(1-u)+g(i+1,j+1,s)*u)*v
def fb(x,y,s,f): return .6*noise(x*f,y*f,s)+.3*noise(x*f*2.1,y*f*2.1,s+50)+.1*noise(x*f*4.3,y*f*4.3,s+90)
def inside(p,poly):
    x,y=p;ins=False;j=len(poly)-1
    for i in range(len(poly)):
        a,b=poly[i],poly[j]
        if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]: ins=not ins
        j=i
    return ins
def dseg(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];L=dx*dx+dy*dy or 1
    t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/L));return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
def dpoly(p,l): return min(dseg(p,l[i],l[i+1]) for i in range(len(l)-1))
MAIN=[(2,10),(4,5),(9,3),(13,1.5),(16,3),(18,7),(19.5,11),(23,14),(27,13),(28,10),(31,7.5),(35,6),(42,5),(48,7),(53,12),(54,20),(53,26),(54,31),(54,36),(55,40),(52,44),(47,45),(43,46),(40,48),(37,51),(34,55),(28,55),(25,53),(21,51),(19,47),(14,49),(10,48),(6,46),(4,41),(3.5,36),(4,31),(3,26),(3,20),(2,15)]
ISLE=[(44,52),(47,49.5),(53,50.5),(55.5,55),(52.5,60),(46.5,60),(43,57)]
MIST=[(3,54),(8,52.5),(13,54.5),(14.5,58),(11,60.5),(4,60)]
MAIN=up(MAIN);ISLE=up(ISLE);MIST=up(MIST)
N=data3.N
nl=lambda *p:[N(*x) for x in p]
NSEA=nl((1275,45),(1245,110),(1330,170),(1420,260),(1360,345),(1310,335),(1160,330),(1000,260),(930,210),(780,235),(700,330),(620,362),(585,330),(580,220),(510,155),(400,155),(290,220),(190,320),(110,395),(160,400),(300,375),(440,365),(510,395),(545,455),(520,478),(420,478),(330,470),(300,490),(320,530),(420,590),(520,590),(600,570),(640,600),(630,660),(580,700),(430,730),(360,750),(325,820),(400,850),(470,840),(530,920),(590,1000),(620,1045),(650,1045),(640,950),(655,870),(690,740),(765,620),(800,660),(870,740),(920,800),(940,890),(1000,935),(1060,920),(1130,840),(1140,740),(1230,690),(1300,640),(1360,600),(1350,650),(1390,780),(1440,850),(1530,960),(1600,1040),(1660,1065),(2200,1065),(2200,-300),(1310,-300))
NLAND=[(1.5,1),(20,.5),(36,1),(41,3),(60,3),(52,29),(49.5,33.5),(46,35.8),(38,37.3),(28,37),(21,36.5),(17.5,38),(17,44),(2,46),(1.5,30)]
JOMS=nl((870,370),(945,370),(945,445),(875,445))
EAST=[(66,40),(65,48),(64,55),(65,64),(63,70),(66,78),(74,85),(86,89),(95,88),(101,80),(103,70),(104.4,62),(105,55),(105.5,50),(108,48),(111,51),(112,58),(111,66),(110,76),(113,84),(120,80),(125,70),(126.3,58),(125,44),(122,32),(114,22),(104,15),(94,12),(83,12),(74,17),(68,28)]
ter={}
for r in range(H):
    for c in range(W):
        p=(c+0.5*(r&1),r); q=(p[0]+(fb(*p,1,.33)-.5)*4.2, p[1]+(fb(*p,2,.33)-.5)*4.2)
        q2=(p[0]+(fb(*p,1,.33)-.5)*1.6, p[1]+(fb(*p,2,.33)-.5)*1.6)
        land=any(inside(q,x) for x in (MAIN,ISLE,MIST,EAST)) or (inside(q2,NLAND) and not inside(q2,NSEA)) or inside(q2,JOMS)
        if c in(0,W-1) or r in(0,H-1): land=False
        ter[c,r]='p' if land else '~'
# drop specks
for k in list(ter):
    n=[ter[x] for x in nb(*k)]
    if ter[k]=='p' and n.count('p')<=1: ter[k]='~'
    if ter[k]=='~' and n.count('~')==0: ter[k]='p'
RID=[([(25,16),(27,20),(28,24),(27,28),(25,33)],1.5),([(30,9),(35,8.5),(41,8),(45,9)],1.2),([(5,9),(8,11),(10,14)],1.2),([(45,12),(45.5,17),(47,21),(50,22)],1.4),([(52.5,14),(53,19),(52.5,23)],1.0),([(7,34),(8.5,38),(7.5,42)],1.3),([(45,40),(48,41)],1.0),([(37,25),(38,27)],.9),([(47,54),(50,56),(49,58)],1.2)]
RID=[(up(l),w) for l,w in RID]
DES=[(40.5,35),(45,34.8),(50,35),(55,33.5),(57,38),(54,43),(48,45),(43,43.5),(39.5,40)]
JUN=[(25,48),(29,46.5),(33,46),(36,48.5),(36,54),(33,56),(27,56),(24,53)]
FOR=[[(12,21),(18,18),(23,21),(23,30),(20,33),(16,31),(12,29),(11,24)],[(34,23),(38,20),(39.5,25),(36,28),(33,27)],[(44,29.5),(50,29),(51,33),(46,35.5),(42,33)],[(13,40),(18,39),(19,44),(14,45)],[(32,12),(36,13),(36,16),(33,14)]]
SWP=[((11,37),2.0),((14,17),1.6),((5,12.5),1.5),((12,6),1.4),((22,49),2.3),((30,43),1.9),((25,51),2.0)]
LAKE=[(49.5,14.5),(49.3,16),(49.8,17.5),(49.4,18.7)]
DES=up(DES);JUN=up(JUN);FOR=[up(x) for x in FOR];SWP=[((a,b+D),w) for (a,b),w in SWP];LAKE=up(LAKE)
RID+=[(nl((70,480),(150,300),(300,170),(420,120),(520,130),(640,190),(760,205),(930,170)),.9),(nl((620,200),(650,320)),.7),(nl((60,420),(200,420),(350,410),(480,430)),.7),(nl((130,700),(280,560),(300,680),(420,660),(560,630),(600,600)),1.1),(nl((1130,95),(1200,190),(1330,240)),.7),(nl((960,190),(1100,280),(1280,310)),.7),(nl((690,960),(770,1040),(840,1150)),.8),(nl((1150,870),(1200,1000),(1130,1120),(1090,1230)),1.0),(nl((1200,980),(1390,960)),.7),
 ([(80,14),(79,26),(80,38),(82,47),(81.5,58),(82,68),(84,80)],1.5),([(95,18),(94,34),(94.5,48),(94,60),(95,70)],.9),([(117,66),(119,72),(117,79)],1.1),([(112,28),(118,38)],1.0)]
FOR+=[nl((710,680),(900,790),(960,900),(840,1010),(690,930),(660,860)),nl((290,880),(450,880),(600,1060),(700,1230),(500,1230),(380,1050)),nl((1200,780),(1280,720),(1270,900),(1200,960)),nl((60,740),(280,790),(270,840),(60,800)),nl((1200,190),(1370,250),(1300,260)),[(66,72),(80,71),(82,85),(72,84),(65,77)],[(66,43),(73,42),(73,48),(66,49)],[(96,22),(103,22),(102,31),(95,30)],[(112,42),(121,44),(121,53),(113,52)]]
LAKES=[([(86,53),(87,58),(87.4,63)],2.6),([(102.5,42.5),(103.5,43.5)],1.3),(nl((1380,1195),(1510,1200)),.9)]
SALT=[(97.6,56),(100,52.5),(103.4,53),(103.6,60),(102,66),(98,65)]
def climate(t,q,n):
    c,r=q
    if c<58 and r<36:
        if r<5+3*(n-.5): return 'n'
        if r<8.5+(n-.5)*6 and c<30: return 't' if n<.52 else ('f' if n>.62 else 'n')
        if n>.6: return 'f'
    return t
for (c,r),t in list(ter.items()):
    if t=='~': continue
    p=(c+0.5*(r&1),r); q=(p[0]+(fb(*p,5,.4)-.5)*3,p[1]+(fb(*p,6,.4)-.5)*3); n=fb(*p,7,.35)
    t='p'
    if n>.60: t='f'
    if n<.33: t='h'
    if 28<c<44 and 11+D<r<19+D: t='g' if n>.36 else 'h'
    if any(inside(q,x) for x in FOR): t='f'
    if inside(q,JUN) or inside(q,ISLE) or (r>48+D and 42<c<59) or (84<c<108 and r>71 and n>.4): t='j'
    if inside(q,DES): t='e'
    if math.hypot(q[0]-36.5,q[1]-31-D)<2.3 or math.hypot(q[0]-122.5,q[1]-57)<3.2: t='k'
    t=climate(t,q,n)
    if inside(q,SALT): t='a'
    if any(math.hypot(q[0]-s[0][0],q[1]-s[0][1])<s[1] for s in SWP): t='w'
    d=min(dpoly(q,l)/w for l,w in RID)
    if d<1: t='m'
    elif d<1.75 and t in 'pfgtn': t='h'
    if dpoly(q,LAKE)<.95 or any(dpoly(q,l)<w for l,w in LAKES): t='l'
    ter[c,r]=t
for k in [(6,54+D),(7,54+D),(6,55+D),(52,23+D),(52,24+D)]: ter[k]='l'           # Lake of Secret Dreams
sea=lambda k: ter[k]=='~'
coast=lambda k: not sea(k) and ter[k]!='l' and any(sea(x) for x in nb(*k))
sites=[]
for a in data1.T: sites.append(dict(a,kind='city' if a['pop']>=5000 else 'town',settle=True,book='FT'))
for a in data2.S: sites.append(dict(a))
for a in sites: a['r']+=D
MOVE={'halfstead':N(770,618),'silvermeade':N(835,705),'tor':N(770,900),'breach':(27,2.5),'oldones':N(640,205),'blackship':(33,40)}
for a in sites:
    if a['id'] in MOVE: a['c'],a['r']=MOVE[a['id']]
for a in data3.S: sites.append(dict(a))
place={}
def ok(k,s):
    t=s['terr']
    if t=='lakeisle':
        if ter[k]!='l': return False
    elif t in('sea','islet'):
        if not sea(k) or any(not sea(x) for x in nb(*k)): return False
        if k[0]<1 or k[0]>W-2 or k[1]<1 or k[1]>H-2: return False
    elif sea(k) or ter[k]=='l' or (ter[k]=='a')!=(t=='salt'): return False
    if t=='coast' and not coast(k): return False
    if t!='coast' and t not in('sea','islet') and coast(k) and s['settle']: return False
    if t=='lake' and not any(ter[x]=='l' for x in nb(*k)): return False
    for o,q in place.items():
        d=dist(k,q); m=4 if (s['settle'] and byid[o]['settle']) else 2
        if d<m: return False
    return True
byid={s['id']:s for s in sites}
rank={'coast':0,'lake':0,'islet':1,'sea':2}
for s in sorted(sites,key=lambda s:(not s.get('road'),s['c'] if s.get('road') else 0,not s['settle'],rank.get(s['terr'],3),-s.get('pop',0))):
    best=None
    for k in ter:
        d=math.hypot(k[0]+.5*(k[1]&1)-s['c'],(k[1]-s['r'])*.87)
        if d>9 or (best and d+.0>best[0]+1): continue
        if ok(k,s):
            v=d+ (0 if ter[k]==STAMP0.get(s['terr']) else .35) if False else d+random.random()*.3
            if not best or v<best[0]: best=(v,k)
    if not best: raise SystemExit('cannot place '+s['id'])
    place[s['id']]=best[1]
    if best[0]>3: print('moved',s['id'],round(best[0],1),(s['c'],s['r']),'->',best[1])
ST=dict(plain=None,hill='h',mtn='m',forest='f',darkwood='d',swamp='w',desert='e',jungle='j',snow='n',waste='k',volcano='v',islet='p',lakewood='f',river='p',lakeisle='p',salt='a',tundra='t')
def stamp(L):
    for s in L:
        k=place[s['id']];t=s['terr']
        if t=='plain' and ter[k] in 'mhfwj': ter[k]='p'
        if ST.get(t): ter[k]=ST[t]
        if t in('forest','swamp','darkwood','jungle'):
            for x in nb(*k):
                if ter[x] in 'pgth' and x not in place.values() and random.random()<.6: ter[x]=ST[t]
        if t=='lakewood':
            free=[x for x in nb(*k) if x not in place.values() and ter[x]!='~']
            for x in free[:2]: ter[x]='l'
        if t=='coast' and ter[k] in 'm': ter[k]='h'
stamp(sites)
# rivers
def path(a,goal,cost,h=None):
    D={a:0};prev={};q=[(0,a)]
    while q:
        d,k=heapq.heappop(q)
        if d>D[k]: continue
        if goal(k):
            o=[k]
            while k in prev:k=prev[k];o.append(k)
            return o[::-1]
        for x in nb(*k):
            w=cost(k,x)
            if w is None: continue
            if d+w<D.get(x,1e9): D[x]=d+w;prev[x]=k;heapq.heappush(q,(d+w,x))
rivers=[];rset=set()
def river(src,to):
    src=min((k for k in ter if ter[k]!='~'),key=lambda k:dist(k,src))
    cost=lambda a,b: (1+ (3 if ter[b] in 'mv' else 1.4 if ter[b]=='h' else 0)+g(b[0],b[1],777)*2.2)*(0.45 if b in rset else 1)
    p=path(src,(lambda k:ter[k]=='~' or k in rset) if to is None else (lambda k:k==to),cost)
    for x in p: rset.add(x)
    rivers.append(p);
P=lambda i:place[i]
def rv(src,*via):
    pts=[src]+list(via)
    for a,b in zip(pts,pts[1:]): river(a,b)
    river(pts[-1],None) if False else None
def chain(src,vias,end):
    src=tuple(map(round,src));end=tuple(map(round,end))
    """river passing through given hexes down to the sea near `end`"""
    allp=[];cur=min((k for k in ter if ter[k]!='~'),key=lambda k:dist(k,src))
    cost=lambda a,b: 1+(3 if ter[b] in 'mv' else 1.2 if ter[b]=='h' else 0)+g(b[0],b[1],777)*2
    for v in vias: allp+=path(cur,lambda k:k==v,cost)[:-1];cur=v
    p=None;R=4
    while not p:
        p=path(cur,lambda k:ter[k]=='~' and dist(k,end)<=R,lambda a,b:None if ter[a]=='~' else cost(a,b));R+=3
    allp+=p
    rivers.append(allp); rset.update(allp)
chain((28,58),[P('roughrun'),P('garendon'),P('midnighttree')],(20,49)) if False else None
chain((27,57),[P('roughrun'),P('overstone')],(27,48))
chain((26,66),[P('charwelton'),P('riversend')],(18,84))
chain((29,63),[P('imber'),P('camp') if False else (36,28)],(37,88)) if False else None
chain((36,62),[P('imber')],(38,85)) if False else None
chain((24,69),[P('meering'),P('wandon'),P('orlanoko')],(23,90))
chain((32,63),[P('stormsworth'),P('rycote'),P('kelmarsh')],(39,85))
chain((47,56),[P('macandire'),P('mistwood'),P('starland')],(56,67))
chain((9,50),[P('freake')],(1,54))
chain((14,56),[P('greathunt'),P('greensanctum'),P('fleet')],(2,69))
chain((29,81),[P('bukofa')],(38,89))
chain((45,54),[P('palace'),P('harrowfar')],(28,44)) if False else None
chain(N(840,1150),[],N(1010,900));chain(N(1290,920),[P('oslon')],N(1370,570));chain(N(960,60),[P('nieuberg'),P('threerivers'),P('voss')],N(1450,280));chain(N(60,820),[],N(340,800));chain(N(700,1230),[P('dnipirstead')],N(620,950))
chain((79,30),[P('farringdon')],(66,40));chain((80,64),[P('quickswood')],(62,72));chain((94,64),[P('kr4'),P('kr1')],(95,92));chain((118,60),[],(110,70))
rivers.append(path((6,91),lambda k:ter[k]=='~',lambda a,b:.1 if b==P('riversmeet') else 1.5+ (3 if P('riversmeet') not in(a,b) and False else 0)) )
rivers[-1]=path((6,91),lambda k:k==P('riversmeet'),lambda a,b:1)[:-1]+path(P('riversmeet'),lambda k:ter[k]=='~',lambda a,b:1+g(b[0],b[1],5)*2)
# roads: minimum spanning tree plus shortcuts
cst={'a':1.5,'p':1,'g':1,'t':1.3,'h':1.7,'f':1.7,'d':3,'j':2.4,'w':3.2,'e':1.6,'k':1.4,'n':2,'m':4.5,'v':9}
def rc(a,b):
    if ter[b] in '~l': return None
    return cst[ter[b]]*(.55 if b in roadset else 1)
roadset=set();roads=[]
SET=[s['id'] for s in sites if s['settle'] and s['terr']!='islet']
E=[]
for i,a in enumerate(SET):
    for b in SET[i+1:]:
        d=dist(P(a),P(b))
        if d<15: E.append((d,a,b))
E.sort();par={a:a for a in SET}
def fd(x):
    while par[x]!=x:x=par[x]
    return x
deg={a:0 for a in SET}
def addroad(a,b,lim):
    p=path(P(a),lambda k:k==P(b),rc)
    if p and len(p)<=lim: roads.append(p);roadset.update(p);deg[a]+=1;deg[b]+=1;return True
for d,a,b in E:
    if fd(a)!=fd(b) and addroad(a,b,d*2+4): par[fd(a)]=fd(b)
comps={fd(a) for a in SET};print('road networks',len(comps),[[a for a in SET if fd(a)==c][:3] for c in comps])
for d,a,b in E:
    if d<=7 and deg[a]<3 and deg[b]<3 and not any(P(a) in p and P(b) in p for p in roads): addroad(a,b,d+3)
# the King's Road itself, straight through lake and sea
king=[];KR=[s['id'] for s in sorted((s for s in sites if s.get('road')),key=lambda s:s['c'])]
occ=set(place.values())
for a,b in zip(KR,KR[1:]):
    p=path(P(a),lambda k:k==P(b),lambda x,y:1+.01*g(y[0],y[1],3)+(9 if y in occ and y!=P(b) else 0)); king+=p if not king else p[1:]
KS=set(zip(king,king[1:]))
# ---------------- the west ----------------
# Everything above lays out the older, eastern map in its own coordinates, exactly as it was.
# From here on the map is OFF columns wider: shift what exists, then add the west (data4).
OFF=data4.OFF;OLD=[s['id'] for s in sites];OW=W;W+=OFF
G,I=data4.G,data4.I
sh=lambda k:(k[0]+OFF,k[1])
ter={**{(c,r):'~' for r in range(H) for c in range(W)},**{sh(k):t for k,t in ter.items()}}
place={i:sh(k) for i,k in place.items()}
place['drownedisle']=(197,56)          # fifty miles off Elvesport: two hexes. Set here so the older map's layout doesn't shift
rivers=[[sh(k) for k in p] for p in rivers];rset={sh(k) for k in rset}
roads=[[sh(k) for k in p] for p in roads];roadset={sh(k) for k in roadset}
king=[sh(k) for k in king];KS={(sh(a),sh(b)) for a,b in KS}
random.seed(23);_g.clear()
gl=lambda *p:[G(*x) for x in p]
GREEN=gl(*gw.COAST)
ISL=[(I(*p),w,t) for p,w,t in gw.ISLANDS]+[(G(*p),w,None) for p,w in gw.BAY]+gw.COASTAL
RIDW=[(gl(*l),w) for l,w in gw.HIGH]+[([(103,74),(108,76),(113,76.5)],1.1),([(100,86),(102,89)],1.0)]
FORW=[gl(*l) for l in gw.WOODS]+[[(109,89),(117,88),(117,95),(109,95)],[(115,72),(121,72),(121,81),(116,80)]]
DESW=[gl((1840,1150),(2110,1130),(2120,1450),(1960,1460),(1830,1340)),[(101,81),(109,86),(111,91),(104,91),(100,85)]]
SWPW=[(G(1140,1370),4.6),(G(1060,1440),3.4),(G(1210,1420),3.6),(G(1070,1310),2.6),(G(1220,1290),2.4)]
LAKW=[([G(1040,1030),G(1065,1030)],.9),([G(1385,635),G(1435,635)],1.6),([(106.5,83),(107.5,85)],1.2)]
def west(k):
    c,r=k;p=(c+.5*(r&1),r);w=lambda s,a:(p[0]+(fb(*p,s,.33)-.5)*a,p[1]+(fb(*p,s+1,.33)-.5)*a)
    if c<1 or r<1 or r>H-2: return '~',None
    q=w(1,1.2)
    for o,rad,t in ISL:
        if math.hypot(q[0]-o[0],(q[1]-o[1])*.87)<rad: return 'i',t
    return ('g',None) if inside(w(1,.5),GREEN) else ('~',None)
new={}
for k in ter:
    if k[0]<OFF+4 and ter[k]=='~':
        a,t=west(k)
        if a!='~': new[k]=(a,t)
for k in list(new):                                  # drop specks
    if not any(x in new or ter[x]!='~' for x in nb(*k)): del new[k]
for k,(a,t) in new.items():
    p=(k[0]+.5*(k[1]&1),k[1]);q=(p[0]+(fb(*p,5,.4)-.5)*3,p[1]+(fb(*p,6,.4)-.5)*3);n=fb(*p,7,.35);X,Y=(q[0]-66)*22.26+690,(q[1]-6)*19.28+100
    if t: ter[k]=t if n<.62 or t in 'nk' else 'h' if t!='h' else 'p';continue
    z='f' if n>.6 else 'h' if n<.34 else 'p'
    if a=='g':
        if Y>1180 and Y<1540 and X<1850 and not(X<1085 and Y<1312): z='h' if n<.45 else 'g' if n<.62 else 'e'        # the Barrens
        if any(inside((p[0]+(q[0]-p[0])*.35,p[1]+(q[1]-p[1])*.35),x) for x in FORW): z='h' if X>1800 and n<.36 else 'f'
        if any(inside(q,x) for x in DESW): z='e'
        if Y<130+(n-.5)*160: z='n'
        elif Y<230 and n>.45: z='f'
        if math.hypot(X-1610,Y-1470)<95: z='k'
        if any(math.hypot(q[0]-c[0],q[1]-c[1])<w for c,w in SWPW): z='w'
        d=min(dpoly((p[0]+(q[0]-p[0])*.5,p[1]+(q[1]-p[1])*.5),l)/w for l,w in RIDW)
        if d<1: z='m'
        elif d<1.8 and z in 'pfge': z='h'
        if any(dpoly(p,l)<w for l,w in LAKW): z='l'
    ter[k]=z
# the seam: fill the water between the two halves so they are one continent, down to a shared south coast.
# It has its own noise, so changing it doesn't alter the terrain on either side.
SEAM=[(120,.6),(139,.6),(140,24),(140,47),(139.5,79),(138.5,82),(134,86.5),(129.5,90),(126.5,94),(122,94)]
keep=random.getstate(),dict(_g);random.seed(29);_g.clear()
for k in sorted(k for k in ter if ter[k]=='~'):
    c,r=k;x=c+.5*(r&1)
    if not 0<r<H-1 or not inside((x+(fb(x,r,1,.33)-.5)*1.5,r+(fb(x,r,2,.33)-.5)*1.5),SEAM): continue
    n=fb(x,r,7,.35);d=dpoly((x,r+(fb(x,r,6,.4)-.5)*3),[(122,9),(129,10),(134,8.5),(140,11)])
    z='f' if n>.58 else 'h' if n<.36 else 'p'
    if r<5+(n-.5)*5: z='n'
    elif d<1.1: z='m'
    elif d<2: z='h'
    elif 59<r<80 and x<130.5+(fb(x,r,8,.3)-.5)*9: z='e'
    ter[k]=z
_g.clear();random.setstate(keep[0]);_g.update(keep[1])
# places whose stories need the sea move from the filled channel to the new south coast; their roads are redrawn
gone={place.pop(i) for i in data4.SHORE}
for i,k in data4.SHORE.items(): byid[i]['c'],byid[i]['r']=k
roads=[p for p in roads if p[0] not in gone and p[-1] not in gone];roadset={k for p in roads for k in p}
WEST=[dict(a) for a in data4.S];sites+=WEST;byid.update({s['id']:s for s in WEST})
for s in sorted(WEST+[byid[i] for i in data4.SHORE],key=lambda s:(not s['settle'],rank.get(s['terr'],3),-s.get('pop',0))):
    best=None;c0,r0=round(s['c']),round(s['r'])
    for r in range(max(0,r0-10),min(H,r0+11)):
        for c in range(max(0,c0-10),min(W,c0+11)):
            d=math.hypot(c+.5*(r&1)-s['c'],(r-s['r'])*.87)
            if d<=9 and (not best or d<best[0]) and ok((c,r),s): best=(d,(c,r))
    if not best: raise SystemExit('cannot place '+s['id'])
    place[s['id']]=best[1]
    if best[0]>3: print('moved',s['id'],round(best[0],1),(round(s['c'],1),round(s['r'],1)),'->',best[1])
stamp(WEST)
# the two rivers that ran into the channel now join and reach the sea at Knave Hill
ends=sorted((p for p in rivers if p[-1] in((135,53),(136,66))),key=lambda p:p[-1][1])
flow=lambda a,b:None if ter[b]=='~' else 1+(3 if ter[b] in 'mv' else .8 if ter[b]=='h' else 0)+g(b[0],b[1],778)*2+(6 if b in place.values() and b!=P('knave') else 0)
assert len(ends)==2
ends[0]+=path(ends[0][-1],lambda k:k==ends[1][-1],flow)[1:]
ends[1]+=path(ends[1][-1],lambda k:k==P('knave'),flow)[1:]
ends[1]+=path(P('knave'),lambda k:ter[k]=='~',lambda a,b:1)[1:]
rset.update(ends[0]+ends[1])
# rivers and roads traced from the printed maps, hex by hex
def trace(way):
    pts=[P(x) if isinstance(x,str) else (round(G(*x)[0]-.5*(round(G(*x)[1])&1)),round(G(*x)[1])) for x in way]
    out=[pts[0]]
    for b in pts[1:]:
        a=out[-1];A,B=[(k[0]+.5*(k[1]&1),k[1]) for k in(a,b)]
        out+=path(a,lambda k:k==b,lambda x,y:(1 if ter[y]!='~' else 9)+.5*dseg((y[0]+.5*(y[1]&1),y[1]),A,B))[1:]
    return out
for way in gw.RIVERS:
    p=trace([x for x in way if x!='sea'])
    if way[-1]=='sea': p+=path(p[-1],lambda k:ter[k]=='~',lambda a,b:1)[1:]
    if '~' in [ter[k] for k in p]: p=p[:[ter[k] for k in p].index('~')+1]
    rivers.append(p);rset.update(p)
chain((112,78),[P('fairhaven'),P('mysteries')],(119,97))
SET+=[s['id'] for s in WEST if s['settle'] and s['terr'] not in('islet','sea')]
NEW=set(SET)-set(OLD)|{i for i in data4.SHORE if byid[i]['settle']}
par={a:a for a in SET};deg={a:0 for a in SET};at={P(a):a for a in SET}
for p in roads:
    a,b=at[p[0]],at[p[-1]];deg[a]+=1;deg[b]+=1;par[fd(a)]=fd(b)
# computed roads keep off lone places, and well away from the Broken Tower
AVOID={place[s['id']] for s in sites if not s['settle']}|set(nb(*P('brokentower')))
rc0=rc
def rc(a,b):
    w=rc0(a,b);return w if w is None or b not in AVOID else w+8
for way in gw.ROADS:
    p=trace(way);roads.append(p);roadset.update(p)
    for x in way:
        if x in par: par[fd(x)]=fd('grayhaven');deg[x]+=1
F=sorted((dist(P(a),P(b)),a,b) for i,a in enumerate(SET) for b in SET[i+1:] if (a in NEW or b in NEW or fd(a)!=fd(b)) and dist(P(a),P(b))<17 and not(a in gw.PRINTED and b in gw.PRINTED) and not {'bloom','esker'}&{a,b})
for a,b,*via in data4.LONG:
    p=[P(a)]
    for v in via+[P(b)]: p+=path(p[-1],lambda k:k==v,rc)[1:]
    roads.append(p);roadset.update(p);deg[a]+=1;deg[b]+=1;par[fd(a)]=fd(b)
for d,a,b in F:
    if fd(a)!=fd(b) and addroad(a,b,d*2+4): par[fd(a)]=fd(b)
for d,a,b in F:
    if d<=7 and deg[a]<3 and deg[b]<3 and not {a,b}&gw.PRINTED and not any(P(a) in p and P(b) in p for p in roads): addroad(a,b,d+3)
comps={}
for a in SET: comps.setdefault(fd(a),[]).append(a)
print('road networks with the west',len(comps),[c[:3] for c in comps.values()])

# the Far North runs along the whole top edge. It only fills open water, after everything else is laid out and with
# its own noise, so it moves nothing. Places that need the sea, and river mouths, keep their water.
keep=random.getstate(),dict(_g);random.seed(31);_g.clear()
wet={k for s in sites if s['terr'] in('coast','sea','islet') and place[s['id']][1]<20 for n in [2 if s['terr']=='coast' else 4] for k in ter if dist(k,place[s['id']])<=n}
wet|={k for p in rivers for e in (p[0],p[-1]) if ter[e]=='~' for k in [e]+nb(*e)}
north={}
for k in sorted(k for k in ter if ter[k]=='~' and k[1]<12 and k not in wet):
    c,r=k;x=c+.5*(r&1);e=6.2+(fb(x,r,1,.09)-.5)*9+(fb(x,r,2,.4)-.5)*4;n=fb(x,r,7,.3)
    if r<e: north[k]='m' if n>.66 and 1<r<e-1.5 else 't' if r>e-1.6 and n<.5 else 'h' if r>e-1.6 and n>.6 else 'n'
ter.update({k:t for k,t in north.items() if k[1]<2 or any(x in north or ter[x]!='~' for x in nb(*k))})
_g.clear();random.setstate(keep[0]);_g.update(keep[1])
# ---------------- the outer lands ----------------
# The map grows once everything above is final: TOP rows of snow and sea above it, BOT rows of sea and new land below it, and
# then the places in data5, with their own seeds. Older places stay put (TOP rows further down), apart from those in `shift`.
TOP,BOT=data5.TOP,data5.BOT;assert TOP%2==0
dn=lambda k:(k[0],k[1]+TOP)
OLDER=[s['id'] for s in sites];H0=H;H+=TOP+BOT
ter={**{(c,r):'~' for r in range(H) for c in range(W)},**{dn(k):t for k,t in ter.items()}}
place={i:dn(k) for i,k in place.items()};FIXED=dict(place)
rivers=[[dn(k) for k in p] for p in rivers];rset={dn(k) for k in rset}
roads=[[dn(k) for k in p] for p in roads];roadset={dn(k) for k in roadset}
king=[dn(k) for k in king];KS={(dn(a),dn(b)) for a,b in KS};AVOID={dn(k) for k in AVOID}
random.seed(41);_g.clear()
low=lambda *p:[(c,r+TOP) for c,r in p]
# Midgard joins the south end of the easternmost island; the strait beside it keeps the Flooded Land open to the sea
MID=low((206,84),(233,84),(236,91),(246,94),(256,98),(259,105),(257,114),(251,121),(243,125),(233,125),(225,129),(215,127),(209,121),(203,117),(199,111),(201,105),(199,98),(203,92))
WILDS=low((122,103),(131,101),(139,102),(149,102),(156,106),(157,113),(154,121),(146,125),(137,123),(128,121),(121,116),(118,109))
SMALL=[((86,112),2.6,'j'),((81,109),1.7,'j'),((90,116),1.8,'j'),((92,109),1.5,'p'),((82,117),1.4,'j'),((181,113),4.2,'h'),((187,119),1.5,'p'),((52,118),5.2,'j'),((60,108),1.6,'p'),((108,124),1.8,'j'),((170,125),1.7,'j'),((28,112),1.9,'h'),((13,122),1.6,'j')]
SMALL=[((c,r+TOP),w,z) for (c,r),w,z in SMALL]
MTN=[(low((204,97),(206,103)),.9),(low((214,104),(217,109),(219,112)),1.4),(low((237,102),(242,105),(245,109)),1.5),(low((127,117),(130,115),(134,114)),1.3),(low((130,103),(134,102)),.7)]
WOOD=[low((221,99),(233,99),(235,104),(230,106),(221,105)),low((221,90),(228,90),(228,96),(220,96)),low((231,92),(243,95),(241,101),(232,99)),low((205,101),(212,102),(211,107),(205,106)),low((132,102),(151,102),(151,110),(141,108),(133,106)),low((145,114),(153,114),(152,121),(145,121))]
SAND=[low((203,110),(213,110),(216,115),(212,120),(205,117)),low((135,110),(143,110),(144,116),(136,116))]
BOG=[((224,114+TOP),2.6),((227,119+TOP),1.6)]
# The Far North is two lands of snow, one above each continent, with open sea between them and above the Great Sea.
# The older belt of snow is cut back to them.
NW=[(66,30),(67,19),(72,12),(80,8),(90,3),(99,7),(110,8),(117,2),(131,2),(138,7),(147,4),(157,1.5),(167,4),(171,11),(178,15),(177,23),(172,30)]
NE=[(208,36),(205,22),(209,14),(217,13),(221,7),(229,8),(234,3),(244,4),(251,10),(249,18),(253,25),(246,36)]
belt={dn(k) for k in north}
for k in sorted(ter):
    c,r=k;x=c+.5*(r&1)
    if r>=TOP+18: continue
    q=(x+(fb(x,r,21,.16)-.5)*12+(fb(x,r,22,.4)-.5)*4,r+(fb(x,r,23,.16)-.5)*9+(fb(x,r,24,.4)-.5)*3);s_=0<r and (inside(q,NW) or inside(q,NE)) and c<W-2
    if k in belt and ter[k]!='~' and not s_: ter[k]='~'
    elif ter[k]=='~' and s_ and (r<TOP+1 or c>=189 or k in belt):
        n=fb(x,r,7,.17);ter[k]='m' if n>.63 else 'f' if n<.27 and r>3 else 'h' if n<.31 else 't' if n<.36 else 'n'
old={k:t for k,t in ter.items() if t!='~'}
around=lambda k,n:[(c,r) for r in range(k[1]-n,k[1]+n+1) for c in range(k[0]-n-1,k[0]+n+2) if dist((c,r),k)<=n]
sealike={k for s in sites if s['terr'] in('coast','sea','islet') for k in around(place[s['id']],2)}
for k in sorted(k for k in ter if ter[k]=='~'):
    c,r=k;x=c+.5*(r&1);n=fb(x,r,7,.35);w=lambda s,a:(x+(fb(x,r,s,.33)-.5)*a,r+(fb(x,r,s+1,.33)-.5)*a)
    if r<TOP+18: continue
    if r<TOP+82 or r>H-2 or k in sealike: continue
    q=w(1,3.6);z=None
    for o,rad,t in SMALL:
        if math.hypot(q[0]-o[0],(q[1]-o[1])*.87)<rad: z=t if n<.6 else 'p'
    if inside(q,MID) or inside(q,WILDS):
        z='f' if n>.62 else 'h' if n<.35 else 'p'
        if 244+TOP*0<x and r>96+TOP: z='g' if n>.4 else 'h'                 # the Rothenian Plain
        if any(inside(q,l) for l in WOOD): z='f'
        if any(inside(q,l) for l in SAND): z='e'
        if any(math.hypot(q[0]-o[0],q[1]-o[1])<rad for o,rad in BOG): z='w'
        d=min(dpoly((x+(q[0]-x)*.5,r+(q[1]-r)*.5),l)/rad for l,rad in MTN)
        if d<1: z='m'
        elif d<1.7 and z in 'pfg': z='h'
    if z: ter[k]=z
for k in list(ter):                                  # drop specks and pinholes, in the new part only
    if k in old or k[1]>H-2: continue
    n=[ter[x] for x in nb(*k)]
    if ter[k]!='~' and n.count('~')>=5: ter[k]='~'
    if ter[k]=='~' and n.count('~')==0 and k not in sealike: ter[k]='p'
# ---------------- broken coasts ----------------
# The eastern continent, Midgard, the Wilderlands and the snow above them were drawn as plain outlines. This breaks
# them into bays, headlands and islands, bends the two long ranges, and joins the continent to the Far North.
# Sites, roads, rivers and the water that ports need are left alone, and so is everything west of column 112.
random.seed(43);_g.clear()
CAPE=[([(213,18),(216,24),(214,32)],3.4),([(219,22),(221,30)],1.6),([(251,34),(256,26)],2.0),([(201,86),(194,92)],1.8),([(256,128),(259,137)],1.8),([(212,137),(205,142)],1.8),([(232,138),(236,143)],1.5),
 ([(193,104),(194,107)],1.7),([(191,113),(192,114)],1.2),([(248,96),(250,98)],1.2),([(243,142),(246,143)],1.1),([(193,45),(192,49)],1.4),([(190,53),(190,54)],1.0),([(256,103),(258,104)],1.0),([(121,112),(114,109)],1.5),([(150,134),(157,140)],1.6),([(118,134),(119,136)],1.3),([(162,118),(163,121)],1.3)]
BAYS=[([(195,52),(206,55)],2.0),([(196,64),(203,65)],1.6),([(261,43),(249,47)],2.0),([(240,24),(238,35)],1.9),([(195,121),(206,119)],1.7),([(220,146),(221,134)],1.7),([(248,146),(245,133)],2.0),([(262,117),(250,119)],2.0),([(242,88),(248,101),(262,100)],1.6),([(229,22),(228,30)],1.5),
 ([(133,144),(136,134)],1.7),([(159,127),(149,128)],1.6),([(116,124),(124,125)],1.5),([(140,112),(141,121)],1.4)]
mine=lambda c,r:c>=189 or (c>66 and r<TOP) or (112<=c<=165 and r>=TOP+92)
hold=set();wetk=set()
for s in sites:
    k=place[s['id']];hold|={x for x in around(k,1) if ter.get(x,'~')!='~'}
    if s['terr'] in('coast','sea','islet'): wetk|={x for x in around(k,2) if ter.get(x)=='~'}
for l in roads+rivers+[king]:
    for k in l:
        if ter[k]!='~': hold|={x for x in [k]+nb(*k) if ter.get(x,'~')!='~'}
        else: wetk|=set([k]+nb(*k))
for l in rivers:
    if ter[l[-1]]=='~': wetk|={x for x in around(l[-1],2) if ter.get(x)=='~'}
wetk={k for k in wetk if ter.get(k)=='~'};was=dict(ter)
far={};fro={}                                        # hexes to the old coast, and the nearest old land
for L in (True,False):
    q=[k for k in ter if (was[k]!='~')==L and any(x in was and (was[x]!='~')!=L for x in nb(*k))]
    for k in q: far[k]=.5;fro[k]=k if L else next(x for x in nb(*k) if x in was and was[x]!='~')
    for k in q:
        for x in nb(*k):
            if x in was and x not in far and (was[x]!='~')==L: far[x]=far[k]+1;fro[x]=fro[k];q.append(x)
for k in sorted(ter):
    c,r=k
    if not mine(c,r) or k in hold or k in wetk or not 0<c<W-2 or not 0<r<H-2: continue
    x=c+.5*(r&1);v=(far[k] if was[k]!='~' else -far[k])+(fb(x,r,1,.085)-.5)*20+(fb(x,r,2,.3)-.5)*9-max(0,x-249)*1.3*fb(x,r,5,.13)-max(0,r-H+13)*1.3*fb(x,r,6,.13)-max(0,8-r)*1.5*fb(x,r,8,.13)
    p=(x+(fb(x,r,3,.3)-.5)*5,r+(fb(x,r,4,.3)-.5)*5)
    if any(dpoly(p,l)<w for l,w in CAPE): v+=30
    if any(dpoly(p,l)<w for l,w in BAYS): v-=30
    if v<=0: ter[k]='~'
    elif was[k]=='~':
        z=was[fro[k]];n=fb(x,r,7,.35)
        ter[k]='h' if n<.36 else z if z not in 'mla' else 'p'
        if r<TOP+17+(n-.5)*12 and ter[k] not in 'nt': ter[k]='n' if r<TOP+9 else 't'
for k in sorted(k for k in ter if mine(*k)):          # bend the ranges; the King's Road keeps its passes
    c,r=k;x=c+.5*(r&1)
    if not(c>=200 and TOP+12<r<TOP+76) or k in hold or was[k] in '~la' or ter[k]=='~': continue
    e=min(1,abs(r-73)/9);o=round((fb(x*.4,r,11,.12)-.5)*24*e);u=(c+o,r)
    z=was.get(u,'~')
    if z in '~la': continue
    if z=='m' and fb(x,r,12,.3)>.6: z='h'
    ter[k]=z
seen=set()                                            # fill ponds that were cut off, and drop specks
for k in sorted(k for k in ter if ter[k]=='~' and mine(*k)):
    if k in seen: continue
    q=[k];seen.add(k)
    for a in q:
        for x in nb(*a):
            if x in ter and ter[x]=='~' and x not in seen: seen.add(x);q.append(x)
    if len(q)<40 and not wetk&set(q):
        for a in q: ter[a]='p'
for k in sorted(k for k in ter if mine(*k) and ter[k]!='~' and k not in hold):
    if sum(ter.get(x,'~')=='~' for x in nb(*k))>=5: ter[k]='~'
# ---------------- distances the books give ----------------
# A hex is 6 miles, four to a day, so that the Long Road takes the 20 days its book says. These older places were
# laid out for 24 miles a hex. Each moves to the hex nearest its target that is the right distance away.
def links_():
    adj={}
    for l in roads:
        for a,b in zip(l,l[1:]): adj.setdefault(a,set()).add(b);adj.setdefault(b,set()).add(a)
    return adj
def byroad(src):
    adj=links_();D={src:0};q=[src]
    for k in q:
        for x in adj.get(k,()):
            if x not in D: D[x]=D[k]+1;q.append(x)
    return D
was_=[set(x) for x in (byroad(P(a)) for a in SET)];net={a:frozenset(b for b in SET if P(b) in was_[i]) for i,a in enumerate(SET)}
def uproot(i):                                       # take up a town's roads, and join again any towns that cuts off
    global roads,roadset
    o=P(i);roads=[l for l in roads if o not in(l[0],l[-1])];roadset={k for l in roads for k in l};gone_.add(i)
    for a in SET:
        if a in gone_: continue
        D=byroad(P(a))
        for d,b in sorted((dist(P(a),P(b)),b) for b in net[a] if b not in gone_ and b!=a):
            if P(b) not in D and d<40 and addroad(a,b,d*2+6): D=byroad(P(a))
gone_=set()
def shift(i,test,to,extra=lambda k:True):
    if byid[i]['settle'] and byid[i]['terr']!='islet' and i not in gone_: uproot(i)
    s=byid[i];o=place.pop(i);c,r=to
    busy=roadset|rset|set(king)
    for k in sorted(ter,key=lambda k:(dist(k,to),k)):
        if k not in busy and extra(k) and test(k) and ok(k,s): break
    else: raise SystemExit('nowhere at the right distance for '+i)
    place[i]=k;AVOID.discard(o);AVOID.add(k) if not s['settle'] else None
    stamp([s]);print('rescaled',i,o,'->',k)
d_=lambda a,lo,hi=None:lambda k:lo<=dist(k,P(a))<=(hi or lo)
T=dn
shift('archedsky',d_('grayhaven',4),place['archedsky'],lambda k:ter[k] in 'hpg')
shift('mysteries',d_('fairhaven',4),place['mysteries'])
shift('drownedisle',d_('elvesport',8),(191,70))
shift('millard',d_('ironhill',2),place['millard'])
shift('numidin',d_('fairhaven',10,13),(113,109),lambda k:ter[k]!='~')
shift('wraithwater',d_('fairhaven',8,12),place['wraithwater'])
shift('goldenleaf',lambda k:dist(k,P('sarn'))>=11 and dist(k,P('fairhaven'))<=12,(120,89))
shift('ironcask',d_('fairhaven',27,29),(141,95),lambda k:ter[k] in 'hm')
far_=lambda k,skip:min(dist(k,P(b)) for b in place if byid[b]['settle'] and b!=skip)
shift('lakeofdust',lambda k:far_(k,'temelpa')>=10,(126,82),lambda k:ter[k]=='e')
shift('temelpa',d_('lakeofdust',10),(130,92),lambda k:ter[k]!='~')
shift('orlanoko',lambda k:far_(k,'orlanoko')>=20,(52,132),lambda k:ter[k] in 'jw')
def along(a,i,lo,hi,to,terr):
    uproot(i);D=byroad(P(a));shift(i,lambda k:lo<=min((D[x]+dist(k,x) for x in around(k,7) if x in D),default=0)<=hi,to,lambda k:ter[k] in terr)
    l=path(P(i),lambda k:k in D,lambda a,b:None if ter[b] in '~l' else 1+(2 if b in AVOID else 0));roads.append(l);roadset.update(l);deg[i]=1   # one spur, ending where it meets a road, so it's no short cut
along('goldensprings','barrenridge',108,113,(150,45),'h')
along('outland','palace',37,45,(169,78),'pghf')
shift('monastery',d_('palace',8),(160,62),lambda k:ter[k] in 'mh')
for i in('temelpa','wraithwater'):                       # new roads for the towns that moved
    n=0
    for d,b in sorted((dist(P(i),P(b)),b) for b in SET if b!=i and b not in gw.PRINTED):
        if n<2 and d<19 and addroad(i,b,d*2+4): n+=1
NEWS=[dict(a) for a in data5.S];sites+=NEWS;byid.update({s['id']:s for s in NEWS})
for s in sorted(NEWS,key=lambda s:(not s['settle'],rank.get(s['terr'],3),-s.get('pop',0))):
    best=None
    for k in around((round(s['c']),round(s['r'])+TOP),11):
        if k not in ter: continue
        d=math.hypot(k[0]+.5*(k[1]&1)-s['c'],(k[1]-TOP-s['r'])*.87)
        if d<=9 and (not best or d<best[0]) and ok(k,s): best=(d,k)
    if not best: raise SystemExit('cannot place '+s['id'])
    place[s['id']]=best[1]
    if best[0]>3: print('moved',s['id'],round(best[0],1),(s['c'],s['r']),'->',(best[1][0],best[1][1]-TOP))
stamp(NEWS)
# rivers: the one that reached the sea where Midgard now begins runs on through Zobeck, and two more
flow=lambda a,b:None if ter[b]=='~' else 1+(3 if ter[b] in 'mv' else .8 if ter[b]=='h' else 0)+g(b[0],b[1],779)*2+(6 if b in place.values() and b!=P('zobeck') else 0)
def runs(src,*vias,end):
    p=[src]
    for v in vias: p+=path(p[-1],lambda k:k==v,flow)[1:]
    on={p[-1]};q=[p[-1]]                              # its own land only, not an island offshore
    for k in q:
        for x in nb(*k):
            if x in ter and ter[x]!='~' and x not in on: on.add(x);q.append(x)
    e=min((k for k in on if k[1]>H0+4 and any(ter[x]=='~' for x in nb(*k))),key=lambda k:dist(k,(end[0],end[1]+TOP)))
    p+=path(p[-1],lambda k:k==e,flow)[1:];p+=path(e,lambda k:ter[k]=='~',lambda a,b:1)[1:];return p
cut=[p for p in rivers if p[-1] not in old and ter[p[-1]]!='~' and p[-1][1]>TOP+80]
assert len(cut)==1,cut
for p in cut: p+=runs(p[-1],P('zobeck'),end=(236,125))[1:];rset.update(p)
for a,e in(((217,107),(199,111)),((131,114),(157,111))):
    a=min((k for k in ter if ter[k] in 'mh'),key=lambda k:dist(k,(a[0],a[1]+TOP)));p=runs(a,end=e);rivers.append(p);rset.update(p)
# roads between the new settlements, and on to the older ones where there's land
AVOID|={place[s['id']] for s in NEWS if not s['settle']}
NS=[s['id'] for s in NEWS if s['settle']];SET+=NS
for a in NS: par[a]=a;deg[a]=0
F=sorted((dist(P(a),P(b)),a,b) for a in NS for b in SET if a!=b and not b in gw.PRINTED and (b not in NS or a<b) and {a,b}!={'stannasgard','wolfheim'} and dist(P(a),P(b))<19)   # those two are a sea voyage apart
for d,a,b in F:
    if fd(a)!=fd(b) and addroad(a,b,d*2+4): par[fd(a)]=fd(b)
for d,a,b in F:
    if d<=7 and deg[a]<3 and deg[b]<3 and not any(P(a) in p and P(b) in p for p in roads): addroad(a,b,d+3)
# distances given in the new books: three days home, over three hundred miles by sea, and near Chentoufi
# The Voyage of the Fallen Star, placed by the clues in its books. This comes last and uses no random numbers, so it
# changes nothing else. These are final hexes, and they override the positions in data4.
VOYAGE={'blazing':(61,73),'monarchisle':(46,49),'mahnakio':(43,70),'katesislet':(50,65),'labryne':(38,79),'tesora':(30,68),'ethercollege':(16,66)}
for i in VOYAGE: del place[i]
for k in [(43,70)]+nb(43,70)[:4]:                     # a new island for Mahna Kio; its old one is now Monarch Isle
    assert ter[k] in '~j';ter[k]='j'
for k in [(61,73)]+nb(61,73): ter[k]='j' if ter[k] in '~j' else ter[k]     # joins the Blazing Isles' loose islands; Igni'ka is one of them
ter[61,73]='v'
for i,k in VOYAGE.items():
    assert ok(k,byid[i]),(i,k);place[i]=k
def bysea(a,b):
    q=[x for x in [P(a)]+nb(*P(a)) if ter[x] in '~s'];D={x:1 for x in q};end=set(nb(*P(b)))|{P(b)}
    for k in q:
        if k in end: return D[k]+1
        for x in nb(*k):
            if x in ter and x not in D and ter[x] in '~s': D[x]=D[k]+1;q.append(x)
    return 0
# hexes between places whose books say how far apart they are, at 6 miles a hex and four hexes a day
STATED=[('mara','grayhaven','road',78,82,'20 days on the Long Road (SG1, PDF pages 3 and 8)'),('archedsky','grayhaven','',4,4,'a day'),('mysteries','fairhaven','',4,4,'a day'),('drownedisle','elvesport','',8,9,'50 miles offshore'),
 ('millard','ironhill','',2,2,"an hour's ride; two is the closest allowed"),('numidin','fairhaven','',8,16,'a few days'),('wraithwater','fairhaven','',8,16,'a few days'),('sarn','fairhaven','',8,8,'two days'),('goldenleaf','sarn','',10,20,'a few days, then more by road'),
 ('ironcask','fairhaven','',27,29,'a week'),('lakeofdust','temelpa','',10,10,'60 miles'),('barrenridge','goldensprings','road',104,120,'four weeks by wagon'),('outland','palace','road',36,46,'ten days'),('monastery','palace','',8,8,'two days'),
 ('silvermeade','tor','',3,4,'20 miles'),('canithpass','travelersrespite','',4,4,'a day'),('shadowdelve','tumbledowns','',12,16,'three or four days'),('stannasgard','wolfheim','sea',51,64,'over 300 miles by sea')]
wrong=[]
# Voyage of the Fallen Star: the compass points to the nearest fragment not yet found, so each stop's next must be it
FRAG=['archedsky','blazing','giantspur','mahnakio','labryne','tesora']
for i,a in enumerate(FRAG[:-1]):
    n=sorted((dist(P(a),P(b)),b) for b in FRAG[i+1:]);print('  compass at',a,n)
    if n[0][1]!=FRAG[i+1] or (len(n)>1 and n[0][0]==n[1][0]): wrong.append(('compass',a,n))
if not(P('labryne')[0]>P('tesora')[0] and P('giantspur')[0]<P('blazing')[0] and P('giantspur')[1]<P('blazing')[1]): wrong.append('voyage directions')
if abs(dist(P('katesislet'),P('mahnakio'))-dist(P('katesislet'),P('giantspur')))>2: wrong.append('katesislet is halfway from the Spur to Mahna Kio')
for a,b,how,lo,hi,said in STATED:
    n=byroad(P(a)).get(P(b),0) if how=='road' else bysea(a,b) if how=='sea' else dist(P(a),P(b))
    print(' ',a,b,how or 'direct',n,'hexes |',said)
    if not lo<=n<=hi: wrong.append((a,b,n,said))
assert not wrong,wrong
assert dist(P('ghulmim'),P('chentoufi'))<=4
moved_={i for i in OLDER if place[i]!=FIXED[i]};assert not moved_&gw.PRINTED,moved_&gw.PRINTED;print('moved for distance',len(moved_))
# split roads into unique segments
seg=set()
for p in roads:
    for a,b in zip(p,p[1:]):
        if (a,b) not in KS and (b,a) not in KS: seg.add((min(a,b),max(a,b)))
# stitch segments back to polylines
adj={}
for a,b in seg: adj.setdefault(a,set()).add(b);adj.setdefault(b,set()).add(a)
left=set(seg);lines=[]
def take(a,b): left.discard((min(a,b),max(a,b)))
while left:
    ends=[k for k in adj if len(adj[k])!=2 and any((min(k,x),max(k,x)) in left for x in adj[k])]
    a=ends[0] if ends else next(iter(left))[0]
    b=next(x for x in adj[a] if (min(a,x),max(a,x)) in left);l=[a,b];take(a,b)
    while len(adj[b])==2:
        n=[x for x in adj[b] if (min(b,x),max(b,x)) in left]
        if not n:break
        l.append(n[0]);take(b,n[0]);b=n[0]
    lines.append(l)
# shallow water
for k in list(ter):
    if ter[k]=='~' and any(ter[x] not in '~s' for x in nb(*k)): ter[k]='s'
# checks
ids=list(place);mn=min(dist(P(a),P(b)) for i,a in enumerate(ids) for b in ids[i+1:])
S2=[s['id'] for s in sites if s['settle']];ms=min(dist(P(a),P(b)) for i,a in enumerate(S2) for b in S2[i+1:])
near=[min(dist(P(a),P(b)) for b in S2 if b!=a) for a in S2]
print('sites',len(sites),'settlements',len(S2),'min any',mn,'min settlement',ms,'avg nearest',round(sum(near)/len(near),2),'land',sum(t not in '~sl' for t in ter.values()))
def rng(lv):
    import re
    if not lv: return None
    if lv.startswith('Any'): return [1,20]
    if lv=='Tier 1': return [1,4]
    if lv=='Tier 2': return [5,10]
    if lv=='Tier 1–2': return [3,6]
    n=[int(x) for x in re.findall(r'\d+',lv)]
    return [n[0],20 if '+' in lv else n[-1]]
OT={'aceshigh': 'Aces High', 'albatross': 'Albatross', 'allthatremains': 'All That Remains', 'argument': 'Argument', 'auntie': 'Auntie Knows Best', 'bellard': 'Beast of Bellard', 'chickening': 'Chickening Out', 'countingsheep': 'Counting Sheep', 'passenger': 'Passenger', 'crones': 'Crones and Their Cravings', 'dance': 'Dance Macabre', 'deepbreaths': 'Deep Breaths', 'dogsofwar': 'Dogs of War', 'downfarm': 'Down on the Farm', 'friendinneed': 'Friend in Need', 'goldentest': 'Golden Test', 'gonebarrow': 'Gone But Not Forgotten', 'islandstorm': 'Island in the Storm', 'menagerie': 'Menagerie', 'mirrormirror': 'Mirror, Mirror', 'onecrow': 'One Crow, Two Crow, Three Crow, Scarecrow', 'procession': 'Procession', 'scalingup': 'Scaling Up', 'standingwarning': 'Standing Warning', 'threeeyes': 'Three Eyes are Better', 'walkwoods': 'Walk in the Woods', 'watchdog': 'Watchdog', 'woodendragon': 'Wooden Dragon', 'fishfood': 'Fish Food', 'gangofone': 'Gang of One', 'kr1': 'Location #1', 'kr2': 'Location #2', 'kr3': 'Location #3', 'kr4': 'Location #4', 'kr5': 'Location #5', 'kr6': 'Location #6', 'kr8': 'Location #8', 'horridwake': 'In Its Horrid Wake', 'planetar': 'Atop the Mountain', 'riversbend': 'Under Revelers’ Feet', 'bleakrock': 'A Bad Night for Betting', 'icebound': 'Upon the Icebound Terrace', 'g1': 'Garrison #1', 'g2': 'Garrison #2', 'g3': 'Garrison #3', 'g4': 'Garrison #4', 'g5': 'Garrison #5', 'g6': 'Garrison #6', 'g7': 'Garrison #7', 'g8': 'Garrison #8', 'g9': 'Garrison #9', 'g10': 'Garrison #10', 'g11': 'Garrison #11', 'w1': 'Watchtower #1', 'w2': 'Watchtower #2', 'w3': 'Watchtower #3', 'w4': 'Watchtower #4', 'w5': 'Watchtower #5', 'w6': 'Watchtower #6'}
out=[]
for s in sites:
    c,r=place[s['id']]
    o=dict(id=s['id'],n=s['name'],k=s['kind'],c=c,r=r,st=int(s['settle']),l=s['links'],s=[])
    if s['book']=='FT': o['pop']=s['pop'];o['s'].append(dict(b='FT',p=s['page'],say=s['say'],leads=s['leads']))
    else: o['s'].append(dict(b=s['book'],p=s['page'],lv=s['lv'],lr=rng(s['lv']),say=s['say'],gm=s['gm'],**({'ot':OT[s['id']]} if s['id'] in OT else {})))
    for x in data2.X+data3.X+data4.X:
        if x['host']==s['id']: o['s'].insert([q['title'] for q in data3.X+data4.X if q['host']==x['host'] and q['first']].index(x['title']) if x.get('first') else 99,dict(t=x['title'],b=x['book'],p=x['page'],lv=x['lv'],lr=rng(x['lv']),say=x['say'],gm=x['gm'])); o['l']+= [q for q in x['links'] if q not in o['l']]
    out.append(o)
M=dict(w=W,h=H,y0=TOP,t=[''.join(ter[c,r] for c in range(W)) for r in range(H)],rivers=[[list(k) for k in p] for p in rivers],roads=[[list(k) for k in p] for p in lines],king=[list(k) for k in king],sites=out,books=data4.BOOK,files=files.FILES,camps=campaigns.L)

# difficulty ratings
import ratings
ratings.STORY.update(data4.RATE)   # data5 adds to the same table
ratings.apply(M['sites'])

lost={a['b'] for s in M['sites'] for a in s['s']}-set(files.FILES)
assert not lost,('no PDF file name in files.py for',lost)
# story ids, used to save progress
import re
for s in M['sites']:
    for a in s['s']:
        a['i'] = f"{s['id']}.{a['b']}{a['p']}"
fin={a['i'] for s in M['sites'] for a in s['s'] if a.get('d')}
lost=[i for c in campaigns.L for l in c['s'] for i in l if i not in fin]
assert not lost,('campaigns.py names stories that are missing or cannot be finished',lost)

# the players' copy: no GM text, books, pages, levels or links between stories
P = json.loads(json.dumps(M))
P['players'] = 1
del P['books'], P['files'], P['camps']
for s in P['sites']:
    s['l'] = []
    for a in s['s']:
        a['say'] = re.sub(r' \(PDF page \d+\)', '', a['say'])
        for k in ('gm', 'b', 'p', 'ot', 'lv', 'lr'):
            a.pop(k, None)

# put the data into the page
from pathlib import Path
here = Path(__file__).resolve().parent
page = (here/'page.html').read_text(encoding='utf-8')
HOME = 'https://nerdytoddgerdy.github.io/gathered-realms/'
PUBLIC = f'''<link rel="canonical" href="{HOME}">
<meta property="og:url" content="{HOME}">
<meta property="og:site_name" content="Nerdy Gerdy Games">
<script type="application/ld+json">{json.dumps({'@context': 'https://schema.org', '@type': 'WebApplication', 'name': 'The Gathered Realms', 'url': HOME, 'description': 'A fantasy map of published adventures, with 476 places and no GM secrets.', 'applicationCategory': 'UtilitiesApplication'})}</script>'''
for name, d in (('gm.html', M), ('index.html', P)):
    data = json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    out = page.replace('/*DATA*/', data, 1)
    if name == 'index.html':
        out = re.sub(r'<!--gm-->.*?<!--/gm-->', '', out, flags=re.S)
        out = re.sub(r'/\*gm\*/.*?/\*/gm\*/', '', out, flags=re.S)
        # only the players' map is meant to be found by a search
        out = out.replace('</title>', '</title>\n' + PUBLIC, 1)
    else:
        out = out.replace('with short adventure summaries and no GM secrets', 'with adventure summaries and GM spoilers')
        # the full map has spoilers, so ask search engines to leave it out
        out = out.replace('</title>', '</title>\n<meta name="robots" content="noindex">', 1)
    (here.parent/name).write_text(out, encoding='utf-8')

# the players' map used to live here, so send old links to the front page
(here.parent/'players.html').write_text('''<!DOCTYPE html>
<html lang="en">
<meta charset="utf-8">
<title>The Gathered Realms</title>
<link rel="canonical" href="https://nerdytoddgerdy.github.io/gathered-realms/">
<script>location.replace('./' + location.hash)</script>
<noscript><meta http-equiv="refresh" content="0;url=./"></noscript>
<p><a href="./">The Gathered Realms</a></p>
</html>
''', encoding='utf-8')
