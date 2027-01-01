import sys;sys.path.insert(0,'lib')
from st import *
import soundfile as sf,sys
S=[(0.1,4.3,"Tu tombes sur Vénus. Au sol, la meilleure sonde a tenu combien de temps ?","tutombessurvenusausollameilleuresondeatenucombiendetemps"),
(4.7,9.1,"Là-haut, des vents à trois cent soixante kilomètres heure. Et des nuages d'acide !","lahautdesventsakilometresheureetdesnuagesdacide"),
(9.5,13.9,"Plus bas, surprise ! La pression est la même que chez toi.","plusbassurpriselapressionestlamemequecheztoi"),
(14.3,18.7,"Mais il pleut de l'acide. Il s'évapore avant de toucher le sol.","maisilpleutdelacideilsevaporeavantdetoucherlesol"),
(19.1,24.4,"Ensuite, tu tombes au ralenti. L'air est si épais qu'il ressemble à un liquide.","ensuitetutombesauralentilairestsiepaisquilressembleaunliquide"),
(25.0,29.9,"En bas, il fait si chaud que le plomb fond tout seul.","enbasilfaitsichaudqueleplombfondtoutseul"),
(30.3,34.1,"Réponse B ! La sonde a tenu cent vingt-sept minutes.","reponseblasondeatenuminutes"),
(34.5,37.9,"Et toi, tu vivrais dans ses nuages ?","ettoituvivraisdanssesnuages")]
import difflib,unicodedata
nz=lambda s:re.sub(r'[^a-z]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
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
