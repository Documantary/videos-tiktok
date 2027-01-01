import sys;sys.path.insert(0,'lib')
import ep
from ep import *
T=[0,4.4,9.2,14.0,18.8,24.6,30.0,34.2]
COL=[None,('#fff3cf','#e9b766'),('#fff0c4','#e2a552'),('#e9c873','#a8742c'),('#d98a3c','#8a4518'),('#e07a2c','#7a3210'),('#f0a04a','#8a3c12'),('#fff0c4','#d9964a')]
SK=[('#070a1c','#2a1a3a'),('#f7e2ad','#d99a4c'),('#8fc4d8','#f6dfa6'),('#b98a3a','#6b4418'),('#b9652a','#6b2a10'),('#d9822f','#f2b45a'),('#d9822f','#f2b45a'),('#8fc4d8','#f6dfa6')]
def seg(t):return max(i for i in range(8) if t>=T[i])
def venus(c,cx,cy,R,t):
    c.drawCircle(cx,cy,R*1.04,P('#ffd98a',.45,blur=50));c.save();q=skia.Path();q.addCircle(cx,cy,R);c.clipPath(q,skia.ClipOp.kIntersect,True);c.drawCircle(cx,cy,R,P('#f3cf8a'))
    for k in range(9):
        y=cy-R+R*.24*k;p=skia.Path();up=[(cx-R+2*R*j/40,y+R*.045*math.sin(j*.35+k*2+t*1.6)+R*.02*math.sin(j*.8-t*2+k)) for j in range(41)]
        p.moveTo(*up[0]);[p.lineTo(*u) for u in up[1:]];[p.lineTo(x,yy+R*(.1+.04*math.sin(x*.01+k))) for x,yy in reversed(up)];p.close();c.drawPath(p,P(['#d98a3c','#fbe6b8','#c9752f','#f8dca0'][k%4],.75))
    c.drawCircle(cx,cy,R,P('#000000',sh=rad(cx-R*.35,cy-R*.4,R*1.6,['#ffffff','#1a0a18','#0a0514'],[.15,.05,.75],[0,.5,1])));c.restore()
def streaks(c,t,a,n=34):
    r=random.Random(4)
    for k in range(n):
        L=r.uniform(140,420);sp=r.uniform(2300,4200);x=(r.uniform(0,3000)+sp*t)%(W+900)-450;y=r.uniform(0,H)+14*math.sin(t*5+k);c.drawLine(x,y,x+L,y+10,P('#ffffff',a*r.uniform(.3,1),stroke=r.uniform(3,8)))
def sideclouds(c,t,cols,n,sp,s0,a,seed):
    r=random.Random(seed)
    for k in range(n):x=(r.uniform(0,2000)+sp*r.uniform(.8,1.2)*t)%2100-500;cloud(c,k,x,r.uniform(380,H+60),s0*r.uniform(.7,1.2),cols,a,3)
def drops(c,t,a,n=70):
    r=random.Random(6)
    for k in range(n):
        x=r.uniform(0,W);s=r.uniform(.7,1.6);y=(r.uniform(0,2400)+r.uniform(1000,1700)*t)%(H+500)-60
        e=ss(1350,1650,y+60*math.sin(k))
        if e<1:
            p=skia.Path();p.moveTo(x,y-46*s);p.cubicTo(x+6*s,y-20*s,x+15*s,y-8*s,x+15*s,y+6*s);p.cubicTo(x+15*s,y+26*s,x-15*s,y+26*s,x-15*s,y+6*s);p.cubicTo(x-15*s,y-8*s,x-6*s,y-20*s,x,y-46*s);p.close()
            c.drawPath(p,P('#4a5a10',a*(1-e),stroke=7));c.drawPath(p,P('#d8f04a',a*(1-e)));c.drawCircle(x-5*s,y+6*s,3.5*s,P('#ffffff',a*(1-e)))
        if 0<e:c.drawCircle(x+18*math.sin(t*4+k),1560-90*((t*1.3+k*.37)%1),34+50*((t*1.3+k*.37)%1),P('#fff4d8',.28*a*(1-((t*1.3+k*.37)%1)),blur=16))
def haze(c,t,a):
    for k in range(13):
        y=((k*190-130*t)%(H+500))-250;p=skia.Path();p.moveTo(-40,y)
        for x in range(-40,W+41,30):p.lineTo(x,y+34*math.sin(x*.005+k*1.7+t*.9))
        for x in range(W+40,-41,-30):p.lineTo(x,y+80+30*math.sin(x*.006+k*2.3-t*.7))
        p.close();c.drawPath(p,P(['#ffcf7a','#ff9a4a','#5a1e0a'][k%3],a))
def ground(c,fy,t):
    c.drawCircle(540,fy-40,620,P('#ffe08a',.35,blur=150));r=random.Random(11)
    for co,dy,amp in(('#a85420',-120,60),('#8a4018',-50,34)):
        p=skia.Path();p.moveTo(-40,H+80)
        for x in range(-40,W+41,20):p.lineTo(x,fy+dy+amp*math.sin(x*.006+dy)+amp*.4*math.sin(x*.017+dy))
        p.lineTo(W+40,H+80);p.close();c.drawPath(p,P(co))
    c.drawRect(skia.Rect.MakeLTRB(-40,fy,W+40,H+80),P('#ffffff',sh=lin(fy,H,['#b5642a','#4a1f0c'])))
    for k in range(34):
        y=fy+30+(k//4)*62+r.uniform(-12,12);z=.5+(y-fy)/500;x=(k%4)*300+r.uniform(-60,140);w=r.uniform(90,170)*z;h=26*z;p=skia.Path();p.moveTo(x-w,y);p.lineTo(x-w*.6,y-h);p.lineTo(x+w*.5,y-h*1.1);p.lineTo(x+w,y-h*.1);p.lineTo(x+w*.5,y+h);p.lineTo(x-w*.7,y+h*.8);p.close()
        c.drawPath(p,P('#3a180a',.75,stroke=8));c.drawPath(p,P(mix('#c9783a','#8a4620',r.random())))
def heat(c,t,fy,a):
    for k in range(9):
        p=skia.Path();x0=60+k*120;u=(t*.6+k*.29)%1
        for j in range(16):
            y=fy-60-520*u-j*12;X=x0+16*math.sin(j*.7+t*5+k);p.moveTo(X,y) if j==0 else p.lineTo(X,y)
        c.drawPath(p,P('#fff0c0',a*math.sin(math.pi*u),stroke=10))
def lead(c,x,y,k,t):       # lingot de plomb qui fond
    c.save();c.translate(x,y);o='#1c2340';h=150*(1-.72*k);w=150+34*k;pw=170+150*k
    c.drawOval(skia.Rect.MakeLTRB(-pw,-22-10*k,pw,34+14*k),P(o,ss(0,.15,k),stroke=14));c.drawOval(skia.Rect.MakeLTRB(-pw,-22-10*k,pw,34+14*k),P('#9aa6b8',ss(0,.15,k)))
    p=skia.Path();p.moveTo(-w,10);p.lineTo(-w*.74,-h);n=12
    for j in range(n+1):u=j/n;p.lineTo(-w*.74+1.48*w*u,-h+k*16*math.sin(u*9+t*4))
    p.lineTo(w,10);p.close();c.drawPath(p,P(o,stroke=16));c.drawPath(p,P('#7f8ca3'));c.drawPath(p,P('#dfe6f0',.5*k,sh=None))
    c.drawOval(skia.Rect.MakeLTRB(-pw*.7,-6,-pw*.2,10),P('#ffffff',.5*k));c.restore();text(c,'PLOMB',58,y-h*.28,'#ffffff',1-ss(.25,.5,k),x=x)
def lander(c,x,y,s,t,dead):    # sonde posee : sphere, disque, anneau d'appui
    c.save();c.translate(x,y);c.scale(s,s);o='#1c2340'
    def sh(p,co,w=14):c.drawPath(p,P(o,stroke=w));c.drawPath(p,P(co))
    for a,b in((-70,-105),(0,0),(70,105)):c.drawLine(a,-70,b,-14,P(o,stroke=24));c.drawLine(a,-70,b,-14,P('#c9cbd8',stroke=11))
    p=skia.Path();p.addRoundRect(skia.Rect.MakeLTRB(-140,-22,140,20),21,21);sh(p,'#8f97ab')
    p=skia.Path();p.addRect(skia.Rect.MakeLTRB(-34,-330,34,-200));sh(p,'#c9cbd8');c.drawLine(50,-250,92,-400,P(o,stroke=18));c.drawLine(50,-250,92,-400,P('#c9cbd8',stroke=7))
    p=skia.Path();p.addCircle(0,-140,98);sh(p,'#f4f1ea');c.drawRect(skia.Rect.MakeLTRB(-94,-152,94,-128),P('#e8a23a'));c.drawCircle(-32,-176,20,P('#121735'));c.drawCircle(-38,-182,6,P('#ffffff'))
    p=skia.Path();p.addRoundRect(skia.Rect.MakeLTRB(-150,-262,150,-236),13,13);sh(p,'#dfe3ee')
    if not dead and (t*3)%1<.55:c.drawCircle(92,-404,15,P('#ff3b3b'));c.drawCircle(92,-404,36,P('#ff3b3b',.5,blur=14))
    elif dead:c.drawCircle(92,-404,14,P('#5a5f70'))
    c.restore()
    if dead:
        for k in range(5):u=(t*.7+k/5)%1;c.drawCircle(x+30*math.sin(k+t*2),y-330*s-320*u,24+60*u,P('#4a2a1c',.5*(1-u),blur=14))
def earth(c,cx,cy,R,t):      # Terre en coupe
    for q,co in((1,'#2f8fd8'),(.9,'#9a5a34'),(.84,'#d9602a'),(.55,'#ff9a2e'),(.27,'#fff0b0')):c.drawCircle(cx,cy,R*q,P(co))
    c.drawCircle(cx,cy,R,P('#cdefff',stroke=6))
def chips(c,t,y,good=None,a0=0):
    for j,(l,s) in enumerate((('A','2 min'),('B','2 h'),('C','2 jours'))):
        k=cl((t-a0-.12*j)/.18);x=210+330*j;z=1+.25*(1-k)**2
        if k<=0:continue
        c.save();c.translate(x,y);c.scale(z,z);c.drawRoundRect(skia.Rect.MakeLTRB(-152,-74,152,74),40,40,P('#0b0d1e',k));c.drawRoundRect(skia.Rect.MakeLTRB(-144,-66,144,66),34,34,P('#ffffff',k))
        c.drawCircle(-88,0,46,P('#e8293b',k));f=skia.Font(BLK,62);c.drawString(l,-88-f.measureText(l)/2,22,f,P('#ffffff',k));g=skia.Font(BLK,50)
        w=g.measureText(s)
        if w>168:g=skia.Font(BLK,50*168/w);w=168
        c.drawString(s,48-w/2,18,g,P('#0b0d1e',k));c.restore()
# temps, altitude km, temperature C, pression (x celle de la Terre)
KK=[(4.4,70,-43,.04),(8.6,60,-10,.24),(10.6,52,60,.8),(13.4,50,70,1),(18.2,25,264,15),(24.0,1,460,87),(25.0,0,467,93),(40,0,467,93)]
def hud(c,t):
    a=ss(4.5,4.9,t)*(1-ss(33.8,34.1,t))
    if a<=0:return
    for p,q in zip(KK,KK[1:]):
        if p[0]<=t<=q[0]:k=ss(p[0],q[0],t);d,T_=(p[n]*(1-k)+q[n]*k for n in(1,2));b=math.exp(math.log(p[3])*(1-k)+math.log(q[3])*k)
    c.drawRoundRect(skia.Rect.MakeXYWH(90,150,900,214),40,40,P('#0b0d1e',.82*a))
    f=skia.Font(BLK,92);s='altitude '+fr(round(d))+' km' if d>=.5 else 'AU SOL';c.drawString(s,540-f.measureText(s)/2,258,f,P('#ffffff',a))
    g=skia.Font(BLD,45);tt=round(T_) if T_>=465 else round(T_,-1);s1='≈ '+('−' if tt<0 else '')+fr(abs(tt))+'\u00a0°C';bb=('%.1f'%b).replace('.',',') if b<.95 else fr(round(b));s2='pression ≈ '+bb+' × Terre'
    c.drawString(s1,258-g.measureText(s1)/2,332,g,P('#ffb35c' if T_>30 else '#9fdcff',a));c.drawString(s2,690-g.measureText(s2)/2,332,g,P('#ffe27a',a))
CAP=[(0,4.25,['TU TOMBES','SUR VÉNUS'],'au sol, la meilleure sonde a tenu…'),
(5.0,9.0,['DES VENTS','À 360 KM/H'],'et des nuages d’acide sulfurique'),
(9.8,13.8,['ICI, TU SERAIS','PRESQUE BIEN'],'à 50 km : la pression de la Terre'),
(14.6,18.6,['IL PLEUT','DE L’ACIDE'],'il s’évapore avant de toucher le sol'),
(19.4,24.4,['TU TOMBES','AU RALENTI'],'en bas, l’air devient presque liquide'),
(25.3,29.8,['LE PLOMB FOND','TOUT SEUL'],'≈ 467 °C : le record des planètes'),
(30.6,34.0,['RÉPONSE B :','127 MINUTES'],'Venera 13, le record au sol (1982)'),
(34.5,38.1,['TU VIVRAIS DANS','SES NUAGES ?'],'dis-moi pourquoi en commentaire')]
ep.CAP=CAP
def frame(c,t):
    i=seg(t);sx=sy=0
    for q in T[1:]:
        e=math.exp(-6*abs(t-q));sx+=14*e*math.sin(t*70);sy+=14*e*math.cos(t*83)
    if i==1:sx+=5*math.sin(t*61);sy+=5*math.cos(t*73)
    c.drawRect(skia.Rect.MakeWH(W,H),P('#ffffff',sh=lin(0,H,list(SK[i]))));c.save();c.translate(sx,sy)
    ax,ay,sc=540+26*math.sin(t*1.3),1130+22*math.sin(t*2.1),1.3;mood='panic';tint=glow=None;at=t;rot=0;fy=1560
    if i==0:
        u=t/4.4;r=random.Random(1)
        for k in range(110):x,y=r.uniform(0,W),r.uniform(0,H);c.drawCircle(x,y,r.uniform(1,3.6),P('#ffffff',.4+.5*abs(math.sin(t*2+k))))
        R=620+1900*u**3;venus(c,540,1620+R*.42-200*u,R,t);lines(c,t,'#ffffff',.35);ay=1060+50*u;sc=1.1;mood='wow'
    if i==1:
        sideclouds(c,t,COL[1],8,900,.9,.8,3);streaks(c,t,.75);rot=38+8*math.sin(t*5);ax=540+70*math.sin(t*2.3);ay=1150+40*math.sin(t*3.7)
    if i==2:
        layerclouds(c,t*.45,COL[2],False);c.drawCircle(860,620,110,P('#fff6d0',.9,blur=30));mood='cool' if t>10 else 'wow';at=t*.8
        r=random.Random(3)
        for k in range(4):cloud(c,k,120+290*k,1700+30*math.sin(t+k),1.5,COL[2],.95,3)
    if i==3:
        layerclouds(c,t*.6,COL[3],False);drops(c,t,1);tint=('#d8f04a',.18);ay=1090;sc=1.2
    if i==4:
        haze(c,t,.26);at=t*.38;mood='wow' if t<21.5 else 'flat';tint=('#ff8a3a',.28);ay=1000+150*ss(18.8,24.6,t);r=random.Random(8)
        for k in range(24):x=r.uniform(0,W);y=H-((r.uniform(0,H)+r.uniform(60,160)*t)%H);c.drawCircle(x+12*math.sin(t+k),y,r.uniform(5,15),P('#ffe0a0',.45))
    if i in(5,6):ground(c,fy,t);heat(c,t,fy,.45);tint=('#ff8a3a',.22)
    if i==5:
        k=ss(26.0,29.4,t);lead(c,740,fy+80,k,t);ax,ay,sc=280,fy-150-10*abs(math.sin(t*9)),.95;mood='panic'
    if i==6:
        q=1-(1-cl((t-30)/.5))**3;lander(c,730,fy+60,1.35*(.6+.4*q),t,t>32.2);ax,ay,sc=240,fy-140+6*math.sin(t*3),.9;mood='wow' if t<32.2 else 'flat'
    if i==7:
        layerclouds(c,t*.45,COL[2],False);ax,ay,sc,mood=540+16*math.sin(t*2),1130,1.0,'cool';at=t*.8
        for j in range(4):cloud(c,j,120+290*j,1420+20*math.sin(t+j),1.4,COL[2],.95,3)
    c.save();c.translate(ax,ay);c.rotate(rot);c.translate(-ax,-ay);astro(c,ax,ay,sc,at,mood,tint,glow);c.restore()
    if i==1:sideclouds(c,t,COL[1],3,2300,1.5,.35,8)
    if i==0:chips(c,t,1520,a0=-1)
    if i==7:
        k=1-(1-cl((t-34.4)/.5))**3;y=1640+400*(1-k);c.drawRoundRect(skia.Rect.MakeXYWH(90,y-85,900,170),85,85,P('#0b0d1e',.92));earth(c,182,y,66,t);text(c,'DEMAIN : CENTRE DE LA TERRE',60,y+22,'#ffd98a',1,maxw=690,x=615)
    for j in range(1,8):
        u=(t-T[j]+.3)/.6
        if 0<u<1:deck(c,H+1300-(H+2600)*u,COL[j],j)
    c.restore();c.drawRect(skia.Rect.MakeWH(W,H),P('#000000',sh=rad(540,960,1250,['#000000']*3,[0,0,.3],[0,.6,1])))
    hud(c,t);caps(c,t)
def story(c):
    c.drawRect(skia.Rect.MakeWH(W,H),P('#ffffff',sh=lin(0,H,list(SK[2]))));layerclouds(c,1,COL[2],False)
    for j in range(4):cloud(c,j,120+290*j,1180,1.4,COL[2],.95,3)
    astro(c,540,930,1.1,.4,'cool');text(c,'TU VIVRAIS DANS',120,340);text(c,'LES NUAGES',150,490,'#ffd23f');text(c,'DE VÉNUS ?',150,640,'#ffd23f')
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
