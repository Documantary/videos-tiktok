import sys;sys.path.insert(0,'lib')
import ep
from ep import *
T=[0,3.6,8.6,13.6,18.4,25.0,31.2,34.0]
COL=[None,('#ffb84d','#a3340c'),('#ffd98a','#c2410c'),('#7d8bff','#2a2f7a'),('#ff6a4a','#5a1020'),('#4a2a86','#160a30'),('#c04bff','#3a0f66'),('#2a2f66','#12143a')]
SK=[('#070a1c','#2a1430'),('#12091f','#5a1d12'),('#0a1034','#1c1450'),('#0b0d24','#2a0d1a'),('#0a0614','#1d0f3a'),('#1a0a36','#4a1470'),('#05030c','#150828'),('#0b0d24','#191c4a')]
HZ,END=T[4],T[6]   # passage de l'horizon, fin du compte a rebours (12,8 s en temps reel)
def seg(t):return max(i for i in range(8) if t>=T[i])
def stars(c,t,n=110):
    r=random.Random(1)
    for k in range(n):c.drawCircle(r.uniform(0,W),r.uniform(0,H),r.uniform(1,3.6),P('#ffffff',.4+.5*abs(math.sin(t*2+k))))
def oval(q):return skia.Rect.MakeLTRB(-q,-q,q,q)
def hole(c,cx,cy,R,t,tilt=-10):
    c.drawCircle(cx,cy,R*2.1,P('#ff7a2b',.35,blur=R*.4))
    r=random.Random(6);gas=[(r.uniform(1.45,2.75),r.uniform(0,360),r.uniform(20,75),r.choice(['#fff0c0','#ffb347','#8f2408'])) for _ in range(46)]
    def disk(a0):
        c.save();c.translate(cx,cy);c.rotate(tilt);c.scale(1,.24)
        c.clipRect(skia.Rect.MakeLTRB(-4*R,-4*R if a0 else 0,4*R,0 if a0 else 4*R))
        for q,co in((2.6,'#8f2408'),(2.25,'#d9500f'),(1.9,'#ff8a2b'),(1.6,'#ffd98a')):c.drawOval(oval(R*q),P(co,stroke=R*.38))
        for q,a,l,co in gas:c.drawArc(oval(R*q),(a+t*170/q)%360,l,False,P(co,.75,stroke=R*.05))
        c.restore()
    disk(180)
    c.drawCircle(cx,cy,R*1.24,P('#d9500f',stroke=R*.3));c.drawCircle(cx,cy,R*1.17,P('#ffb347',stroke=R*.16));c.drawCircle(cx,cy,R*1.05,P('#fff0c0',stroke=R*.05))
    c.drawCircle(cx,cy,R,P('#040309'));disk(0)
def lens(c,cx,cy,R,t):      # ciel deforme : la lumiere des etoiles s'etale en arcs
    r=random.Random(15)
    for k in range(120):
        q=R*1.12+(r.random()**1.4)*1050;a=r.uniform(0,360)+t*2600/q;L=min(150,9000/(q-R*.8))*r.uniform(.4,1)
        c.drawArc(skia.Rect.MakeLTRB(cx-q,cy-q,cx+q,cy+q),a,L,False,P(r.choice(['#ffffff','#9fc4ff','#ffd98a','#d6a8ff']),r.uniform(.4,.95),stroke=r.uniform(3,9)))
    for q,a0,L in((R+230,200,70),(R+230,20,70),(R+95,112,34),(R+95,292,34)):     # meme galaxie vue 4 fois
        a=a0+t*9;b=skia.Rect.MakeLTRB(cx-q,cy-q,cx+q,cy+q)
        c.drawArc(b,a,L,False,P('#6f8bff',.55,stroke=70,blur=14));c.drawArc(b,a+L*.15,L*.7,False,P('#dfe6ff',.95,stroke=22,blur=3))
    c.drawCircle(cx,cy,R*1.03,P('#ffd98a',.8,stroke=26,blur=10));c.drawCircle(cx,cy,R,P('#040309'));c.drawCircle(cx,cy,R*1.03,P('#fff6d8',stroke=8))
def clock(c,x,y,R,ang,lab,col):
    c.drawCircle(x,y,R+10,P('#0b0d1e'));c.drawCircle(x,y,R,P('#f4f1ea'));c.drawCircle(x,y,R,P(col,stroke=14))
    for k in range(12):
        a=k*math.pi/6;c.drawLine(x+R*.72*math.cos(a),y+R*.72*math.sin(a),x+R*.82*math.cos(a),y+R*.82*math.sin(a),P('#1c2340',stroke=6))
    for a,l,w in((ang/12-1.57,.42,13),(ang-1.57,.66,9)):c.drawLine(x,y,x+R*l*math.cos(a),y+R*l*math.sin(a),P('#1c2340',stroke=w))
    c.drawCircle(x,y,10,P('#e8293b'));text(c,lab,58,y+R+82,col,maxw=440,x=x)
def fallback(c,t):          # la lumiere tente de remonter et retombe
    u=ss(HZ,24.5,t);R=430-250*u;c.drawCircle(540,1130-700*u*.2,R*1.5,P('#7fb6ff',.22,blur=80))
    r=random.Random(9)
    for k in range(26):
        x=r.uniform(20,W-20);h=r.uniform(260,760);d=r.uniform(-120,120);ph=(t*r.uniform(.35,.6)+r.random())%1
        pos=lambda p:(x+d*p,H+40-h*4*p*(1-p)*1.25)
        pts=[pos(max(0,ph-j*.018)) for j in range(9)]
        for j in range(8):c.drawLine(*pts[j],*pts[j+1],P('#ffe27a',.9*(1-j/8),stroke=12-j))
        c.drawCircle(*pts[0],22,P('#ffe27a',.6,blur=12));c.drawCircle(*pts[0],10,P('#ffffff'))
def tunnel(c,t):
    for k in range(14):
        z=((k/14+t*.55)%1);w=1150*(1-z)**1.5+30;y=380+1500*z**.8
        c.drawOval(skia.Rect.MakeLTRB(540-w,y-w*.2,540+w,y+w*.2),P(mix('#ff8af0','#7a4bff',z),.25+.6*z,stroke=3+7*z))
    for k in range(-7,8):c.drawLine(540+k*190,330,540+k*7,1900,P('#b88aff',.3,stroke=4))
def noodle(c,t):
    u=t-END
    for k in range(3):c.drawCircle(540,1230,120+70*k+20*math.sin(t*6+k),P('#b46bff',.35-.09*k,blur=40))
    pts=[]
    for j in range(170):
        q=j/169;a=q*15-t*6;rr=30+470*q**1.2*max(.25,1-u*.22);pts.append((540+rr*math.cos(a),1230+rr*math.sin(a)*.62))
    for w,cf in((40,lambda j:'#1c2340'),(26,lambda j:'#e8293b' if j>140 else '#ff7a2f' if j%34>27 else '#f4f1ea')):
        for j in range(169):c.drawLine(*pts[j],*pts[j+1],P(cf(j),stroke=w*(.35+.65*j/169)))
    c.drawCircle(540,1230,70,P('#ffffff',.9,blur=26));c.drawCircle(540,1230,20,P('#ffffff'))
    r=random.Random(5)
    for k in range(9):
        a=k*.7+t*.5;q=560+40*math.sin(t*2+k);text(c,'?',r.uniform(90,170),1260+q*.95*math.sin(a),'#d6a8ff',.75,x=540+q*.8*math.cos(a)) if math.sin(a)>-.42 else None
def ocean(c,cx,cy,R,t):
    c.save();q=skia.Path();q.addCircle(cx,cy,R);c.clipPath(q,skia.ClipOp.kIntersect,True);c.drawCircle(cx,cy,R,P('#bfe9ff'))
    for k,co in enumerate(('#3fb2ec','#1f7fc4','#125390','#0a2f5e','#04142e')):
        y=cy-R*.45+k*R*.3;p=skia.Path();p.moveTo(cx-R,cy+R);p.lineTo(cx-R,y)
        for j in range(25):p.lineTo(cx-R+2*R*j/24,y+R*.05*math.sin(j*.8+t*(3-k*.4)+k))
        p.lineTo(cx+R,cy+R);p.close();c.drawPath(p,P(co))
    c.restore();c.drawCircle(cx,cy,R,P('#7fd8ff',stroke=8))
KK=[(3.6,640),(8.3,60),(13.0,6),(17.6,.1),(18.4,.1)]
def hud(c,t):
    a=ss(3.7,4.1,t)*(1-ss(33.6,33.9,t))
    if a<=0:return
    if t<HZ:
        for p,q in zip(KK,KK[1:]):
            if p[0]<=t<=q[0]:k=ss(p[0],q[0],t);d=math.exp(math.log(p[1])*(1-k)+math.log(q[1])*k)
        s='≈ '+(f'{d:.0f}' if d>=10 else f'{d:.1f}'.replace('.',','))+(' millions de km' if d>=2 else ' million de km');s2='avant l’horizon du trou noir';col='#ffffff'
    else:
        s=f'{max(0,END-t):.1f}'.replace('.',',')+' s';s2='avant d’être étiré jusqu’au bout';col='#ff6a5a' if t<END else '#ffffff'
        if t>=END:s2='tu es un spaghetti'
    c.drawRoundRect(skia.Rect.MakeXYWH(90,150,900,214),40,40,P('#0b0d1e',.82*a))
    if t>=HZ:c.drawRoundRect(skia.Rect.MakeXYWH(90,150,900,214),40,40,P('#ff6a5a',a*(.4+.5*(1-(END-t)%1 if t<END else 0)),stroke=8))
    f=skia.Font(BLK,104);w=f.measureText(s)
    if w>830:f=skia.Font(BLK,104*830/w);w=830
    c.drawString(s,540-w/2,262,f,P(col,a));g=skia.Font(BLD,50);c.drawString(s2,540-g.measureText(s2)/2,334,g,P('#ffc75c',a))
CAP=[(0,3.45,['TU TOMBES DANS','UN TROU NOIR'],'(il te reste ≈ 3 heures)'),
(4.2,8.4,['IL PÈSE ≈ 4 MILLIONS','DE SOLEILS'],'comme celui au centre de notre galaxie'),
(9.2,13.4,['LA LUMIÈRE','SE TORD'],'tu vois le même ciel plusieurs fois'),
(14.1,18.2,['TES AMIS','TE VOIENT FIGÉ'],'pour eux, tu n’arrives jamais'),
(19.0,24.8,['TU PASSES','L’HORIZON'],'même la lumière ne ressort plus'),
(25.6,31.0,['TU DEVIENS','UN SPAGHETTI'],'tes pieds sont attirés plus fort que ta tête'),
(31.5,33.8,['AU CENTRE ?','PERSONNE NE SAIT'],None),
(34.3,38.1,['IL Y A QUOI','AU FOND ?'],'dis ton idée en commentaire')]
ep.CAP=CAP
def frame(c,t):
    i=seg(t);sx=sy=0
    for q in T[1:]:
        e=math.exp(-6*abs(t-q));sx+=14*e*math.sin(t*70);sy+=14*e*math.cos(t*83)
    if i==5:k=ss(25,31,t);sx+=9*k*math.sin(t*61);sy+=9*k*math.cos(t*73)
    c.drawRect(skia.Rect.MakeWH(W,H),P('#ffffff',sh=lin(0,H,list(SK[i]))));c.save();c.translate(sx,sy)
    ax,ay,sc=540+26*math.sin(t*1.3),1130+22*math.sin(t*2.1),1.3;mood='panic';tint=glow=None;at=t;st=None;show=True
    if i in(0,1,3,7):stars(c,t)
    if i==0:u=t/3.6;hole(c,540,1590-60*u,250+330*u**3,t);ay=1000+90*u;sc=1.2-.2*u;lines(c,t,'#ffd98a',.35);mood='cool' if t<1.9 else 'panic'
    if i==1:u=(t-3.6)/5;hole(c,540,1640,330+150*u,t*1.6,-14);lines(c,t,'#ffb347',.4);ay-=60;mood='wow';sc=1.15;tint=('#ffb347',.15)
    if i==2:lens(c,540,1180,330,t);ay=1200+15*math.sin(t*2);sc=.95;mood='wow'
    if i==3:
        u=t-T[3];fz=1-math.exp(-u*1.1);at=13.6+fz*1.6;c.drawCircle(540,1130,330,P('#ff5a3c',.35,blur=70));c.drawCircle(540,1130,322,P('#040309'));c.drawCircle(540,1130,326,P('#ffb347',stroke=12))
        ax,ay,sc=540,1080+60*fz,.88;tint=('#d8402a',.6*ss(.4,3.6,u));mood='panic'
        clock(c,280,1590,118,fz*5,'TOI, VU D’ICI','#ff8a6a');clock(c,800,1590,118,u*7,'TES AMIS','#7fd8ff')
    if i==4:fallback(c,t);mood='dark';glow=('#7fb6ff',.4);tint=('#8a7bd8',.2)
    if i==5:tunnel(c,t);k=ss(25.3,30.9,t)**1.3;st=(1-.62*k,1+1.0*k);mood='panic';sc=1.1;ax=540+10*math.sin(t*3);ay=1010+230*(st[1]-1);tint=('#d08aff',.22)
    if i==6:noodle(c,t);show=False
    if i==7:
        hole(c,540,1290,190,t,-12);k=1-(1-cl((t-34.2)/.5))**3;text(c,'?',260,1382,'#ffd23f',1,scale=1+.08*math.sin(t*5));ax,ay,sc,mood=230+14*math.sin(t*2),1010,.62,'wow'
        c.drawRoundRect(skia.Rect.MakeXYWH(120,1560+400*(1-k),840,170),85,85,P('#0b0d1e',.9));ocean(c,212,1645+400*(1-k),70,t)
        text(c,'DEMAIN : L’OCÉAN',70,1670+400*(1-k),'#7fd8ff',1,maxw=600,x=620)
    if show:
        c.save()
        if st:c.translate(ax,ay);c.scale(*st);c.translate(-ax,-ay)
        astro(c,ax,ay,sc,at,mood,tint,glow);c.restore()
    if i in(1,5):
        for k in range(4):ph=(t*1.7+k*.25)%1;c.drawCircle(ax+(-1)**k*(120+50*ph),ay-190-130*ph,13*(1-ph)+3,P('#6fd0ff',1-ph)) if i==1 else None
    for j in range(1,8):
        u=(t-T[j]+.3)/.6
        if 0<u<1:deck(c,H+1300-(H+2600)*u,COL[j],j)
    c.restore();c.drawRect(skia.Rect.MakeWH(W,H),P('#000000',sh=rad(540,960,1250,['#000000']*3,[0,0,.4],[0,.6,1])))
    hud(c,t);caps(c,t)
def story(c):
    c.drawRect(skia.Rect.MakeWH(W,H),P('#ffffff',sh=lin(0,H,['#070a1c','#2a1430'])));stars(c,.7,130)
    hole(c,540,1010,215,1.0,-12);astro(c,540,760,.8,.4,'panic')
    text(c,'TROU NOIR :',150,350,'#ffd23f');text(c,'TU SAUTES ?',150,500)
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
