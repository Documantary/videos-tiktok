import sys;sys.path.insert(0,'lib')
import ep
from ep import *
T=[0,3.6,8.6,13.6,18.6,24.6,30.0,34.0]
COL=[None,('#e8fbff','#4fc3ee'),('#5fc4ee','#14568f'),('#1d5f9e','#07203f'),('#12386a','#040d20'),('#1a2c5c','#050818'),('#3a4668','#0a0d1c'),('#1f6fb0','#0a2148')]
SK=[('#7fd0f5','#e6f8ff'),('#4fc8ee','#0f5fa3'),('#0f5fa3','#041a38'),('#031226','#01050e'),('#020a18','#01040b'),('#050716','#02030a'),('#04060f','#101728'),('#0a2148','#04101f')]
def seg(t):return max(i for i in range(8) if t>=T[i])
def bubbles(c,t,n,a,seed=3):
    r=random.Random(seed)
    for k in range(n):
        s=r.uniform(6,26);x=r.uniform(0,W)+18*math.sin(t*3+k);y=H+60-((r.uniform(0,H+120)+r.uniform(700,1700)*t)%(H+120))
        c.drawCircle(x,y,s,P('#dff6ff',a,stroke=4));c.drawCircle(x-s*.35,y-s*.35,s*.2,P('#ffffff',a))
def snow(c,t,n,a):      # neige marine : petits debris qui defilent
    r=random.Random(12)
    for k in range(n):
        x=r.uniform(0,W);y=H-((r.uniform(0,H)+r.uniform(260,800)*t)%H);c.drawCircle(x,y,r.uniform(1.5,5),P('#bcd6ef',a*r.uniform(.4,1)))
def rays(c,t,a):
    for k in range(7):
        x=60+k*170+40*math.sin(t*.7+k);p=skia.Path();p.moveTo(x-40,-20);p.lineTo(x+50,-20);p.lineTo(x+230+30*math.sin(t+k),1700);p.lineTo(x-40,1700);p.close()
        c.drawPath(p,P('#ffffff',1,blur=22,sh=lin(0,1700,['#ffffff','#ffffff']) if 0 else skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,1700)],[C('#ffffff',a),C('#ffffff',0)])))
def fish(c,x,y,s,d,co,t,k=0):
    c.save();c.translate(x,y);c.scale(s*d,s);w=10*math.sin(t*12+k)
    for o in(1,0):
        q=skia.Path();q.moveTo(-44,0);q.lineTo(-92,-34+w);q.lineTo(-80,w);q.lineTo(-92,34+w);q.close();b=skia.Rect.MakeLTRB(-60,-32,60,32)
        if o:c.drawPath(q,P('#0b1c3a',stroke=12));c.drawOval(b,P('#0b1c3a',stroke=12))
        else:c.drawPath(q,P(co));c.drawOval(b,P(co))
    c.drawOval(skia.Rect.MakeLTRB(-34,4,40,28),P('#ffffff',.35));c.drawCircle(32,-7,9,P('#ffffff'));c.drawCircle(35,-7,5,P('#0b1c3a'));c.restore()
def waves(c,y,t):
    for k,(co,dy) in enumerate((('#8fe0fa',0),('#3fb2ec',70),('#1f86cc',170),('#125a9c',310),('#0b3c74',480))):
        p=skia.Path();p.moveTo(-40,H+60)
        for x in range(-40,W+41,20):p.lineTo(x,y+dy+26*math.sin(x*.008+t*(3.2-k*.4)+k*1.3)+12*math.sin(x*.021-t*2.2+k))
        p.lineTo(W+40,H+60);p.close();c.drawPath(p,P(co))
def jelly(c,x,y,s,co,t,k):
    q=1+.12*math.sin(t*4+k);c.save();c.translate(x,y);c.scale(s,s);c.drawCircle(0,0,130,P(co,.45,blur=45))
    for j in range(5):
        p=skia.Path();p.moveTo(-44+22*j,10)
        for n in range(1,9):p.lineTo(-44+22*j+11*math.sin(t*5+n*.8+j+k),10+22*n)
        c.drawPath(p,P(co,.85,stroke=6))
    p=skia.Path();p.moveTo(-66*q,14);p.cubicTo(-66*q,-92/q,66*q,-92/q,66*q,14);p.quadTo(0,34,-66*q,14);p.close()
    c.drawPath(p,P(co,.75));c.drawPath(p,P('#ffffff',.9,stroke=5));c.restore()
def angler(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);lx,ly=-205+10*math.sin(t*3),-150+12*math.sin(t*4)
    c.drawCircle(lx,ly,150,P('#a6ffe0',.45,blur=50));q=skia.Path();q.moveTo(-50,-90);q.quadTo(-140,-240,lx,ly);c.drawPath(q,P('#27406e',stroke=10))
    w=16*math.sin(t*6);p=skia.Path();p.moveTo(120,0);p.lineTo(235,-80+w);p.lineTo(210,w);p.lineTo(235,80+w);p.close();c.drawPath(p,P('#1b2f57'));c.drawPath(p,P('#3e5f97',stroke=6))
    b=skia.Rect.MakeLTRB(-150,-115,150,115);c.drawOval(b,P('#1b2f57'));c.drawOval(b,P('#3e5f97',stroke=7))
    m=skia.Path();m.moveTo(-146,10);m.quadTo(-70,40,-10,16);m.quadTo(-50,96,-118,66);m.close();c.drawPath(m,P('#02050d'))
    for j in range(5):
        a=-128+25*j;z=skia.Path();z.moveTo(a-8,20+4*(j%3));z.lineTo(a+8,22+4*(j%3));z.lineTo(a,50);z.close();c.drawPath(z,P('#f4f1ea'))
    c.drawCircle(-66,-36,24,P('#f4ffd0'));c.drawCircle(-72,-36,11,P('#02050d'));c.drawCircle(lx,ly,24,P('#eafff6'));c.restore()
def snail(c,x,y,s,t):       # poisson-limace : pale, mou, longue queue
    c.save();c.translate(x,y);c.scale(s,s);c.drawCircle(-40,0,260,P('#ffb9d2',.22,blur=70))
    up=[];dn=[]
    for j in range(31):
        u=j/30;px=-200+520*u;h=96*math.sin(math.pi*min(1,.18+u*.62)**1)*(1-u)**.55*min(1,u/.16)**.5 if u<1 else 0;m=26*u*math.sin(t*5-u*5);up.append((px,m-h));dn.append((px,m+h))
    p=skia.Path();p.moveTo(*up[0]);[p.lineTo(*q) for q in up[1:]+dn[::-1]];p.close()
    c.drawPath(p,P('#1c2340',stroke=22));c.drawPath(p,P('#ffd9e4'));c.save();c.clipPath(p,skia.ClipOp.kIntersect,True);c.drawOval(skia.Rect.MakeLTRB(-170,20,220,120),P('#f59ab8',.55));c.restore()
    f=skia.Path();f.moveTo(-90,30);f.quadTo(-60,120+14*math.sin(t*8),0,96+14*math.sin(t*8));f.quadTo(-10,50,-50,24);f.close();c.drawPath(f,P('#1c2340',stroke=12));c.drawPath(f,P('#ffc2d4'))
    c.drawCircle(-146,-14,15,P('#1c2340'));c.drawCircle(-150,-18,5,P('#ffffff'));m=skia.Path();m.moveTo(-196,26);m.quadTo(-170,42,-142,30);c.drawPath(m,P('#1c2340',stroke=8));c.restore()
def press(c,x,y,t,k):       # fleches de pression tout autour
    for j in range(10):
        a=j*math.tau/10+.3;u=(t*1.5+j*.13)%1;r0=640-250*u;ca,sa=math.cos(a),math.sin(a)
        if sa<-.8:continue
        px,py=x+r0*ca,y+r0*sa*1.05
        q=skia.Path();q.moveTo(-0,-34);q.lineTo(62,-34);q.lineTo(62,-66);q.lineTo(122,0);q.lineTo(62,66);q.lineTo(62,34);q.lineTo(0,34);q.close()
        c.save();c.translate(px,py);c.rotate(math.degrees(a)+180);c.drawPath(q,P('#0b0d1e',math.sin(math.pi*u),stroke=14));c.drawPath(q,P(mix('#ffd23f','#ff5a3c',k),math.sin(math.pi*u)));c.restore()
def floor(c,y,t):
    p=skia.Path();p.moveTo(-40,H+60)
    for x in range(-40,W+41,20):p.lineTo(x,y+22*math.sin(x*.006+1)+9*math.sin(x*.02))
    p.lineTo(W+40,H+60);p.close();c.drawPath(p,P('#ffffff',sh=lin(y,H,['#b7a585','#4b4336'])));r=random.Random(7)
    for k in range(60):a=r.uniform(0,W);b=r.uniform(y+50,H);s=r.uniform(5,20);c.drawOval(skia.Rect.MakeLTRB(a-s,b-s*.4,a+s,b+s*.4),P('#3a3328',.35))
def bag(c,x,y,s,t):
    w=8*math.sin(t*2.4);c.save();c.translate(x,y);c.scale(s,s);c.rotate(-7+3*math.sin(t*1.5));o=P('#1c2340',stroke=16)
    p=skia.Path();p.moveTo(-105,120);p.quadTo(-130+w,0,-92,-70);p.lineTo(-84+w,-172);p.quadTo(-62+w,-196,-42+w,-172);p.lineTo(-34,-84);p.quadTo(0,-62,34,-84);p.lineTo(42+w,-172);p.quadTo(62+w,-196,84+w,-172);p.lineTo(92,-70);p.quadTo(130-w,0,105,120);p.quadTo(50,138,0,122);p.quadTo(-50,138,-105,120);p.close()
    c.drawPath(p,o);c.drawPath(p,P('#f7fbff'))
    for a,b in((-60,-20),(-18,14),(30,-4),(66,22)):
        q=skia.Path();q.moveTo(a,b-20);q.quadTo(a+14+w,b+30,a-4,b+84);c.drawPath(q,P('#a9bfd6',stroke=7))
    c.restore()
def venus(c,cx,cy,R,t):
    c.save();q=skia.Path();q.addCircle(cx,cy,R);c.clipPath(q,skia.ClipOp.kIntersect,True);c.drawCircle(cx,cy,R,P('#f3cf8a'))
    for k in range(6):
        y=cy-R+R*.36*k;p=skia.Path();p.moveTo(cx-R,y)
        for j in range(21):p.lineTo(cx-R+2*R*j/20,y+R*.07*math.sin(j*.6+k*2+t*2))
        for j in range(20,-1,-1):p.lineTo(cx-R+2*R*j/20,y+R*.17+R*.07*math.sin(j*.5+k+t*2))
        p.close();c.drawPath(p,P(['#d98a3c','#fbe6b8','#c56a2a'][k%3],.8))
    c.restore();c.drawCircle(cx,cy,R,P('#ffe2a0',stroke=8))
KK=[(3.6,0),(5.2,20),(8.4,200),(13.0,1000),(18.0,4000),(21.4,8336),(24.2,8336),(29.6,10898),(40,10898)]
def hud(c,t):
    a=ss(3.7,4.1,t)*(1-ss(33.6,33.9,t))
    if a<=0:return
    for p,q in zip(KK,KK[1:]):
        if p[0]<=t<=q[0]:k=ss(p[0],q[0],t);d=p[1]*(1-k)+q[1]*k
    d=d if d in(8336,10898) else round(d,-1) if d>200 else round(d);p=1+d/10.0;p=round(p,-2) if p>=1000 else round(p,-1) if p>=100 else round(p)
    c.drawRoundRect(skia.Rect.MakeXYWH(90,150,900,214),40,40,P('#0b0d1e',.8*a))
    f=skia.Font(BLK,104);s=('−' if d else '')+fr(d)+' m';c.drawString(s,540-f.measureText(s)/2,262,f,P('#ffffff',a))
    g=skia.Font(BLD,50);s='pression ≈ '+fr(p)+' × celle de l’air';w=g.measureText(s);c.drawString(s,540-w/2,334,g,P('#ffc75c',a))
CAP=[(0,3.45,['TU TOMBES AU FOND','DE L’OCÉAN'],'(quelque chose t’attend en bas)'),
(4.2,8.4,['VERS 20 M,','TU COULES'],'ton corps ne flotte plus'),
(9.2,13.4,['LE SOLEIL','DISPARAÎT'],'sous 1 000 m : le noir total'),
(14.2,18.4,['CES LUEURS','SONT VIVANTES'],'ici, les animaux font leur lumière'),
(19.2,24.4,['LE POISSON FILMÉ','LE PLUS PROFOND'],'8 336 m, au large du Japon'),
(25.2,29.8,['LA PRESSION','T’ÉCRASE'],'plus de 1 000 fois celle de l’air'),
(30.3,31.7,['ET TOUT','EN BAS…'],None),
(31.7,33.8,['UN SAC','PLASTIQUE'],'vu à 10 898 m de fond'),
(34.3,38.1,['TU AURAIS PEUR','DE QUOI ?'],'le noir, la pression ou les bêtes ?')]
ep.CAP=CAP
def frame(c,t):
    i=seg(t);sx=sy=0
    for q in T[1:]:
        e=math.exp(-6*abs(t-q));sx+=14*e*math.sin(t*70);sy+=14*e*math.cos(t*83)
    if i==5:k=ss(24.6,29.8,t);sx+=9*k*math.sin(t*61);sy+=9*k*math.cos(t*73)
    sk=list(SK[i])
    if i==2:k=ss(8.6,13.2,t);sk=[mix(sk[0],'#031226',k),mix(sk[1],'#01050e',k)]
    c.drawRect(skia.Rect.MakeWH(W,H),P('#ffffff',sh=lin(0,H,sk)));c.save();c.translate(sx,sy)
    ax,ay,sc=540+26*math.sin(t*1.3),1130+22*math.sin(t*2.1),1.3;mood='panic';tint=glow=None;st=None;at=t
    if i==0:
        u=t/3.6;r=random.Random(2)
        for k in range(6):cloud(c,k,r.uniform(0,W),(500+k*260-900*u)%1700,r.uniform(.6,1.1),('#ffffff','#b9e4f7'),.9,3)
        lines(c,t,'#ffffff',.6);waves(c,1560-620*u**2.2,t);ay=1010+60*u;sc=1.2;mood='cool' if t<1.9 else 'panic'
    if i==1:
        rays(c,t,.4*(1-.6*ss(4,8.4,t)));r=random.Random(5)
        for k in range(16):
            d=1 if k%2 else -1;x=(r.uniform(0,1400)+d*r.uniform(120,320)*t)%1400-160;y=H+100-((r.uniform(0,2200)+430*t)%2200);fish(c,x,y,r.uniform(.6,1.25),d,r.choice(['#ffd23f','#ff8a4a','#ff6f91','#8ff0d0']),t,k)
        bubbles(c,t,26,.8);mood='wow'
    if i==2:
        k=ss(8.6,13,t);rays(c,t,.22*(1-k));bubbles(c,t,14,.5*(1-k)+.12);snow(c,t,70,.5);mood='dark';glow=('#7fc4ff',.12+.3*k);tint=('#0f3f78',.35*k)
        r=random.Random(9)
        for j in range(5):x=(r.uniform(0,1500)+230*t)%1500-200;fish(c,x,H+100-((r.uniform(0,2100)+380*t)%2100),r.uniform(.9,1.6),1,mix('#2f6fae','#0a2140',k),t,j)
    if i==3:
        snow(c,t,50,.35);r=random.Random(16)
        for k in range(46):
            a=.35+.65*max(0,math.sin(t*3+k*1.7));x,y=r.uniform(0,W),H-((r.uniform(0,H)+240*t)%H);co=r.choice(['#7dffe0','#6fb8ff','#d59bff']);c.drawCircle(x,y,20,P(co,.35*a,blur=12));c.drawCircle(x,y,5,P('#ffffff',a))
        for k,(x,y0,s,co) in enumerate(((150,1250,1.0,'#6fe8ff'),(930,1000,.85,'#e08bff'),(240,1800,.8,'#8dffb8'))):jelly(c,x+20*math.sin(t+k),y0-55*(t-13.6),s,co,t,k)
        angler(c,1200-370*ss(14.6,17.2,t),1580,1.12,t);ax,ay,sc=480+20*math.sin(t*1.3),1130+20*math.sin(t*2),1.05;mood='wow' if t<16 else 'panic';glow=('#7dffe0',.3);tint=('#2a6fa8',.25)
    if i==4:
        snow(c,t,80,.5);k=ss(19.2,21.4,t);x=1400-840*k-60*ss(21.4,24.6,t);c.drawCircle(540,1400,560,P('#4a86c8',.28,blur=140))
        ax,ay,sc=330+20*math.sin(t*1.3),1090+16*math.sin(t*2),.85;mood='wow';glow=('#7fb6ff',.25);snail(c,x+60,1590+16*math.sin(t*2),1.45,t)
    if i==5:
        snow(c,t,60,.4);k=ss(25,29.8,t);c.drawCircle(540,1180,420,P('#ff5a3c',.12+.2*k,blur=110));press(c,540,1180,t,k);q=1-.32*k+.02*math.sin(t*40)*k;st=(q*(1+.10*k),q*(1-.10*k));ax,ay=540,1180;tint=('#ff7a5a',.35*k);sc=1.2
    if i==6:
        snow(c,t,40,.35);k=1-(1-cl((t-30)/1.1))**3;fy=1560+500*(1-k);z=ss(31.5,31.9,t)
        p=skia.Path();p.moveTo(700,-20);p.lineTo(820,-20);p.lineTo(1040,fy+90);p.lineTo(420,fy+90);p.close();c.drawPath(p,P('#dff0ff',.05+.2*z,blur=40))
        c.drawCircle(740,fy-60,300,P('#dff0ff',.32*z,blur=80));floor(c,fy,t);
        if z>0:bag(c,740,fy-70,1.3*(.25+.75*z)*(1+.12*math.sin(math.pi*cl((t-31.5)/.5))),t)
        if z<1:
            text(c,'?',300,fy+20,'#ffd23f',1-z,x=740)
        ax,ay,sc=270,fy-190+10*math.sin(t*2),.85;mood='dark' if t<31.6 else 'flat';glow=('#7fb6ff',.25)
    if i==7:
        bubbles(c,t,16,.4);snow(c,t,40,.4);k=1-(1-cl((t-34.2)/.5))**3;ax,ay,sc,mood=540+16*math.sin(t*2),1180,1.0,'wow';glow=('#7fb6ff',.25);jelly(c,170,1330,.8,'#6fe8ff',t,1);jelly(c,920,1120,.7,'#e08bff',t,2)
        astro(c,ax,ay,sc,t,mood,tint,glow);c.drawRoundRect(skia.Rect.MakeXYWH(120,1560+400*(1-k),840,170),85,85,P('#0b0d1e',.9));venus(c,212,1645+400*(1-k),70,t);text(c,'DEMAIN : VÉNUS',70,1670+400*(1-k),'#ffd98a',1,maxw=600,x=620)
    else:
        c.save()
        if st:c.translate(ax,ay);c.scale(*st);c.translate(-ax,-ay)
        astro(c,ax,ay,sc,at,mood,tint,glow);c.restore()
    if i==0 and t>2.2:c.save();c.translate(0,900-1000*ss(2.2,3.6,t));waves(c,1160,t+1);c.restore()
    for j in range(1,8):
        u=(t-T[j]+.3)/.6
        if 0<u<1:deck(c,H+1300-(H+2600)*u,COL[j],j)
    c.restore();c.drawRect(skia.Rect.MakeWH(W,H),P('#000000',sh=rad(540,960,1250,['#000000']*3,[0,0,.4 if i>1 else .15],[0,.6,1])))
    hud(c,t);caps(c,t)
def story(c):
    c.drawRect(skia.Rect.MakeWH(W,H),P('#ffffff',sh=lin(0,H,['#1580c4','#021026'])));rays(c,1,.3);snow(c,1,60,.5);bubbles(c,1,14,.6)
    astro(c,540,960,1.15,.4,'panic',None,('#7fd8ff',.3));text(c,'TOUT AU FOND',130,350);text(c,'DE L’OCÉAN,',130,490);text(c,'IL Y A QUOI ?',130,630,'#ffd23f')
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
