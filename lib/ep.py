import skia, math, random, sys, subprocess, os
import numpy as np
W,H,FPS,D=1080,1920,30,38.0
tf=lambda n:skia.Typeface.MakeFromFile('/usr/share/fonts/opentype/inter/'+n)
BLK,BLD=tf('InterDisplay-Black.otf'),tf('InterDisplay-Bold.otf')
C=lambda h,a=1:skia.Color(int(h[1:3],16),int(h[3:5],16),int(h[5:7],16),int(255*max(0,min(1,a))))
def mix(a,b,k):
    return '#'+''.join('%02x'%round(int(a[i:i+2],16)*(1-k)+int(b[i:i+2],16)*k) for i in(1,3,5))
cl=lambda x,a=0,b=1:max(a,min(b,x))
ss=lambda a,b,x:(lambda k:k*k*(3-2*k))(cl((x-a)/(b-a)))
def P(c,a=1,stroke=0,blur=0,sh=None):
    p=skia.Paint(AntiAlias=True,Color=C(c,a))
    if stroke:p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(stroke);p.setStrokeCap(skia.Paint.kRound_Cap);p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    if sh:p.setShader(sh)
    return p
def lin(y0,y1,cs,pos=None):return skia.GradientShader.MakeLinear([skia.Point(0,y0),skia.Point(0,y1)],[C(c) for c in cs],pos)
def rad(x,y,r,cs,al=None,pos=None):
    al=al or [1]*len(cs);return skia.GradientShader.MakeRadial(skia.Point(x,y),r,[C(c,a) for c,a in zip(cs,al)],pos)
# --- segments: start, sky top, sky bottom, cloud, cloud shade
T=[0,3.6,8.4,13.6,19.4,24.6,30.4,35.2]
SKY=[('#070a1c','#1a1f45'),('#e9b98a','#b5653c'),('#5d7fa6','#22355f'),('#7a3324','#2b0f1a'),('#0b0711','#040207'),('#5b6f8c','#1b2233'),('#ff9a2e','#d43a10'),('#070a1c','#1a1f45')]
CLD=[('#fff0d6','#d9a273'),('#fff0d6','#d9a273'),('#dfeaf5','#7f9cc0'),('#b8583a','#5e2424'),('#1d1422','#0d0812'),('#c9d8ea','#4f6484'),('#ffd98a','#ff7b2b'),('#fff0d6','#d9a273')]
def seg(t):
    i=0
    while i<7 and t>=T[i+1]:i+=1
    return i
def sky(t):
    i=seg(t);a=SKY[i]
    return a
def cloudpath(seed,w,h):
    r=random.Random(seed);p=skia.Path();x=-w/2+h*.5
    p.addRoundRect(skia.Rect.MakeXYWH(-w/2,-h*.25,w,h*.5),h*.25,h*.25)
    while x<w/2-h*.4:
        k=1-abs(2*x/w)**2;rr=h*(.24+.3*k*r.uniform(.6,1.1));p.addCircle(x,-h*.12-rr*.25,rr);x+=rr*r.uniform(.8,1.2)
    p.setFillType(skia.PathFillType.kWinding);return p
CP=[cloudpath(s,560,190) for s in range(7)]
def cloud(c,i,x,y,s,cols,a,blur=0):
    c.save();c.translate(x,y);c.scale(s,s);p=CP[i%7]
    c.drawPath(p,P(cols[1],a,blur=blur/s if blur else 0))
    c.clipPath(p,skia.ClipOp.kIntersect,True);c.translate(-14,-30)
    c.drawPath(p,P(cols[0],a*.9,blur=max(blur,10)/s));c.restore()
def deck(c,y,cols,seed):   # thick bank sweeping upward between two layers
    c.drawRect(skia.Rect.MakeLTRB(0,y-1050,W,y+1050),P(cols[1]))
    c.drawRect(skia.Rect.MakeLTRB(0,y-1050,W,y+1050),P('#ffffff',sh=lin(y-1050,y+1050,[cols[0],cols[1]])))
    r=random.Random(seed)
    for row,yy in enumerate(range(-1100,1101,200)):
        for k in range(4):cloud(c,r.randrange(7),k*360+r.uniform(-60,60),y+yy+r.uniform(-30,30),r.uniform(1.0,1.5),cols,1)
def layerclouds(c,t,cols,front):
    r=random.Random(5 if front else 9)
    for k in range(5 if front else 9):
        sp=(1500 if front else 520)*r.uniform(.8,1.2);per=H+900;y0=r.uniform(0,per);x=r.uniform(0,W);s=r.uniform(1.4,1.9) if front else r.uniform(.5,1.1)
        if front and 200<x<880:x=-230 if k%2 else W+230
        y=per-450-((y0+sp*t)%per);cloud(c,k,x,y,s,cols,.85 if front else .55,26 if front else 3)
def lines(c,t,col,a):
    r=random.Random(3)
    for k in range(26):
        x=r.uniform(0,W);sp=r.uniform(2200,3800);L=r.uniform(80,260);y=H+300-((r.uniform(0,3000)+sp*t)%(H+600))
        c.drawLine(x,y,x,y+L,P(col,a*r.uniform(.3,1),stroke=r.uniform(2,5)))
def jupiter(c,cx,cy,R,t):
    c.drawCircle(cx,cy,R*1.03,P('#ffb878',.35,blur=50))
    c.save();q=skia.Path();q.addCircle(cx,cy,R);c.clipPath(q,skia.ClipOp.kIntersect,True)
    B=['#8d6a55','#c79b74','#f1d9b3','#b9704a','#f6e6c8','#e2b386','#a4583a','#f3dcb8','#d3a077','#8f6a58']
    hs=[.16,.1,.13,.11,.15,.07,.12,.1,.09,.2];y=cy-R
    for k,(b,h) in enumerate(zip(B,hs)):
        p=skia.Path();p.moveTo(cx-R,y)
        for j in range(61):
            x=cx-R+2*R*j/60;p.lineTo(x,y+R*.016*math.sin(j*.7+k*2+t*1.1)+R*.008*math.sin(j*1.7-t*1.8+k))
        p.lineTo(cx+R,cy+R);p.lineTo(cx-R,cy+R);p.close();c.drawPath(p,P(b));y+=2*R*h
    sx,sy=cx+R*(.28-.03*t),cy+R*.33
    for rx,ry,co in((.25,.13,'#f6e6c8'),(.2,.1,'#c4502f'),(.13,.06,'#e0764a')):c.drawOval(skia.Rect.MakeLTRB(sx-R*rx,sy-R*ry,sx+R*rx,sy+R*ry),P(co))
    c.drawCircle(cx,cy,R,P('#000000',sh=rad(cx-R*.35,cy-R*.4,R*1.6,['#ffffff','#1a0a18','#0a0514'],[.12,.1,.85],[0,.5,1])))
    c.restore()
def limb(c,x0,y0,ang,L,bend,w,col,tip):
    a=math.radians(ang);b=math.radians(ang+bend);x1,y1=x0+L*math.cos(a),y0+L*math.sin(a);x2,y2=x1+L*math.cos(b),y1+L*math.sin(b)
    p=skia.Path();p.moveTo(x0,y0);p.quadTo(x1,y1,x2,y2)
    c.drawPath(p,P('#1c2340',1,stroke=w+14));c.drawCircle(x2,y2,w*.62+7,P('#1c2340'));c.drawPath(p,P(col,1,stroke=w));c.drawCircle(x2,y2,w*.62,P(tip))
def astro(c,x,y,s,t,mood,tint=None,glow=None):
    c.save();c.translate(x,y);c.rotate(9*math.sin(t*1.7)+4*math.sin(t*3.1));c.scale(s,s)
    suit,acc,shade='#f4f1ea','#ff7a2f','#c9cbd8'
    if tint:suit,acc,shade=(mix(v,tint[0],tint[1]) for v in(suit,acc,shade))
    if glow:c.drawCircle(0,0,250,P(glow[0],glow[1],blur=70))
    # scarf streams upward
    p=skia.Path();p.moveTo(-20,-10)
    pts=[(-20-60*u+34*u*math.sin(t*11-u*5),-10-330*u) for u in np.linspace(0,1,14)]
    for q in pts:p.lineTo(*q)
    c.drawPath(p,P('#1c2340',stroke=52));c.drawPath(p,P(mix('#e8293b',tint[0],tint[1]) if tint else '#e8293b',stroke=38))
    f=lambda k,a:a*math.sin(t*9+k)
    limb(c,-50,20,200+f(0,16),62,40+f(1,25),44,suit,acc);limb(c,50,20,-20+f(2,16),62,-40+f(3,25),44,suit,acc)
    limb(c,-32,120,118+f(4,14),66,-46+f(5,20),50,suit,acc);limb(c,32,120,62+f(6,14),66,46+f(7,20),50,suit,acc)
    b=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-72,-14,72,146),52,52)
    c.drawRRect(b,P('#1c2340',stroke=14));c.drawRRect(b,P(suit));c.drawRoundRect(skia.Rect.MakeLTRB(-36,44,36,96),12,12,P(shade))
    for k,co in enumerate(('#e8293b','#ffd23f','#2fbf9b')):c.drawCircle(-20+20*k,70,7,P(co))
    c.drawCircle(0,-88,112,P('#1c2340'));c.drawCircle(0,-88,104,P(suit))
    v=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-80,-146,80,-34),54,54);c.drawRRect(v,P('#121735'))
    bl=1 if ((t+1.1)%2.3)>.12 else .12
    if mood=='cool':
        c.drawRoundRect(skia.Rect.MakeLTRB(-62,-112,-6,-76),12,12,P('#ffd23f'));c.drawRoundRect(skia.Rect.MakeLTRB(6,-112,62,-76),12,12,P('#ffd23f'));c.drawLine(-10,-102,10,-102,P('#ffd23f',stroke=8))
        q=skia.Path();q.moveTo(-14,-58);q.quadTo(6,-46,22,-62);c.drawPath(q,P('#ffffff',stroke=7))
    else:
        R={'panic':23,'cold':15,'wow':21,'dark':25,'flat':14}[mood]
        for sx in(-32,32):
            c.drawOval(skia.Rect.MakeLTRB(sx-R,-100-R*bl,sx+R,-100+R*bl),P('#ffffff'))
            if bl==1:c.drawCircle(sx+4*math.sin(t*2),-100+R*.3,R*.45,P('#121735'))
        if mood in('panic','wow'):c.drawOval(skia.Rect.MakeLTRB(-13,-72,13,-44+4*math.sin(t*20)),P('#ffffff'))
        else:
            q=skia.Path();q.moveTo(-22,-56)
            for j in range(12):q.lineTo(-22+4*j,-56+(6*math.sin(j*1.6+t*30) if mood!='flat' else 0))
            c.drawPath(q,P('#ffffff',stroke=6))
    c.drawArc(skia.Rect.MakeLTRB(-70,-138,70,-20),200,50,False,P('#ffffff',.5,stroke=9))
    if mood=='cold':
        for k in range(7):c.drawCircle(-84+28*k,-176+abs(k-3)*9,15,P('#e8f7ff',.95))
    c.restore()
def bolt(c,seed,a):
    r=random.Random(seed);x=r.choice([190,900]);y=-20;p=skia.Path();p.moveTo(x,y)
    while y<1500:
        y+=r.uniform(70,150);x+=r.uniform(-90,90);p.lineTo(x,y)
        if r.random()<.35:
            q=skia.Path();q.moveTo(x,y);xx,yy=x,y
            for _ in range(4):xx+=r.uniform(-90,90);yy+=r.uniform(40,90);q.lineTo(xx,yy)
            c.drawPath(q,P('#fff6c9',a*.8,stroke=6))
    c.drawPath(p,P('#ffe98a',a*.7,stroke=40,blur=18));c.drawPath(p,P('#ffffff',a,stroke=13))
def probe(c,x,y,rot,s,t):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);o=P('#1c0f1c',stroke=12)
    b=skia.Path();b.moveTo(-120,-10);b.lineTo(120,-10);b.quadTo(80,100,0,112);b.quadTo(-80,100,-120,-10);b.close()
    c.drawPath(b,o);c.drawPath(b,P('#8a5a3c'));t2=skia.Path();t2.moveTo(-92,-10);t2.lineTo(-52,-84);t2.lineTo(10,-60);t2.lineTo(40,-92);t2.lineTo(92,-10);t2.close()
    c.drawPath(t2,o);c.drawPath(t2,P('#d8b25c'))
    k=skia.Path();k.moveTo(-40,-8);k.lineTo(-10,30);k.lineTo(-34,52);k.lineTo(4,96);c.drawPath(k,P('#1c0f1c',stroke=9))
    if (t*3)%1<.5:c.drawCircle(56,-44,11,P('#ff3b3b'));c.drawCircle(56,-44,28,P('#ff3b3b',.5,blur=12))
    c.restore()
def metal(c,t,a):
    for k in range(15):
        y=k*170-((t*430)%170)-120;p=skia.Path();p.moveTo(-20,y);n=(k+int(t*430//170))
        top=[(x,y+46*math.sin(x*.006+n*1.9+t*1.4)+20*math.sin(x*.015-t*2+n)) for x in range(-20,W+41,40)]
        for q in top:p.lineTo(*q)
        for x,yy in reversed(top):p.lineTo(x,yy+58+30*math.sin(x*.008+n*2.7-t))
        p.close();c.drawPath(p,P('#ffffff',a,sh=lin(y-50,y+120,['#f6fbff','#8ea6c4','#2a3650','#c8d8ea'],[0,.35,.7,1])))
def text(c,s,size,y,col='#ffffff',a=1,face=BLK,maxw=900,scale=1,box=None,x=W/2):
    f=skia.Font(face,size);f.setEdging(skia.Font.Edging.kAntiAlias);w=f.measureText(s)
    if w>maxw:f=skia.Font(face,size*maxw/w);w=maxw
    c.save();c.translate(x,y);c.scale(scale,scale)
    if box:
        c.drawRoundRect(skia.Rect.MakeLTRB(-w/2-30,-size*.86,w/2+30,size*.24),18,18,P(box,a))
    else:
        o=P('#0b0d1e',a,stroke=size*.2);c.drawString(s,-w/2,0,f,o)
    c.drawString(s,-w/2,0,f,P(col,a));c.restore()
fr=lambda n:f'{int(n):,}'.replace(',','\u202f')
# t, depth km, temp C, bar
K=[(3.6,0,-108,1),(5.2,0,-108,1),(9.2,60,0,5),(11.5,65,5,6),(14.8,150,153,22),(18.2,155,155,23),(21,1000,1800,4500),(23.6,1100,1900,5000),(26.6,10000,5000,1.2e6),(29.4,11000,5300,1.4e6),(32.4,70000,20000,40e6),(40,70000,20000,40e6)]
def val(t):
    for a,b in zip(K,K[1:]):
        if a[0]<=t<=b[0]:
            k=ss(a[0],b[0],t);lg=lambda u,v:math.exp(math.log(u+1)*(1-k)+math.log(v+1)*k)-1
            return lg(a[1],b[1]),(a[2]*(1-k)+b[2]*k if a[2]<200 else lg(a[2],b[2])),lg(a[3],b[3])
def hud(c,t):
    a=ss(3.7,4.1,t)*(1-ss(35.0,35.2,t))
    if a<=0:return
    d,T_,p=val(t)
    if d>2000:d=round(d,-2)
    if T_>500:T_=round(T_,-2)
    pt=((f'{p/1e6:.1f}'.replace('.',',')+' million bar') if p<1.95e6 else f'{p/1e6:.0f} millions bar') if p>=9.5e5 else fr(round(p,-2) if p>400 else p)+' bar'
    c.drawRoundRect(skia.Rect.MakeXYWH(90,150,900,214),40,40,P('#0b0d1e',.78*a))
    ap='≈ ' if t>19.6 else ''
    f=skia.Font(BLK,104);s=('−' if d>=1 else '')+fr(d)+' km';c.drawString(s,540-f.measureText(s)/2,262,f,P('#ffffff',a))
    neg='−' if T_<-.5 else ''
    g=skia.Font(BLD,50);s1=ap+neg+fr(abs(round(T_)))+'\u00a0°C';s2=ap+pt
    c.drawString(s1,315-g.measureText(s1)/2,332,g,P('#ffb35c' if T_>30 else '#9fdcff',a));c.drawString(s2,765-g.measureText(s2)/2,332,g,P('#ffe27a',a))
CAP=[(0,3.45,['TU TOMBES','DANS JUPITER'],'(et il n’y a pas de sol)'),
(4.3,8.1,['TOUT EN HAUT,','TU GÈLES'],'nuages d’ammoniac glacé'),
(9.1,13.3,['PLUS BAS,','C’EST L’ORAGE'],'nuages d’eau et éclairs géants'),
(14.3,16.7,['ICI, UNE SONDE','A LÂCHÉ'],'Galileo, NASA, 1995'),
(16.7,19.1,['ELLE A TENU','58 MINUTES'],'toi, tu continues'),
(20.0,24.3,['PLUS AUCUNE','LUMIÈRE'],'et toujours pas de sol'),
(25.2,30.1,['L’HYDROGÈNE','DEVIENT MÉTAL'],'un océan liquide, sans surface'),
(31.0,33.2,['LE CENTRE'],'plus chaud que la surface du Soleil'),
(33.2,35.1,['TU N’AS JAMAIS','TOUCHÉ LE SOL'],None),
(35.5,38.1,['DEMAIN : TU TOMBES','DANS LE SOLEIL'],'abonne-toi pour la suite')]
def caps(c,t):
    for a,b,ls,sub in CAP:
        if a<=t<b:
            k=1 if a==0 else cl((t-a)/.2);s=1+.35*(1-k)**2;al=k*(1-ss(b-.12,b,t))
            y0=530 if a not in(0,35.5) else 330
            for i,l in enumerate(ls):text(c,l,136,y0+138*i,'#ffd23f' if i==len(ls)-1 else '#ffffff',al,scale=s)
            if sub:text(c,sub,54,y0+138*len(ls)-28,'#0b0d1e',al*(1 if a==0 else ss(a+.35,a+.6,t)),BLD,box='#ffffff')
def frame(c,t):
    i=seg(t);tp,bt=sky(t);sx=sy=0
    for q in T[1:7]:
        e=math.exp(-6*abs(t-q));sx+=14*e*math.sin(t*70);sy+=14*e*math.cos(t*83)
    if 30.4<t<35.2:sx+=5*math.sin(t*61);sy+=5*math.cos(t*73)
    c.drawRect(skia.Rect.MakeWH(W,H),P('#fff',1) if 0 else P('#ffffff',sh=lin(0,H,[tp,bt])))
    c.save();c.translate(sx,sy);cols=CLD[i]
    ax,ay=540+26*math.sin(t*1.3),1130+22*math.sin(t*2.1);sc=1.3;mood='panic';tint=glow=None
    if i in(0,7):
        r=random.Random(1)
        for k in range(110):
            x,y=r.uniform(0,W),r.uniform(0,H);c.drawCircle(x,y,r.uniform(1,3.6),P('#ffffff',.4+.5*abs(math.sin(t*2+k))))
        if i==0:
            u=cl(t/3.6);R=620+2400*u**3;jupiter(c,540,1500+R*.42-260*u,R,t);ay=1000+90*u;sc=1.25-.25*u;lines(c,t,'#ffffff',.35)
        else:
            u=t-T[7];R=700+30*u;cx,cy=540,1900
            c.drawCircle(cx,cy,R*1.25,P('#ff9a2e',.55,blur=90));c.drawCircle(cx,cy,R,P('#ffffff',sh=rad(cx,cy,R,['#fff3b0','#ffc32e','#ff7a1a'],pos=[0,.6,1])))
            r=random.Random(4)
            for k in range(26):
                an=r.uniform(3.3,6.1);d=r.uniform(.2,.95)*R;q=r.uniform(20,60);c.drawOval(skia.Rect.MakeXYWH(cx+d*math.cos(an)-q,cy+d*math.sin(an)-q*.4,2*q,q*.8),P('#fff3b0',.35+.2*math.sin(t*3+k)))
            ay=960;sc=1.1;mood='cool'
    if i in(1,2,3):layerclouds(c,t,cols,False);lines(c,t,'#ffffff',.4)
    if i==1:
        mood='cold' if t>4.6 else 'panic';tint=('#a9dcff',.35*ss(4.4,6,t));r=random.Random(2)
        for k in range(60):
            x=(r.uniform(0,W)+40*math.sin(t*2+k))%W;y=H-((r.uniform(0,H)+r.uniform(700,1500)*t)%H);c.drawCircle(x,y,r.uniform(3,9),P('#ffffff',.85))
    if i==2:
        mood='wow'
        for q,s in((9.5,1),(10.9,2),(11.15,3),(12.3,5)):
            if 0<=t-q<.45:
                a=(1-(t-q)/.45)*(1 if int((t-q)*20)%3 else .55);c.drawRect(skia.Rect.MakeWH(W,H),P('#fdf3c0',.45*a));bolt(c,s,a)
    if i==3:
        mood='panic' if t<17 else 'flat';ax-=170*ss(14,15,t)
        u=t-13.9;probe(c,790,2150-900*ss(0,1.6,u)-(1500*max(0,u-4.3)**2),-14+8*math.sin(t*2),1.25,t)
    if i==4:
        mood='dark';layerclouds(c,t,cols,False);glow=('#7fb6ff',.38);lines(c,t,'#8c9cc8',.22)
        c.drawCircle(ax,ay-110,620,P('#ffffff',sh=rad(ax,ay-110,620,['#6d86c8','#2b2f5c','#000000'],[.55,.22,0],[0,.4,1])))
    if i==5:metal(c,t,.92);tint=('#a8bdd6',.62*ss(25,26.5,t));mood='wow' if t<27.6 else 'cool'
    if i==6:
        R=300+520*ss(30.4,33.5,t);cy=1500
        for k in range(8):
            rr=((k/8+t*.45)%1);c.drawCircle(540,cy,R+rr*1500,P('#fff0b0',.5*(1-rr),stroke=26))
        c.drawCircle(540,cy,R*1.5,P('#fff0b0',.75,blur=100));c.drawCircle(540,cy,R,P('#ffffff',sh=rad(540,cy,R,['#ffffff','#fff3b8','#ffc04a'],pos=[0,.6,1])))
        mood='panic' if t<33.2 else 'flat';ay=1130-20*math.sin(t*3);tint=('#ffb347',.3)
    astro(c,ax,ay,sc,t,mood,tint,glow)
    if i in(1,2,3):layerclouds(c,t,cols,True)
    for j in range(1,7):
        u=(t-T[j]+.3)/.6
        if 0<u<1:deck(c,H+1300-(H+2600)*u,CLD[j],j)
    c.restore()
    if t>=35.2 and t<35.55:c.drawRect(skia.Rect.MakeWH(W,H),P('#ffffff',1-(t-35.2)/.35))
    if 34.9<t<35.2:c.drawRect(skia.Rect.MakeWH(W,H),P('#ffffff',(t-34.9)/.3))
    c.drawRect(skia.Rect.MakeWH(W,H),P('#000000',sh=rad(540,960,1250,['#000000','#000000','#000000'],[0,0,.45],[0,.6,1])))
    hud(c,t);caps(c,t)
def surf():return skia.Surface.MakeRaster(skia.ImageInfo.Make(W,H,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType))
if __name__=='__main__':
    if sys.argv[1]=='still':
        for q in sys.argv[2:]:
            s=surf();frame(s.getCanvas(),float(q));s.makeImageSnapshot().save(f's_{q}.png')
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgba -s {W}x{H} -r {FPS} -i - -c:v libx264 -threads 1 -crf 19 -preset veryfast -pix_fmt yuv420p tmp_{o}'.split(),stdin=subprocess.PIPE)
        s=surf()
        for n in range(a,b):frame(s.getCanvas(),n/FPS);p.stdin.write(s.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename('tmp_'+o,o)
