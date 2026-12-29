import sys;sys.path.insert(0,'lib')
import ep
from ep import *
T=[0,3.6,8.6,14.0,20.0,27.0,33.2]
COL=[None,('#ffb84d','#c2410c'),('#ffe27a','#ff8a1f'),('#ff7a2b','#a3200d'),('#ffd3f0','#c2307a'),('#ffffff','#8fd3ff'),('#2a2f66','#12143a')]
SK=[('#070a1c','#2a1430'),('#1b0a2a','#6e1f1a'),('#ff8a1f','#c94a08'),('#e2470f','#6b0f12'),('#5c1a6e','#d8406a'),('#cfeeff','#ffffff'),('#0b0d24','#191c4a')]
def seg(t):return max(i for i in range(7) if t>=T[i])
def sun(c,cx,cy,R,t):
    c.drawCircle(cx,cy,R*1.28,P('#ff9a2e',.55,blur=90))
    for k in range(14):
        an=k*.449+.06*math.sin(t+k);L=R*(1.12+.1*math.sin(t*2.4+k*1.9));c.drawLine(cx+R*.9*math.cos(an),cy+R*.9*math.sin(an),cx+L*math.cos(an),cy+L*math.sin(an),P('#ffb03a',.8,stroke=R*.09))
    c.drawCircle(cx,cy,R,P('#ffffff',sh=rad(cx,cy,R,['#fff6c4','#ffc93a','#ff7a1a'],pos=[0,.6,1])))
    r=random.Random(4)
    for k in range(46):
        an=r.uniform(0,6.28);d=math.sqrt(r.random())*R*.93;q=r.uniform(.03,.07)*R;x,y=cx+d*math.cos(an),cy+d*math.sin(an)
        c.drawOval(skia.Rect.MakeLTRB(x-q,y-q*.45,x+q,y+q*.45),P('#fff6c4' if k%5 else '#c9480e',.4+.2*math.sin(t*3+k)))
def corona(c,t):
    for k in range(13):
        p=skia.Path();x0=-60+k*100;p.moveTo(x0,H+40)
        for j in range(1,28):y=H+40-j*78;p.lineTo(x0+70*math.sin(j*.32+t*2.2+k)+(x0-540)*j*.012,y)
        c.drawPath(p,P(['#ff7a2b','#ffc04a','#d9365e'][k%3],.30,stroke=60,blur=16));c.drawPath(p,P('#ffe9a8',.35,stroke=5))
    r=random.Random(8)
    for k in range(50):
        x=r.uniform(0,W);y=H-((r.uniform(0,H)+r.uniform(900,2000)*t)%H);c.drawCircle(x,y,r.uniform(3,8),P('#ffe9a8',.8))
def granules(c,t):
    z=.55*math.exp((t-8.6)*.26);r=random.Random(12);c.save();c.translate(540,1130);c.scale(z,z)
    g=250;n=12
    for a in range(-n,n+1):
        for b in range(-n,n+1):
            x=(a+(b%2)*.5)*g+r.uniform(-34,34);y=b*g*.86+r.uniform(-34,34);q=g*.5*r.uniform(.84,1.02)*(1+.05*math.sin(t*3+a*2+b))
            rx=r.uniform(.9,1.12);ro=r.uniform(0,90);f=r.random()
            if abs(x)*z>760 or abs(y)*z>1300:continue
            c.save();c.translate(x,y);m=7;an=[(j+r.uniform(-.25,.25))*6.283/m for j in range(m)];ln=[r.uniform(.8,1.08) for _ in range(m)]
            for f1,co,sw in((.80,mix('#ffb52e','#ffd65c',f),.42),(.42,'#ffeea0',.42)):
                p=skia.Path()
                for j in range(m):(p.lineTo if j else p.moveTo)(q*f1*ln[j]*math.cos(an[j]),q*f1*ln[j]*math.sin(an[j]))
                p.close();c.drawPath(p,P(co,stroke=q*sw));c.drawPath(p,P(co))
            c.restore()
    c.restore()
def convect(c,t):
    r=random.Random(21)
    for k in range(30):
        s=r.uniform(70,210);x=r.uniform(-40,W+40);sp=r.uniform(500,1300);per=H+700;y=per-350-((r.uniform(0,per)+sp*t)%per);co=r.choice(['#ff8a2b','#ffb347','#e8381a','#b81d12']);w=s*.14*math.sin(t*4+k)
        c.drawOval(skia.Rect.MakeLTRB(x-s+w,y-s*1.15-w,x+s-w,y+s*1.15+w),P(co,.75));c.drawOval(skia.Rect.MakeLTRB(x-s*.6,y-s*.85,x+s*.25,y-s*.05),P('#ffe0a0',.35))
def zig(seed,t,n,sp):
    r=random.Random(seed);x,y=r.uniform(100,980),r.uniform(400,1700);pts=[(x,y)]
    for _ in range(n):
        x=cl(x+r.uniform(-300,300),20,W-20);y=cl(y+r.uniform(-260,260),380,1880);pts.append((x,y))
    return pts
def photons(c,t):
    u=t-20
    for s in range(9):
        pts=zig(s+3,t,90,1);pos=(u+1)*7+s*.37;i=int(pos);f=pos-i
        cur=(pts[i][0]*(1-f)+pts[i+1][0]*f,pts[i][1]*(1-f)+pts[i+1][1]*f);tr=pts[max(0,i-6):i+1]+[cur]
        big=s==0
        for j in range(len(tr)-1):c.drawLine(*tr[j],*tr[j+1],P('#fff3a8',(j+1)/len(tr)*(.95 if big else .4),stroke=14 if big else 5))
        c.drawCircle(*cur,60 if big else 26,P('#fff3a8',.6,blur=18));c.drawCircle(*cur,24 if big else 10,P('#ffffff'))
def fusion(c,t):
    r=random.Random(31)
    for k in range(34):
        ph=(t*r.uniform(.9,1.6)+r.random())%1;x,y=r.uniform(0,W),r.uniform(380,H);s=r.uniform(60,130)
        if ph<.55:
            d=s*(1-ph/.55);a=k
            for sg,co in((1,'#ff5a3c'),(-1,'#2f7de0')):c.drawCircle(x+sg*d*math.cos(a),y+sg*d*math.sin(a),19,P('#16204a'));c.drawCircle(x+sg*d*math.cos(a),y+sg*d*math.sin(a),14,P(co))
        else:
            q=(ph-.55)/.45;c.drawCircle(x,y,s*1.5*q,P('#ffc21f',1-q,stroke=12));c.drawCircle(x,y,44*(1-q),P('#ffd84a',1-q))
def blackhole(c,cx,cy,R,t):
    c.drawCircle(cx,cy,R*1.9,P('#ff8a2b',.35,blur=50))
    for half in(0,1):
        if half:c.drawCircle(cx,cy,R*1.12,P('#ffd98a',stroke=R*.1));c.drawCircle(cx,cy,R,P('#05040c'))
        c.save();c.translate(cx,cy);c.rotate(-14);c.scale(1,.26)
        for k,(q,co) in enumerate(((2.15,'#c9400e'),(1.85,'#ff8a2b'),(1.55,'#ffd98a'))):c.drawArc(skia.Rect.MakeLTRB(-R*q,-R*q,R*q,R*q),0 if half else 180,180,False,P(co,stroke=R*.3))
        c.restore()
def ocean(c,cx,cy,R,t):
    c.drawCircle(cx,cy,R*1.12,P('#4ec3ff',.4,blur=40));c.save();q=skia.Path();q.addCircle(cx,cy,R);c.clipPath(q,skia.ClipOp.kIntersect,True)
    c.drawRect(skia.Rect.MakeLTRB(cx-R,cy-R,cx+R,cy+R),P('#bfe9ff'))
    for k,co in enumerate(('#3fb2ec','#1f7fc4','#125390','#0a2f5e','#04142e')):
        y=cy-R*.45+k*R*.3;p=skia.Path();p.moveTo(cx-R,cy+R);p.lineTo(cx-R,y)
        for j in range(25):p.lineTo(cx-R+2*R*j/24,y+R*.05*math.sin(j*.8+t*(3-k*.4)+k))
        p.lineTo(cx+R,cy+R);p.close();c.drawPath(p,P(co))
    ax,ay=cx+R*.1,cy+R*.62;c.drawCircle(ax+R*.32,ay-R*.2,R*.13,P('#d8ff7a',.9,blur=12));c.drawCircle(ax+R*.32,ay-R*.2,R*.06,P('#f4ffd0'));c.restore()
KK=[(3.6,1500000,1.5e6),(8.2,2000,1.2e6),(8.9,0,5500),(13.7,0,5500),(16.6,-100000,8e5),(19.6,-200000,2e6),(26.6,-400000,5e6),(29.6,-696000,15e6),(40,-696000,15e6)]
def big(v):
    if v>=1e6:s=f'{v/1e6:.1f}'.replace('.',',').replace(',0','');return s+(' millions °C' if v>=2e6 else ' million °C')
    return fr(round(v,-2 if v<1e5 else -4))+' °C'
def hud(c,t):
    a=ss(3.7,4.1,t)*(1-ss(33.0,33.2,t))
    if a<=0:return
    for p,q in zip(KK,KK[1:]):
        if p[0]<=t<=q[0]:
            k=ss(p[0],q[0],t);d=p[1]*(1-k)+q[1]*k;v=math.exp(math.log(p[2])*(1-k)+math.log(q[2])*k)
    d=round(d,-3);c.drawRoundRect(skia.Rect.MakeXYWH(90,150,900,214),40,40,P('#0b0d1e',.8*a))
    f=skia.Font(BLK,104);s=('+' if d>0 else '−' if d<0 else '')+fr(abs(d))+' km';c.drawString(s,540-f.measureText(s)/2,262,f,P('#ffffff',a))
    g=skia.Font(BLD,54);s='≈ '+big(v);c.drawString(s,540-g.measureText(s)/2,334,g,P('#ffc75c',a))
CAP=[(0,3.45,['TU TOMBES','DANS LE SOLEIL'],'(et ça chauffe avant d’arriver)'),
(4.3,8.4,['PLUS CHAUD','QUE LA SURFACE'],'tu n’es que dans la couronne'),
(9.2,13.8,['DES BULLES','GÉANTES'],'chacune : environ 1 000 km'),
(14.5,19.8,['ÇA BOUT SUR','200 000 KM'],'tu traverses la zone de convection'),
(20.6,26.8,['LA LUMIÈRE','EST PIÉGÉE'],'elle met des milliers d’années à sortir'),
(27.7,30.4,['LE CŒUR'],'15 millions de degrés'),
(30.4,33.1,['C’EST ICI QUE NAÎT','LA LUMIÈRE DU JOUR'],None),
(33.7,38.1,['TU TOMBES OÙ','ENSUITE ?'],'réponds en commentaire')]
ep.CAP=CAP
def frame(c,t):
    i=seg(t);sx=sy=0
    for q in T[1:]:
        e=math.exp(-6*abs(t-q));sx+=14*e*math.sin(t*70);sy+=14*e*math.cos(t*83)
    if i==5:sx+=4*math.sin(t*61);sy+=4*math.cos(t*73)
    c.drawRect(skia.Rect.MakeWH(W,H),P('#ffffff',sh=lin(0,H,list(SK[i]))));c.save();c.translate(sx,sy)
    ax,ay,sc=540+26*math.sin(t*1.3),1130+22*math.sin(t*2.1),1.3;mood='panic';tint=glow=None
    if i in(0,6):
        r=random.Random(1)
        for k in range(110):c.drawCircle(r.uniform(0,W),r.uniform(0,H),r.uniform(1,3.6),P('#ffffff',.4+.5*abs(math.sin(t*2+k))))
    if i==0:
        u=t/3.6;R=560+2300*u**3;sun(c,540,1500+R*.42-240*u,R,t);ay=1000+90*u;sc=1.25-.25*u;lines(c,t,'#ffd98a',.35);mood='cool' if t<1.9 else 'panic'
    if i==1:corona(c,t);mood='wow';tint=('#ffb347',.18)
    if i==2:granules(c,t);tint=('#ffd98a',.2);mood='panic';sc=1.25
    if i==3:convect(c,t);tint=('#ff7a2b',.25);ax+=60*math.sin(t*2.7);lines(c,t,'#ffe0a0',.35)
    if i==4:photons(c,t);mood='dark' if t<23.6 else 'flat';tint=('#ff9ad0',.18)
    if i==5:fusion(c,t);mood='wow' if t<30.4 else 'cool'
    if i==6:
        k=1-(1-cl((t-33.3)/.5))**3;blackhole(c,290-500*(1-k),1290,125,t);ocean(c,800+500*(1-k),1290,190,t)
        text(c,'TROU NOIR',74,1580,'#ffd23f',k,maxw=430,x=290);text(c,'OCÉAN',74,1580,'#7fd8ff',k,maxw=430,x=800)
        ax,ay,sc,mood=540+16*math.sin(t*2),960,.8,'wow'
    if i==5:c.drawCircle(ax,ay-20,300,P('#ffffff',.85,blur=60))
    astro(c,ax,ay,sc,t,mood,tint,glow)
    if i in(2,3,4,5) and mood!='cool':   # sweat
        for k in range(4):
            ph=(t*1.7+k*.25)%1;c.drawCircle(ax+(-1)**k*(120+50*ph),ay-190-130*ph,13*(1-ph)+3,P('#6fd0ff',1-ph))
    for j in range(1,7):
        u=(t-T[j]+.3)/.6
        if 0<u<1:deck(c,H+1300-(H+2600)*u,COL[j],j)
    c.restore();c.drawRect(skia.Rect.MakeWH(W,H),P('#000000',sh=rad(540,960,1250,['#000000']*3,[0,0,.4 if i!=5 else .12],[0,.6,1])))
    hud(c,t);caps(c,t)
def story(c):
    c.drawRect(skia.Rect.MakeWH(W,H),P('#fff',sh=None) if 0 else P('#ffffff',sh=lin(0,H,['#070a1c','#1a1f45'])));r=random.Random(1)
    for k in range(120):c.drawCircle(r.uniform(0,W),r.uniform(0,H),r.uniform(1,3.6),P('#ffffff',.8))
    jupiter(c,540,2050,820,.5);astro(c,540,1220,1.15,.4,'panic')
    text(c,'JUPITER',190,430,'#ffd23f');text(c,'N’A PAS DE SOL',120,570);text(c,'vrai ou faux ?',70,690,'#0b0d1e',1,BLD,box='#ffffff')
    text(c,'la réponse est dans ma vidéo',58,1590,'#0b0d1e',1,BLD,box='#ffd23f')
if __name__=='__main__':
    if sys.argv[1]=='still':
        for q in sys.argv[2:]:
            s=surf();frame(s.getCanvas(),float(q));s.makeImageSnapshot().save(f's_{float(q):05.1f}.png')
        s=surf();story(s.getCanvas());s.makeImageSnapshot().save('story-jupiter.png')
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgba -s {W}x{H} -r {FPS} -i - -c:v libx264 -threads 1 -crf 19 -preset veryfast -pix_fmt yuv420p tmp_{o}'.split(),stdin=subprocess.PIPE);s=surf()
        for n in range(a,b):frame(s.getCanvas(),n/FPS);p.stdin.write(s.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename('tmp_'+o,o)
