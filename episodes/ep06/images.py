import sys;sys.path.insert(0,'lib')
import ep
from ep import *
T=[0,3.6,8.4,13.0,17.8,22.8,27.6,32.6]
COL=[None,('#a8703f','#4f2f1c'),('#6b5a78','#2a2036'),('#e0622c','#7a2210'),('#ffb13b','#c9480f'),('#ffe08a','#d98a2a'),('#fff6d0','#ffc24a'),('#8fdcff','#2f8fd8')]
SK=[('#57b9ee','#d8f3ff'),('#8a5a36','#4a2c1a'),('#4a3d5c','#241a30'),('#a8351a','#5a130c'),('#ff9a2a','#c23c0c'),('#e8b45a','#a8641c'),('#ffe9a8','#ffb63a'),('#57b9ee','#d8f3ff')]
GY=1480          # hauteur de l'herbe au debut et a la fin (boucle)
def seg(t):return max(i for i in range(8) if t>=T[i])
def blob(c,r,x,y,s,co,out=None):
    p=skia.Path();n=8;a0=r.uniform(0,6)
    for j in range(n):
        q=s*r.uniform(.75,1.1);a=a0+j*math.tau/n;X,Y=x+q*math.cos(a)*1.25,y+q*math.sin(a);p.moveTo(X,Y) if j==0 else p.lineTo(X,Y)
    p.close()
    if out:c.drawPath(p,P(out,stroke=8))
    c.drawPath(p,P(co))
def scroll(y,t,sp,per):return per-400-((y+sp*t)%per)
def shaft(c,t,sp,co,edge,a=.5):   # puits : bande sombre au centre, bords irreguliers qui defilent
    p=skia.Path();L=[];R=[]
    for y in range(-60,H+61,30):
        u=y+sp*t;L.append((120+16*math.sin(u*.011)+9*math.sin(u*.031),y));R.append((960+16*math.sin(u*.013+2)+9*math.sin(u*.029),y))
    p.moveTo(*L[0]);[p.lineTo(*q) for q in L[1:]+R[::-1]];p.close();c.drawPath(p,P(co,a))
    for E in(L,R):
        q=skia.Path();q.moveTo(*E[0]);[q.lineTo(*z) for z in E[1:]];c.drawPath(q,P(edge,.85,stroke=12))
def surface(c,gy,t):        # ciel, herbe, trou
    c.drawCircle(880,330+.25*(gy-GY),95,P('#fff3b0'));c.drawCircle(880,330+.25*(gy-GY),150,P('#fff3b0',.45,blur=40));r=random.Random(3)
    for k in range(5):cloud(c,k,(r.uniform(0,1300)+22*t)%1400-160,760+k*130+.5*(gy-GY),r.uniform(.6,.95),('#ffffff','#bfe4f7'),.95,3)
    for x,s,co in((40,1,'#5aa860'),(330,.8,'#4c9656'),(820,.9,'#5aa860'),(1080,1.1,'#4c9656')):c.drawCircle(x,gy+130,300*s,P(co))
    c.drawRect(skia.Rect.MakeLTRB(-40,gy,W+40,gy+3000),P('#7a4a2a'))
    for k in range(7):
        y=gy+150+k*190;p=skia.Path();p.moveTo(-40,y)
        for x in range(-40,W+41,40):p.lineTo(x,y+18*math.sin(x*.009+k*2))
        for x in range(W+40,-41,-40):p.lineTo(x,y+80+18*math.sin(x*.008+k))
        p.close();c.drawPath(p,P(['#8f5a34','#5f3820'][k%2],.8))
    r=random.Random(9)
    for k in range(46):blob(c,r,r.uniform(-20,W+20),gy+r.uniform(130,2600),r.uniform(10,34),r.choice(['#a87850','#55321d','#c29468']))
    p=skia.Path();p.moveTo(-40,gy+70)
    for x in range(-40,W+41,24):p.lineTo(x,gy+74+(20 if (x//24)%2 else 0))
    p.lineTo(W+40,gy);p.lineTo(-40,gy);p.close();c.drawPath(p,P('#4fae4a'));c.drawRect(skia.Rect.MakeLTRB(-40,gy-4,W+40,gy+26),P('#7fd25f'))
    for k in range(40):
        x=k*28-10;h=26+12*math.sin(k*2.3);q=skia.Path();q.moveTo(x-9,gy);q.quadTo(x+5*math.sin(t*3+k),gy-h*.6,x+10*math.sin(t*3+k),gy-h);q.quadTo(x+6,gy-h*.5,x+9,gy);c.drawPath(q,P('#7fd25f'))
    for x,co in((70,'#ff6f91'),(1010,'#ffd23f'),(150,'#ffffff')):
        c.drawLine(x,gy,x+4*math.sin(t*3+x),gy-58,P('#3c8a3a',stroke=7))
        for j in range(5):a=j*math.tau/5;c.drawCircle(x+4*math.sin(t*3+x)+15*math.cos(a),gy-62+15*math.sin(a),11,P(co))
        c.drawCircle(x+4*math.sin(t*3+x),gy-62,9,P('#ff9a2e'))
    c.drawRect(skia.Rect.MakeLTRB(230,gy-2,850,gy+3000),P('#ffffff',sh=lin(gy,gy+700,['#2a1710','#120a0c'])))
    for x in(230,850):
        for j in range(-3,4):c.drawCircle(x+j*13,gy+6+4*(j%2),15,P('#7fd25f'))
    for x in(230,850):c.drawLine(x,gy+24,x,gy+3000,P('#3a2114',stroke=14))
def ammonite(c,x,y,s,rot):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);p=skia.Path()
    for j in range(80):a=j*.22;q=6+j*.95;X,Y=q*math.cos(a),q*math.sin(a);p.moveTo(X,Y) if j==0 else p.lineTo(X,Y)
    c.drawPath(p,P('#3a2316',stroke=34));c.drawPath(p,P('#ecd9b4',stroke=22))
    for j in range(20,80,3):a=j*.22;q=6+j*.95;c.drawLine((q-8)*math.cos(a),(q-8)*math.sin(a),(q+8)*math.cos(a),(q+8)*math.sin(a),P('#a8875c',stroke=4))
    c.restore()
def bone(c,x,y,s,rot):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    for co,e in(('#3a2316',8),('#f4ead2',0)):
        c.drawLine(-60,0,60,0,P(co,stroke=26+2*e))
        for a in(-66,66):
            for b in(-15,15):c.drawCircle(a,b,20+e,P(co))
    c.restore()
def crust(c,t):
    cs=['#a8703f','#7d4e2c','#c48f58','#5f3a22','#936038']
    for k in range(12):
        y=k*260-((1050*t)%(260*5))-200;n=k;p=skia.Path();p.moveTo(-40,y)
        for x in range(-40,W+41,40):p.lineTo(x,y+30*math.sin(x*.005+n%5)+10*math.sin(x*.016+(n%5)*2))
        p.lineTo(W+40,y+330);p.lineTo(-40,y+330);p.close();c.drawPath(p,P(cs[n%5]))
    r=random.Random(5)
    for k in range(40):x=r.uniform(0,W);y=scroll(r.uniform(0,2600),t,1050,2600);blob(c,random.Random(k),x,y,r.uniform(10,36),r.choice(['#d8b078','#4a2c1a','#8c8580']))
    shaft(c,t,1050,'#1c100c','#2c1a10',.5)
    for k,(x,s) in enumerate(((60,.9),(1020,1.0),(1010,.8))):ammonite(c,x,scroll(500+k*870,t,1050,2600),s,40*k)
    for k,x in enumerate((1015,70,1000)):bone(c,x,scroll(100+k*870,t,1050,2600),.9,30+50*k)
def drill(c,t):             # forage de Kola : il s'arrete, toi non
    x=250;y=1560 if t>6.3 else 2300-740*ss(5.0,6.3,t)
    if t>7.3:y-=1900*(t-7.3)**1.6
    o='#1c2340';c.drawLine(x,-60,x,y-60,P(o,stroke=52));c.drawLine(x,-60,x,y-60,P('#aeb6c8',stroke=34));c.drawLine(x-7,-60,x-7,y-60,P('#eef2f8',stroke=7))
    for k in range(12):
        q=y-160-k*190
        if q>-60:c.drawRect(skia.Rect.MakeXYWH(x-28,q,56,34),P(o));c.drawRect(skia.Rect.MakeXYWH(x-22,q+6,44,22),P('#e8a23a'))
    p=skia.Path();p.moveTo(x-52,y-76);p.lineTo(x+52,y-76);p.lineTo(x+40,y+6);p.lineTo(x,y+54);p.lineTo(x-40,y+6);p.close();c.drawPath(p,P(o,stroke=16));c.drawPath(p,P('#e8293b'))
    for j in(-1,0,1):c.drawLine(x-34+34*(j+1)*.5+j*10,y-66,x+j*26,y+8,P('#8a1420',stroke=8))
    return y
def gem(c,x,y,s,rot,co,t,k):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.drawCircle(0,10,110,P(co,.4,blur=30))
    V=[(-70,-14),(-40,-52),(40,-52),(70,-14),(0,74)];p=skia.Path();p.moveTo(*V[0]);[p.lineTo(*v) for v in V[1:]];p.close();c.drawPath(p,P('#1c2340',stroke=16));c.drawPath(p,P(co))
    for a,b,f,g in(((-70,-14),(-22,-14),(0,74),.55),((-22,-14),(22,-14),(0,74),.85),((-40,-52),(-22,-14),(0,-52),.7),((40,-52),(22,-14),(0,-52),.4)):
        q=skia.Path();q.moveTo(*a);q.lineTo(*b);q.lineTo(*f);q.close();c.drawPath(q,P('#ffffff',g))
    c.drawLine(-70,-14,70,-14,P('#1c2340',.5,stroke=4));z=max(0,math.sin(t*5+k*1.7))**3;c.drawLine(44-34*z,-44,44+34*z,-44,P('#ffffff',z,stroke=7));c.drawLine(44,-44-34*z,44,-44+34*z,P('#ffffff',z,stroke=7));c.restore()
def deep(c,t):
    r=random.Random(7)
    for k in range(70):blob(c,random.Random(k),r.uniform(-20,W+20),scroll(r.uniform(0,2700),t,820,2700),r.uniform(40,120),r.choice(['#5c4d70','#3a2e4c','#6e5a80','#2e2440']))
    shaft(c,t,820,'#120c1c','#1c1428',.5)
    for k in range(15):
        x=r.choice([r.uniform(40,230),r.uniform(850,1040),r.uniform(40,1040)]);gem(c,x,scroll(k*180,t,820,2700),r.uniform(.6,1.15),r.uniform(-30,30)+14*math.sin(t*2+k),r.choice(['#9fe8ff','#cfeaff','#7fc8ff','#ffe6a0']),t,k)
def mantle(c,t):            # roche qui coule
    for k in range(15):
        y=((k*190-620*t)%2850)-350;p=skia.Path();p.moveTo(-40,y)
        for x in range(-40,W+41,30):p.lineTo(x,y+70*math.sin(x*.005+k*1.7+t*.8)+22*math.sin(x*.013-t+k))
        for x in range(W+40,-41,-30):p.lineTo(x,y+120+60*math.sin(x*.006+k*2.3-t*.6))
        p.close();c.drawPath(p,P(['#ff7a35','#d8421a','#ffab4a','#7a1c0e'][k%4],.75))
    shaft(c,t,620,'#2a0806','#4a100a',.32)
def nails(c,t):             # main dont les ongles poussent, face au tapis de roche
    k=1-(1-cl((t-14.2)/.45))**3;x,y=810,1600+700*(1-k);g=ss(14.8,17.6,t);o='#1c2340';c.save();c.translate(x,y);c.rotate(-8)
    F=[(-130,-90,40),(-48,-150,44),(42,-160,44),(128,-110,40)]
    for w,co in((18,o),(0,'#ffb98f')):
        for a,b,z in F:c.drawLine(a,60,a,b,P(co,stroke=2*z-10+w))
        c.drawLine(-120,150,-225,40,P(co,stroke=74+w));c.drawRoundRect(skia.Rect.MakeLTRB(-176-w/2,20-w/2,172+w/2,420),80,80,P(co))
    for a,b,z in F:
        q=skia.Rect.MakeLTRB(a-25,b-38-62*g,a+25,b+20);c.drawRoundRect(q,22,22,P(o,stroke=10));c.drawRoundRect(q,22,22,P('#ff6f91'));c.drawLine(a-9,b-20-52*g,a-9,b,P('#ffffff',.6,stroke=7))
    c.restore()
def iron(c,t):              # fer liquide
    for k in range(14):
        y=((k*200-900*t)%2800)-350;p=skia.Path();p.moveTo(-40,y)
        for x in range(-40,W+41,24):p.lineTo(x,y+54*math.sin(x*.008+k*1.7+t*3.2)+24*math.sin(x*.021-t*4+k))
        for x in range(W+40,-41,-24):p.lineTo(x,y+100+50*math.sin(x*.009+k*2.3-t*2.6))
        p.close();c.drawPath(p,P(['#ffd23f','#ff7a1a','#fff0a0','#e0480c'][k%4],.72))
    r=random.Random(4)
    for k in range(30):x=r.uniform(0,W);y=H-((r.uniform(0,H)+r.uniform(500,1300)*t)%H);c.drawCircle(x+20*math.sin(t*3+k),y,r.uniform(5,20),P('#fff6c8',.7))
def field(c,x,y,t,a):       # lignes du champ magnetique
    for k,(w,h) in enumerate(((210,250),(330,400),(450,560))):
        for s in(-1,1):
            p=skia.Path();pts=[]
            for j in range(49):u=j/48*math.pi;pts.append((x+s*w*math.sin(u)**1.0*(1+.03*math.sin(t*4+k)),y-h*math.cos(u)))
            p.moveTo(*pts[0]);[p.lineTo(*q) for q in pts[1:]]
            c.drawPath(p,P('#2a5cff',.5*a,stroke=26,blur=10));c.drawPath(p,P('#dff4ff',a,stroke=9))
            for m in range(3):
                j=int(((t*.55+m/3+k*.1)%1)*47);X,Y=pts[j];X2,Y2=pts[j+1];c.save();c.translate(X,Y);c.rotate(math.degrees(math.atan2(Y2-Y,X2-X)));q=skia.Path();q.moveTo(26,0);q.lineTo(-18,-22);q.lineTo(-18,22);q.close();c.drawPath(q,P('#1c2340',a,stroke=8));c.drawPath(q,P('#7fd8ff',a));c.restore()
def compass(c,x,y,R,t):
    c.drawCircle(x,y,R+12,P('#1c2340'));c.drawCircle(x,y,R+2,P('#c9cbd8'));c.drawCircle(x,y,R-14,P('#ffffff'));text(c,'N',46,y-R*.5,'#1c2340',1,x=x,box=None) if 0 else None
    for k in range(12):a=k*math.pi/6;c.drawLine(x+R*.72*math.cos(a),y+R*.72*math.sin(a),x+R*.82*math.cos(a),y+R*.82*math.sin(a),P('#1c2340',stroke=6))
    c.save();c.translate(x,y);u=max(0,t-18.4);c.rotate(200*math.exp(-1.4*u)*math.cos(5*u))
    for s,co in((-1,'#e8293b'),(1,'#1c2340')):q=skia.Path();q.moveTo(-20,0);q.lineTo(0,s*R*.66);q.lineTo(20,0);q.close();c.drawPath(q,P(co))
    c.restore();c.drawCircle(x,y,9,P('#ffd23f'))
def crystal(c,t):           # fer solide : facettes
    sp=520;h=210;n0=int(sp*t//h)
    for k in range(-2,13):
        for j in range(-1,7):
            r=random.Random((k+n0)*31+j);x=j*200+((k+n0)%2)*100;y=k*h-(sp*t%h);pk=(x+r.uniform(50,150),y+r.uniform(60,150));V=[(x,y),(x+200,y),(x+200,y+h),(x,y+h)]
            for m in range(4):
                q=skia.Path();q.moveTo(*V[m]);q.lineTo(*V[(m+1)%4]);q.lineTo(*pk);q.close();z=.5+.5*math.sin(t*1.6+r.random()*6+m*1.5);c.drawPath(q,P(mix(['#fff2c4','#f0b850','#c27a24','#ffd98a'][m],'#ffffff',.3*z)));c.drawPath(q,P('#9a5a18',.35,stroke=4))
    shaft(c,t,sp,'#6a3a10','#8a5218',.22)
def pulls(c,x,y,t):         # attire de tous les cotes : fleches vers l'exterieur
    for j in range(8):
        a=j*math.tau/8+math.tau/16
        u=(t*.9)%1;q0=300+90*u;c.save();c.translate(x+q0*math.cos(a),y+q0*math.sin(a));c.rotate(math.degrees(a))
        q=skia.Path();q.moveTo(0,-26);q.lineTo(60,-26);q.lineTo(60,-58);q.lineTo(120,0);q.lineTo(60,58);q.lineTo(60,26);q.lineTo(0,26);q.close();z=math.sin(math.pi*u);c.drawPath(q,P('#1c2340',z,stroke=14));c.drawPath(q,P('#e8293b',z));c.restore()
def scale0(c,x,y,t):        # balance qui flotte : 0 kg
    c.save();c.translate(x,y);c.rotate(10*math.sin(t*1.4));b=skia.Rect.MakeLTRB(-130,-70,130,70);c.drawRoundRect(b,34,34,P('#1c2340',stroke=16));c.drawRoundRect(b,34,34,P('#7fd8ff'));c.drawRoundRect(skia.Rect.MakeLTRB(-88,-44,88,44),16,16,P('#121735'))
    f=skia.Font(BLK,64);s='0 kg';c.drawString(s,-f.measureText(s)/2,23,f,P('#a6ffe0'));c.restore()
def saturn(c,x,y,R,t):
    c.save();c.translate(x,y);c.rotate(-18)
    def ring(top):
        c.save();c.clipRect(skia.Rect.MakeLTRB(-3*R,-3*R if top else 0,3*R,0 if top else 3*R))
        for q,co,w in((1.55,'#c9a56a',.16),(1.85,'#f1dcae',.26)):c.drawOval(skia.Rect.MakeLTRB(-q*R,-q*R*.3,q*R,q*R*.3),P(co,stroke=w*R))
        c.restore()
    ring(True);c.drawCircle(0,0,R,P('#e9c27c'));c.save();q=skia.Path();q.addCircle(0,0,R);c.clipPath(q,skia.ClipOp.kIntersect,True)
    for k,co in enumerate(('#f6e0b0','#cf9e58','#f1d298')):c.drawRect(skia.Rect.MakeXYWH(-R,-R*.7+k*R*.5,2*R,R*.22),P(co))
    c.restore();ring(False);c.restore()
# temps, profondeur km, temperature C
KK=[(3.6,0,15),(6.4,12,180),(7.4,12,180),(9.6,150,1100),(12.8,200,1300),(17.6,2880,3700),(18.6,2950,4500),(22.6,5100,5000),(23.6,5200,5200),(27.0,6300,5400),(28.0,6370,5400),(40,6370,5400)]
def hud(c,t):
    a=ss(3.7,4.1,t)*(1-ss(32.2,32.5,t))
    if a<=0:return
    for p,q in zip(KK,KK[1:]):
        if p[0]<=t<=q[0]:k=ss(p[0],q[0],t);d,T_=(p[n]*(1-k)+q[n]*k for n in(1,2))
    d=round(d) if d<100 else round(d,-1);T_=round(T_,-1) if T_<500 else round(T_,-2)
    zone='la croûte' if d<35 else 'le manteau' if t<17.8 else 'le noyau liquide' if t<22.8 else 'le noyau solide' if t<27.8 else 'le centre'
    c.drawRoundRect(skia.Rect.MakeXYWH(90,150,900,214),40,40,P('#0b0d1e',.84*a))
    f=skia.Font(BLK,104);s=('≈ −' if d>=100 else '−' if d else '')+fr(d)+' km';c.drawString(s,540-f.measureText(s)/2,262,f,P('#ffffff',a))
    g=skia.Font(BLD,50);s1='≈ '+fr(T_)+'\u00a0°C';c.drawString(s1,330-g.measureText(s1)/2,334,g,P('#ffb35c',a));c.drawString(zone,725-g.measureText(zone)/2,334,g,P('#ffe27a',a))
CAP=[(0,3.45,['TU TOMBES AU','CENTRE DE LA TERRE'],'(et tu vas ressortir de l’autre côté)'),
(4.1,8.2,['LE TROU LE PLUS','PROFOND : 12 KM'],'forage de Kola, large de 23 cm'),
(8.9,12.8,['ICI NAISSENT','LES DIAMANTS'],'à plus de 150 km sous tes pieds'),
(13.5,17.6,['LA ROCHE','COULE'],'à la vitesse où poussent tes ongles'),
(18.3,22.6,['UN OCÉAN DE','FER LIQUIDE'],'il fait marcher ta boussole'),
(23.3,27.4,['5 400 °C, ET','C’EST SOLIDE'],'la pression empêche le fer de fondre'),
(28.1,32.4,['TU NE PÈSES','PLUS RIEN'],'la Terre t’attire de tous les côtés'),
(32.9,35.1,['38 MINUTES','POUR TRAVERSER'],'un calcul, sans compter l’air'),
(35.1,37.9,['TU VOUDRAIS','RESSORTIR OÙ ?'],'dis ton pays en commentaire')]
ep.CAP=CAP
def frame(c,t):
    i=seg(t);sx=sy=0
    for q in T[1:]:
        e=math.exp(-6*abs(t-q));sx+=14*e*math.sin(t*70);sy+=14*e*math.cos(t*83)
    if i==5:sx+=5*math.sin(t*61);sy+=5*math.cos(t*73)
    c.drawRect(skia.Rect.MakeWH(W,H),P('#ffffff',sh=lin(0,H,list(SK[i]))));c.save();c.translate(sx,sy)
    ax,ay,sc=540+26*math.sin(t*1.3),1130+22*math.sin(t*2.1),1.3;mood='panic';tint=glow=None;at=t;rot=0
    if i==0:
        u=cl((t-.25)/3.35);surface(c,GY-2300*u**2.2,t);ax,ay,sc=540,1080+60*ss(.3,3,t),1.0;mood='wow' if t<1.9 else 'panic';lines(c,t,'#ffffff',.5*ss(.6,1.6,t))
    if i==1:crust(c,t);dy=drill(c,t);ax,sc=640+20*math.sin(t*1.3),1.15;mood='wow' if 5.9<t<7.4 else 'panic'
    if i==2:deep(c,t);mood='wow';glow=('#9fe8ff',.35)
    if i==3:mantle(c,t);ax,ay,sc=400+20*math.sin(t*1.3),1100,1.1;at=t*.55;tint=('#ff8a3a',.3);mood='flat' if t>15.4 else 'wow'
    if i==4:iron(c,t);ay=1180+20*math.sin(t*2);field(c,540,ay-20,t,ss(19.0,20.2,t));sc=1.0;tint=('#ffb347',.3);mood='panic' if t<20 else 'wow'
    if i==5:crystal(c,t);tint=('#ffb347',.35);glow=('#ffffff',.5);sc=1.2
    if i==6:
        for k in range(7):rr=(k/7+t*.35)%1;c.drawCircle(540,1160,60+rr*1300,P('#ffffff',.6*(1-rr),stroke=24))
        c.drawCircle(540,1160,420,P('#ffffff',.9,blur=120));pulls(c,540,1180,t);ax,ay,sc=540,1180+14*math.sin(t*1.5),.85;rot=ss(28.2,32.3,t)*360;at=t*.45;mood='cool' if t>29.3 else 'wow'
    if i==7:
        surface(c,GY,t-38);k=1-(1-cl((t-32.7)/1.0))**2;ax,ay,sc=540,1900-860*k,1.0
        if k==1:ay=1040+10*math.sin((t-33.7)*2)*(1-ss(37.2,37.7,t))
        ay+=40*ss(37.3,38,t);mood='cool' if t<37.2 else 'wow'
    c.save();c.translate(ax,ay);c.rotate(rot);c.translate(-ax,-ay)
    at=at if i!=7 else t-38
    astro(c,ax,ay,sc,at,mood,tint,glow);c.restore()
    if i==3:nails(c,t)
    if i==4:k=1-(1-cl((t-18.3)/.4))**3;compass(c,870,1640+500*(1-k),120,t)
    if i==6:k=ss(28.4,29.4,t);scale0(c,830-30*math.sin(t),2050-420*k+20*math.sin(t*1.7),t)
    if i==7:
        k=(1-(1-cl((t-34.4)/.5))**3)*(1-ss(37.3,37.7,t));y=1700+420*(1-k);c.drawRoundRect(skia.Rect.MakeXYWH(150,y-85,780,170),85,85,P('#0b0d1e',.94));saturn(c,275,y,44,t);text(c,'DEMAIN : SATURNE',66,y+23,'#ffd98a',1,maxw=520,x=635)
    for j in range(1,8):
        u=(t-T[j]+.3)/.6
        if 0<u<1:deck(c,H+1300-(H+2600)*u,COL[j],j)
    c.restore();c.drawRect(skia.Rect.MakeWH(W,H),P('#000000',sh=rad(540,960,1250,['#000000']*3,[0,0,.3],[0,.6,1])))
    hud(c,t);caps(c,t)
def story(c):
    c.drawRect(skia.Rect.MakeWH(W,H),P('#ffffff',sh=lin(0,H,list(SK[0]))));surface(c,1320,1);astro(c,540,1010,1.05,.4,'wow')
    text(c,'TU SAUTES',150,350);text(c,'DANS LE TROU ?',130,500,'#ffd23f')
if __name__=='__main__':
    if sys.argv[1]=='still':
        for q in sys.argv[2:]:
            s=surf();frame(s.getCanvas(),float(q));s.makeImageSnapshot().save(f's_{float(q):05.1f}.png')
        s=surf();story(s.getCanvas());s.makeImageSnapshot().save('story.png')
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgba -s {W}x{H} -r {FPS} -i - -c:v libx264 -threads 1 -crf 19 -preset veryfast -pix_fmt yuv420p tmp_{o}'.split(),stdin=subprocess.PIPE);s=surf()
        for n in range(a,b):frame(s.getCanvas(),n/FPS);p.stdin.write(s.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename('tmp_'+o,o)
