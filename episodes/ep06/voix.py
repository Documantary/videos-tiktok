import sys;sys.path.insert(0,'lib')
from st import *
import soundfile as sf,sys
S=[(0.1,3.5,"Tu tombes au centre de la Terre ! Et tu vas ressortir.","tutombesaucentredelaterreettuvasressortir"),
(3.9,8.3,"Le trou le plus profond du monde s'arrête ici, à douze kilomètres.","letrouleplusprofonddumondesarreteiciakm"),
(8.7,12.9,"Ici naissent les diamants, bien plus bas que nos mines.","icinaissentlesdiamantsbienplusbasquenosmines"),
(13.3,17.7,"Puis la roche coule, aussi lentement que poussent tes ongles.","puislarochecouleaussilentementquepoussenttesongles"),
(18.1,22.7,"Ensuite, un océan de fer liquide. Il fait marcher ta boussole.","ensuiteunoceandeferliquideilfaitmarchertaboussole"),
(23.1,27.5,"Le cœur est chaud comme la surface du Soleil. Mais il est solide !","lecoeurestchaudcommelasurfacedusoleilmaisilestsolide"),
(27.9,32.4,"Et au centre, tu ne pèses plus rien. Tu flottes !","etaucentretunepesesplusrientuflottes"),
(32.8,35.2,"Trente-huit minutes plus tard, tu ressors !","minutesplustardturessors"),
(35.4,37.9,"Et toi, tu voudrais ressortir où ?","ettoituvoudraisressortirou")]
import difflib,unicodedata
nz=lambda s:re.sub(r'[^a-z]','',unicodedata.normalize('NFD',s.lower().replace('œ','oe').replace('kilomètres','km')).encode('ascii','ignore').decode())
def pauses(x,sr,mx=.26):
    h=int(.01*sr);e=np.array([np.abs(x[i:i+h]).max() for i in range(0,len(x)-h,h)]);q=e<.012;out=[];i=0;cuts=[];longest=0
    while i<len(q):
        j=i
        while j<len(q) and q[j]:j+=1
        if j>i:
            longest=max(longest,(j-i)*.01)
            if (j-i)*.01>mx:cuts.append((i*h+int(mx/2*sr),j*h-int(mx/2*sr)))
        i=max(j,i+1)
    p=0
    for a,b in cuts:out.append(x[p:a]);p=b
    return np.concatenate(out+[x[p:]]),longest
out=np.zeros(int(38*44100));SP=0.9
for a,b,s,ref in S:
    best=None
    for k in range(6):
        x,sr=say(s,5,SP,24);x,lp=pauses(x,sr);L=len(x)/sr;tx=hear(x,sr);q=difflib.SequenceMatcher(None,ref,nz(tx)).ratio();sd=v.f0(x,sr)[1]
        sc=q*10+min(sd,5)*.2-max(0,L-(b-a))*12
        if best is None or sc>best[0]:best=(sc,x,L,sd,tx,lp)
    _,x,L,sd,tx,lp=best;x=x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.14
    f=int(.012*sr);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f)
    n=int(a*sr);x=x[:len(out)-n];out[n:n+len(x)]+=x
    print(f'>{a} L{L:.2f}/{b-a:.2f} sd{sd:.1f} pause{lp:.2f}',tx)
sf.write('voix.wav',out,44100)
