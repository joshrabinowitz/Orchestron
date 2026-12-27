"""Build songs/*.js: download the free scores, then give each of the sixteen players, the first baritone, and the soprano a part.

Run: python3 tools/songs.py [output folder, default songs/]

Each song() call near the end sets one piece: tempo, length, and who plays what, as
player: (notes, intensity 0-8 at which they join, octave shift or 'auto').

The list of tuples in each call is the starting shape, one arch per phrase:
(beat where the phrase ends, peak 0-1, where the peak falls 0-1, speed). The default is
(..., .6, 1): peak a little past the middle, normal speed. 0 starts at the peak; 1 ends on it.
"""
import json,os,subprocess,sys,zipfile
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
from midi import load
OUT=sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,'..','songs');os.makedirs(OUT,exist_ok=True)
M=os.path.join(HERE,'cache','scores','');os.makedirs(M,exist_ok=True)
SCORES={'grieg':'GriegE/O46/Dans_l_antre_du_roi_de_la_montagne/Dans_l_antre_du_roi_de_la_montagne.mid','toccata':'BachJS/BWV565/ToccataFugue/ToccataFugue.mid',
 'elise':'BeethovenLv/WoO59/fur_Elise_WoO59/fur_Elise_WoO59.mid','sym5':'BeethovenLv/O67/Symphony5_1/Symphony5_1.mid','sym7':'BeethovenLv/O92/Symphony7_2/Symphony7_2.mid',
 'gym':'SatieE/gymnopedie_1/gymnopedie_1.mid','nacht1':'MozartWA/KV525/eine-kleine-nachtmusik-mvt1/eine-kleine-nachtmusik-mvt1.mid',
 'moonlight1':'BeethovenLv/O27/moonlight/moonlight-mids.zip','bach-air-score':'BachJS/BWV1068/bach-air/bach-air-mids.zip'}
for name,path in SCORES.items():
    if os.path.exists(M+name+'.mid'):continue
    got=M+name+path[-4:];subprocess.run(['curl','-sfL','-m','60','-o',got,'https://www.mutopiaproject.org/ftp/'+path],check=True)
    if got.endswith('.zip'):
        with zipfile.ZipFile(got) as z:data=z.read(next(n for n in z.namelist() if os.path.basename(n)==name+'.mid'))
        open(M+name+'.mid','wb').write(data)
ORD='Violin Viola Cello Bass Flute Oboe Clarinet Bassoon Horn Trumpet Trombone Timpani'.split()+['Viola 2','Cello 2','Flute 2']
REG=dict(zip(ORD,[76,62,50,36,82,74,67,48,58,68,50,45,58,48,73]));LO=dict(zip(ORD,[55,48,36,28,60,58,46,34,41,54,40,38,48,36,60]));HI=dict(zip(ORD,[100,84,76,60,98,91,79,72,77,84,71,57,81,72,88]))
REG['Celesta'],LO['Celesta'],HI['Celesta']=84,60,108 # sits after the singer in each file, so it is not in ORD
def tr(f,a,b,off=0):
    return [[(s-a+off,d,n) for s,d,n,v in t[2] if a-1e-6<=s<b-1e-6] for t in load(M+f+'.mid')[0]]
def top(v,hi=True):
    o={}
    for s,d,n in v:
        k=round(s*48)
        if k not in o or (n>o[k][2])==hi and n!=o[k][2]:o[k]=(s,d,n)
    return [o[k] for k in sorted(o)]
def rest(v):t=set(top(v));return [x for x in v if x not in t]
def roots(voices,L,w):
    out=[];last=(0,3)
    for i in range(round(L/w)):
        a,b=i*w,i*w+w;h=[0]*12;low=None
        for v in voices:
            for s,d,n in v:
                o=min(b,s+d)-max(a,s)
                if o>0:
                    h[n%12]+=o
                    if low is None or n<low:low=n
        if low is None:out.append(last);continue
        best=max(((h[r]*1.2+max(h[(r+q)%12]*1.0 for q in[t])+h[(r+7)%12]*.8+h[(r+10)%12]*.3+(.35*sum(h) if r==low%12 else 0),r,t) for r in range(12) for t in(3,4)))
        last=(best[1],best[2]);out.append(last)
    return out
# The first baritone, written by hand: he sings only in the slow, lyrical pieces, at chosen moments: long quiet notes
# under other players and a few phrases of the tune. 'beat note length', or (player or 'tune', from, to, semitones to move)
VOX={'air':['52 A3 1, 53 B3 2, 55 C#4 1, 56 A#3 1, 57 B3 3, 72 A3 1, 73 G3 1, 74 F#3 2.5'],
 'moonlight':['147 C#3 1, 148 C3 2, 150 D#3 1, 151 C#3 1, 152 C3 2, 154 D3 1, 155 C#3 1, 156 C3 2.5, 192 G#3 4, 196 A3 2, 198 G#3 5, 272 C#3 5'],
 'gymnopedie':['36 B3 3, 39 A3 3, 42 B3 3, 45 A3 3, 117 B3 3, 120 A3 3, 123 G#3 3, 126 E3 3, 129 A3 3, 138 A3 5'],
 'seventh':[('Viola', 68, 99, 0), '207 D3 2, 209 C#3 1, 210 B2 1, 211 C#3 1, 212 D3 1, 213 E3 1, 214 F#3 1, 215 G#3 1, 216 B3 1, 217 A3 1.5, 447 E4 2, 449 C#4 1, 450 A3 1, 451 C#4 1, 452 C#4 1, 453 B3 2, 455 A3 1, 456 G#3 1, 457 A3 1, 458 B3 1, 459 C#4 1, 460 D4 1, 461 E4 1, 462 D4 1, 463 C#4 1.5']}
import evening;VOX['evening']=evening.SING
# The soprano, also written by hand, and even more sparing: a few long notes above the others
HIGH={'air':'0 A4 3.8, 26 C#5 1.9, 52 A4 0.95, 53 B4 1.95, 55 C#5 1.95, 57 D#5 0.95, 58 E5 1.95, 70 C#5 0.95, 71 D5 0.95, 72 A4 1.9, 74 A4 4',
 'moonlight':'92 G#4 4, 96 A4 2, 192 D#5 2, 194 E5 2, 196 A4 2, 198 C5 2, 200 C#5 4, 272 G#4 5',
 'gymnopedie':'72 D5 5, 117 G4 3, 120 A4 3, 129 A4 3, 138 A4 5',
 'seventh':'202 E5 4, 206 F#5 4, 210 E5 4, 214 B4 4, 218 C#5 5, 448 E5 4, 452 F#5 4, 456 E5 4, 460 B4 4, 464 C#5 5','evening':evening.HIGH}
def sung(lines,lo,hi,tune,P,u):
    o={}
    for x in lines:
        if isinstance(x,str):
            for y in x.split(', '):
                b,n,d=y.split();o[float(b)]=(12*int(n[-1])+12+'C C# D D# E F F# G G# A A# B'.split().index(n[:-1]),float(d))
        else:
            src,a,b,k=x;q=0;v=[]
            if src=='tune':v=top(tune)
            else:
                f=P[ORD.index(src)][1]
                for i in range(0,len(f),3):q+=f[i];v.append((q/48,f[i+2]/48,f[i+1]))
                v=top(v)
            for s,d,n in v:
                if a-.01<=s<b-.01:
                    n+=k
                    while n<lo:n+=12
                    while n>hi:n-=12
                    o[s]=(n,d)
    t=sorted(o);t=[s for i,s in enumerate(t) if i+1==len(t) or (t[i+1]-s)*u>.12] # no ornaments too short to sing
    flat=[];q=0
    for i,s in enumerate(t):
        n,d=o[s];d=min(d,t[i+1]-s) if i+1<len(t) else d;k=round(s*48);flat+=[k-q,n,max(2,round(d*48))];q=k
    return [0,flat]
def song(i,id,title,by,c1,c2,u,acc,bar,seg,L,ton,minor,pair,arc,credit,parts,harm,w,mel,swing=None,early=0,rush=None,mellow=None):
    assert arc[-1][0]==L and L%seg==0,id
    rt=roots(harm,L,w);P=[];lone={}
    def chord(ks,oct,gap=1):
        o=[];j=0
        while j<len(rt):
            e=j+1
            while e<len(rt) and rt[e]==rt[j] and (e-j)*w<bar:e+=1
            for k in ks:o.append((j*w,(e-j)*w*.95,oct+(rt[j][0]+(0,rt[j][1],7)[k]-oct)%12))
            j=e
        return o
    for p in ORD+['Celesta']:
        a=parts.get(p)
        if not a:P.append([9,[]]);continue
        v,tier,sh=a
        if v=='timp':
            v=[(s,min(d,1),n) for s,d,n in chord([0],41) if n%12 in(ton,(ton+7)%12)]
        elif isinstance(v,tuple):v=chord(v,{'Horn':53,'Trombone':46,'Trumpet':62,'Viola':57,'Clarinet':60,'Oboe':67,'Viola 2':55,'Cello 2':43,'Flute 2':69}[p])
        if sh=='auto' and v:
            av=sum(x[2] for x in v)/len(v);sh=12*round((REG[p]-av)/12)
        if p=='Clarinet' and v and sorted(x[2] for x in v)[len(v)//2]+(sh or 0)>65:sh=(sh or 0)-12 # a low, mellow clarinet: up high it bites
        o=set();groups={}
        for s,d,n in v:
            if s<L-1e-6:groups.setdefault(int(s/seg+1e-6),[]).append((s,d,n+(sh or 0)))
        for g in groups.values():
            lo,hi=min(x[2] for x in g),max(x[2] for x in g);k=0
            over=lambda k:max(0,LO[p]-lo-k)+max(0,hi+k-HI[p])
            k=min((0,12,-12,24,-24,36,-36),key=lambda k:(over(k),abs(k)))
            lone[p]=lone.get(p,0)+(over(k)>0)
            for s,d,n in g:o.add((round(s*48),n+k,max(2,round(min(d,L-s)*48))))
        flat=[];q=0
        for s,n,d in sorted(o):flat+=[s-q,n,d];q=s
        P.append([tier,flat])
    celesta=P.pop()
    if id in VOX:P+=[sung(VOX[id],47,66,mel,P,u)]
    if celesta[1]:P+=[[9,[]] for _ in range(16-len(P))]+[celesta]
    if id in HIGH:P+=[[9,[]] for _ in range(18-len(P))]+[sung([HIGH[id]],60,78,mel,P,u)] # after the celesta and the second baritone
    m=[];q=0
    for s,d,n in mel:
        m+=[round(s*48)-q,n,max(2,round(d*48))];q=round(s*48)
    o=dict(id=id,title=title,by=by,c1=c1,c2=c2,u=u,acc=acc,bar=bar,len=seg,segs=round(L/seg),ton=ton,minor=minor,pair=pair,arc=[[b,p,*(r+[.6,1][len(r):])] for b,p,*r in arc],w=w,roots=[x for r in rt for x in r],mel=m,parts=P)
    if swing:o['swing']=swing # built-in lilt for key passages: (first beat, last beat, 0 to 1 on the scale of the Swing slider)
    if early:o['early']=early # seconds the woodwinds play ahead of the beat
    if mellow:o['mellow']=mellow # players to soften: loudness, 0 to 1; they also sound darker and are never brought forward
    if rush:o['rush']=rush # speed at the start and at the end, rising a little each section
    open(f'{OUT}/{id}.js','w').write(f'/* {title}, {by}. {credit} */\n(window.SONGS=window.SONGS||[])[{i}]={json.dumps(o,ensure_ascii=False,separators=(",",":"))};\n')
    print(id.ljust(10),'segments wider than range:',{k:v for k,v in lone.items() if v},'jumps',sum(1 for t,x in P for a in range(3,len(x),3) if x[a] and abs(x[a+1]-x[a-2])>16),'segs',o['segs'],'~%ds'%(L*u/(1+(max(acc,1.15)-1)*.5)),'melody',len(mel),'| notes',' '.join(f'{p[:4]}:{len(x[1])//3}/t{x[0]}' for p,x in zip(ORD,P)),'|',''.join('C C# D Eb E F F# G Ab A Bb B'.split()[a]+('m ' if b==3 else ' ') for a,b in rt[:10]))
CC='Notes converted from the Mutopia Project edition: %s'
def cover(own,other,n=8): # where a player rests for a whole section, they take another's line
    busy={int(q/n) for s,d,_ in own for q in(s,s+d-.01)}
    return own+[x for x in top(other) if int(x[0]/n) not in busy]
part=lambda v,*spans:[x for x in v if any(a<=x[0]<b for a,b in spans)] # only these beats
MU='https://www.mutopiaproject.org/ftp/'
A='auto'
# 1 Grieg: piano score, orchestrated here
a,b=tr('grieg',4,356);m=top(a);lh=top(b,False);up=rest(a)+rest(b)
song(0,'grieg','In the Hall of the Mountain King','Edvard Grieg, 1875','Begins as tiptoe: low, slow, plucked','Ends as a stampede',.44,2.0,4,16,352,11,1,1,[(48,.2),(96,.32),(144,.48),(192,.62),(240,.8),(288,.92),(352,1,1)],CC%MU+'GriegE/O46/Dans_l_antre_du_roi_de_la_montagne/ (CC0), a piano score orchestrated for fifteen players.',
 {'Bassoon':(m,0,A),'Cello':(m,0,A),'Bass':(lh,0,A),'Viola':(top(up),1,A),'Viola 2':(rest(up),1.8,A),'Cello 2':(lh,1.4,A),'Flute 2':(m,4,A),'Clarinet':(m,2,A),'Oboe':(m,3,A),'Violin':(m,3,A),'Horn':((0,2),4,0),'Flute':(m,5,A),'Trombone':(lh,5,A),'Timpani':('timp',5,0),'Trumpet':((0,2),6,0)},[a,b],2,m)
# 2 Toccata: organ
a,b,p=tr('toccata',0,576);m=top(a);l=top(b)
song(1,'toccata','Toccata and Fugue in D minor','Johann Sebastian Bach, c. 1705','Begins as a thunderclap','Ends as the whole storm',1.25,1.1,4,8,576,2,1,1,[(12,1,0),(48,.7),(88,.85),(120,1,.8),(176,.5,.6,1.4),(240,.7,.6,1.4),(304,.5,.4,1.4),(336,.35,.6,1.4),(408,.75,.6,1.4),(464,.7,.6,1.4),(504,.9,.8,1.4),(576,1,1)],CC%MU+'BachJS/BWV565/ToccataFugue/ (CC0), an organ score orchestrated for fifteen players.',
 {'Violin':(m,0,A),'Oboe':(m,0,A),'Cello':(l,0,A),'Viola':(rest(a)+l,0,A),'Bass':(p+top(b,False),0,A),'Bassoon':(top(b,False),0,A),'Flute':(m,3,A),'Flute 2':(rest(a),1.5,A),'Viola 2':(rest(a)+rest(b),1.5,A),'Cello 2':(p,1,A),'Clarinet':(rest(a)+m,3,A),'Trombone':(p,2,A),'Horn':(rest(a)+rest(b),2,A),'Trumpet':([x for x in m if x[1]>=.45],4,A),'Timpani':(p,4,12)},[a,b,p],1,cover(cover(m,l,4),p,4),swing=[(112,120,.25),(496,504,.25),(544,560,.3)])
# 3 Für Elise: the pickup moves to the end of an empty bar
a,b=tr('elise',0,161,1);m=top(a);l=b
bas=[(s,1.4,n) for s,d,n in top(b,False) if abs((s/1.5)%1)<.02]
song(2,'elise','Für Elise','Ludwig van Beethoven, 1810','Begins as a question','Ends still asking',1.0,1.1,1.5,6,162,9,1,.5,[(13,.45),(37,.6),(58,.85,.7),(91,.5),(127,1),(162,.4,.4)],CC%MU+'BeethovenLv/WoO59/fur_Elise_WoO59/ (CC0), a piano score orchestrated for fifteen players.',
 {'Oboe':(m,0,A),'Cello':(l,0,-12),'Bass':(bas,0,A),'Violin':(m,2,A),'Viola':(rest(a)+l,2,-12),'Clarinet':(m,4,A),'Flute':(m,5,A),'Flute 2':(l,3,A),'Viola 2':((0,1),2.4,0),'Cello 2':(bas,1.5,A),'Bassoon':(l,4,-12),'Horn':((0,2),3,0),'Trombone':((0,),6,0),'Trumpet':((1,),7,0),'Timpani':('timp',6,0),'Celesta':(part(m,(80,91),(146,162)),0,12)},[a,b],1.5,m)
# 4 Symphony 5: Beethoven's own parts; the trombone takes second violin an octave down
t=tr('sym5',0,1016)
# where a score writes two notes for the flutes, the second flute takes the lower; the second viola takes second violin; the second cello the lower bassoon and cello notes
o5=lambda t:{'Flute':(top(t[0]),0,0),'Flute 2':(rest(t[0]),0,0),'Viola 2':(top(t[8]),0,0),'Cello 2':(rest(t[10])+rest(t[3]),0,0),'Oboe':(t[1],0,0),'Clarinet':(t[2],0,0),'Bassoon':(t[3],0,0),'Horn':(t[4],0,0),'Trumpet':(t[5],0,0),'Timpani':(t[6],0,0),'Violin':(t[7],0,0),'Trombone':(top(t[8]),0,-12),'Viola':(t[9],0,0),'Cello':(t[10],0,0),'Bass':(t[11],0,-12)}
def lead(v):
    o={}
    for x in v:
        for s,d,n in x:
            k=round(s*48)
            if k not in o or n>o[k][2]:o[k]=(s,d,n)
    return [o[k] for k in sorted(o)]
p5=o5(t);p5['Clarinet']=(cover(t[2],t[7]),0,0);p5['Flute']=(cover(top(t[0]),t[7]),0,0);p5['Flute 2']=(cover(rest(t[0]),t[8]),0,0)
song(3,'fifth','Symphony No. 5','Ludwig van Beethoven, 1808','Begins with a knock','Ends with the door down',.33,1.15,2,8,1016,0,1,1,[(48,.8,0),(118,.9,.7),(186,.55,.8),(248,1,.5),(340,.9,.8),(390,.7),(456,.3,.3),(496,1,.9),(536,.8,0),(606,.9,.7),(676,.6,.8),(748,1,.5),(830,.95),(940,1),(1016,1,1)],CC%MU+'BeethovenLv/O67/Symphony5_1/ (CC0), full orchestral score. The trombone borrows the second violin part; the flute and clarinet cover the first violin where they would rest.',p5,t,2,cover(lead([t[7]]),lead(t[:4]),2),mellow={'Violin':.6})
# 5 Moonlight
a,b=tr('moonlight1',0,280);ar=[x for x in a if x[1]<.34 and abs(x[0]*3-round(x[0]*3))<.02];m=[x for x in a if x not in ar];bl=top(b,False)
song(4,'moonlight','Moonlight Sonata','Ludwig van Beethoven, 1801','Begins underwater','Ends just at the surface',1.0,1.0,4,8,280,1,1,1,[(20,.3),(60,.5),(92,.6),(112,.75),(148,1,.5),(168,.4),(216,.65),(240,.55),(280,.35,.2)],CC%MU+'BeethovenLv/O27/moonlight/ by Stewart Holmes, orchestrated for fifteen players. This file is licensed CC BY-SA 4.0.',
 {'Viola':(ar,0,0),'Clarinet':(ar,3,0),'Violin':(top(m),0,A),'Cello':(bl,0,A),'Bass':(bl,0,A),'Oboe':(top(m),2,0),'Flute':(top(m),5,12),'Flute 2':(top(m),3,A),'Viola 2':((1,2),1.6,0),'Cello 2':(top(b),1,A),'Horn':((0,2),2,0),'Bassoon':(top(b),3,A),'Trombone':((0,),6,0),'Trumpet':((1,),7,0),'Timpani':('timp',6,0),'Celesta':(part(top(m),(218,237)),0,12)},[a,b],2,cover(top(m),ar,4)) # the tune, and the ripples where it rests
# 6 Gymnopedie
a,b=tr('gym',0,144);ch=[x for x in a if abs(x[0]%3-1)<.01 and x[1]==2];m=[x for x in a if x not in ch]
song(5,'gymnopedie','Gymnopédie No. 1','Erik Satie, 1888','Begins without hurrying','Ends without arriving',.86,1.0,3,12,144,2,0,1,[(12,.35),(39,.6),(63,.55),(84,.75),(120,1),(144,.4,.2)],CC%MU+'SatieE/gymnopedie_1/ (CC0), a piano score orchestrated for fifteen players.',
 {'Viola':(top(ch),0,0),'Clarinet':(top(rest(ch)),0,0),'Horn':(top(ch,False),0,0),'Bass':(b,0,A),'Cello':(b,0,A),'Oboe':(top(m),0,0),'Flute':(top(m),2,0),'Flute 2':(top(ch),2.4,A),'Viola 2':(top(rest(ch)),1.2,0),'Cello 2':((2,),1.8,0),'Violin':(top(m),4,0),'Bassoon':(top(ch,False),4,0),'Trombone':((0,),6,0),'Trumpet':((1,),7,0),'Timpani':(b,6,A),'Celesta':(part(top(m),(96,108)),0,12)},[a,b],3,top(m),early=.03)
# 7 Nachtmusik: string parts, winds doubling
q=tr('nacht1',0,768)
def quart(q,hvy):return {'Violin':(q[0],0,0),'Clarinet':(top(q[1]),0,0),'Viola':(q[2],0,0),'Cello':(q[3],0,0),'Bass':(top(q[3],False),0,-12),'Oboe':(top(q[1]),2,0),'Flute':(top(q[0]),4,0),'Flute 2':(top(q[1]),3,A),'Viola 2':(top(q[1]),1.2,0),'Cello 2':(top(q[3]),2,A),'Bassoon':(top(q[3]),3,0),'Horn':((0,2) if hvy else top(q[2]),3,0),'Trombone':(top(q[2]),5,-12),'Trumpet':((0,2),6,0),'Timpani':('timp',5,0)}
song(6,'nachtmusik','Eine kleine Nachtmusik','Wolfgang Amadeus Mozart, 1787','Begins with a bow','Ends with a bigger bow',.573,1.1,4,16,768,7,0,1,[(40,.9,0),(80,.95,.7),(140,.5),(220,.95,.9),(260,.85,0),(300,.95,.7),(360,.5),(440,.95,.9),(480,.6,.4),(520,.75),(556,.9,0),(600,.9,.7),(660,.5),(768,1,1)],CC%MU+'MozartWA/KV525/eine-kleine-nachtmusik-mvt1/ (CC0), string parts with winds and brass added.',quart(q,1),q,2,top(q[0]))
# 8 Air
q=tr('bach-air-score',0,80)
song(7,'air','Air on the G String','Johann Sebastian Bach, c. 1730','Begins as one long breath','Ends as fifteen',1.5,1.0,4,8,80,2,0,.5,[(28,.5),(52,.8),(80,1,.7)],CC%MU+'BachJS/BWV1068/bach-air/ by jeff covey, string parts with winds and brass added. This file is licensed CC BY-SA 4.0.',quart(q,0),q,1,top(q[0]))
# 9 Bumblebee: melody entered by hand, accompaniment written for this project
E=88;F=[0,-1,-2,-3,-2,-3,-4,-5];F2=[-4,-5,-6,-7,-8,-9,-10,-11];Q=[0,-1,-2,-3,-4,1,0,-1];Rr=[0,-1,-2,-3,-4,-3,-2,-1];U=[-4,-3,-2,-1,0,1,0,-1];U2=[-4,-3,-2,-1,0,2,3,4]
bars=[(E,F,'E'),(E,F2,'E'),(E-12,F,'E'),(E-12,F2,'E')]+[(76,x,c) for x,c in[(F,'a'),(F,'a'),(Q,'a'),(Rr,'a'),(Q,'a'),(Rr,'a'),(F,'a'),(U,'E'),(F,'a'),(U2,'E')]]+[(81,x,c) for x,c in[(Q,'d'),(Rr,'d'),(Q,'d'),(Rr,'d'),(F,'d'),(U,'A'),(F,'d'),(U,'A')]]
bars+=[(81,[0]*8,'d'),(81,[1,0]*4,'B'),(81,[0]*8,'d'),(81,[1,0]*4,'B'),(81,[0,1,0,-1]*2,'A'),(81,[0,1,0,-1]*2,'A'),(81,[0,1,2,3,4,3,2,1],'A'),(81,[0,1,2,3,4,3,2,1],'A')]
bars+=[(76,F,'a'),(76,U,'E'),(76,list(range(0,8)),'E'),(76,list(range(8,16)),'E'),(76,list(range(-4,4)),'E'),(76,[5,-1,0,-1,5,5,5,5],'a')]
C={'a':(57,60,64),'E':(56,62,64),'d':(57,62,65),'A':(57,61,67),'B':(58,62,65)};RT={'a':45,'E':40,'d':38,'A':45,'B':46}
m=[];ch=[];bs=[]
for r in(0,1):
    for k,(b0,x,c) in enumerate(bars):
        t0=(k+r*len(bars))*2;m+=[(t0+z/4,.25,b0+v) for z,v in enumerate(x)]
        for h in(.5,1.5):ch+=[(t0+h,.4,n) for n in C[c]]
        bs+=[(t0,.5,RT[c]),(t0+1,.5,RT[c]+7)]
L=len(bars)*4
half=lambda z:[x for x in m if int(x[0]//4)%2==z]
low=[x for x in bs if x[0]<72]+[(s,d,n-24) for s,d,n in m if s>=72] # cello: bass line, then the tune two octaves down
song(8,'bumblebee','Flight of the Bumblebee','Nikolai Rimsky-Korsakov, 1900','Begins as one bee','Ends as the hive',.42,1.15,2,8,L,9,1,.5,[(16,.08),(32,.2,1),(56,.36,1),(72,.5,1),(88,.62,1),(112,.78,1),(144,1,1)],'Melody entered by hand after comparing transcriptions; accompaniment written for this project.',
 {'Flute':(half(0),0,0),'Clarinet':(half(1),0,0),'Bass':(bs,1,A),'Cello':(low,1.5,0),'Bassoon':(half(0),2.2,-24),'Flute 2':(half(1),2.6,0),'Cello 2':(bs,2,A),'Viola':(top(ch),3,0),'Viola 2':(rest(ch),3.4,0),'Oboe':(half(1),3.6,0),'Horn':(top(ch),4.4,0),'Trombone':((0,),5.2,0),'Timpani':('timp',6,0),'Trumpet':(top(ch),6.6,A),'Violin':(top(ch),6.8,0)},[ch,bs],2,m,rush=(.62,1.05))
# 10 Symphony 7
t=tr('sym7',0,560);p7=o5(t)
song(9,'seventh','Symphony No. 7, Allegretto','Ludwig van Beethoven, 1812','Begins as footsteps','Ends as a procession',.62,1.1,2,16,560,9,1,1,[(52,.2),(100,.4),(148,.7),(198,1),(298,.55),(368,.65,.7),(412,.4),(450,1,.4),(500,.6),(560,.4,.2)],CC%MU+'BeethovenLv/O92/Symphony7_2/ (CC0), full orchestral score. The trombone borrows the second violin part.',p7,t,2,lead([x for x in t if x]))
# 11 Sugar Plum Fairy: entered by hand, see sugarplum.py. Bars of 2 beats; the middle section is bars 21 to 32
import sugarplum
ur,ul,lr,ll=sugarplum.voices();bars=lambda v,*spans:part(v,*[(2*a-2,2*b) for a,b in spans]);MID=(21,32);TUNE=[(1,20),(33,52)]
answers=bars(ul,(23,24),(27,28));answers=[x for x in answers if x[0]%2<1.5]
run=[x for x in lr+ll if x[1]==.125 or (x[1]==1.5 and x in lr and x not in bars(lr,MID))] # the falling runs and the notes they land on
deep=[x for x in run if x in bars(run,(12,12))] # too low for the clarinet
trip=[x for x in lr if abs(x[1]-1/6)<.01];ch=[x for x in lr if x not in run and x not in trip];held=[x for x in bars(ch,MID) if x[2] in(57,59) and x in top(ch) and x in top(ch,False)]
ch=[x for x in ch if x not in held];lb=[x for x in ll if x not in run];lowB=[x for x in bars(lb,MID) if x[2] in(35,47)];lb=[x for x in lb if x not in lowB]
up,dn=bars(ur,MID),[x for x in bars(ul,MID) if x not in answers];up=[x for x in up if x[1]>.07];cad=[x for x in ur if x[1]<.07 and x[0]<64] # the fast run starts at the end of bar 32
song(10,'sugarplum','Dance of the Sugar Plum Fairy','Pyotr Ilyich Tchaikovsky, 1892','Begins on tiptoe','Ends with a curtsy',1.25,1.0,2,8,104,4,1,.5,[(8,.2),(24,.45),(32,.5),(40,.65),(64,.75,.8),(72,1,.6),(88,.85),(96,.7),(104,.8,.9)],'Notes entered by hand from a public domain edition: E. Langer, piano four hands (New York: G. Schirmer, 1918), https://archive.org/details/suiteforfullorch00tcha, orchestrated for sixteen players.',
 {'Celesta':(bars(ur,*TUNE)+bars(ul,*TUNE)+cad,0,0),'Flute':(top(up),0,0),'Flute 2':(rest(up)+top(bars(ur,(5,20),(37,52))),1.2,0),'Clarinet':(top(dn)+[x for x in run if x not in deep],0,0),'Oboe':(answers+rest(rest(dn)),0,0),'Bassoon':(deep+rest(dn),0,0),
  'Violin':(top(ch),0,0),'Viola':(top(rest(ch)),0,0),'Viola 2':(rest(rest(ch))+trip,0,0),'Cello':(top(lb),0,0),'Cello 2':(rest(lb)+[x for x in lowB if x[2]==47],0,0),'Bass':([x for x in top(lb,False) if x[2]<56]+[x for x in lowB if x[2]==35],0,0),'Horn':(held,0,0)},
 [ur,ul,lr,ll],1,cover(top([x for x in ur if x not in up]+up+dn+answers),ch,8))
# 12 Evening Waltz: composed for this orchestra, see evening.py
p,harm=evening.parts()
song(11,'evening','Evening Waltz','ant:opus-5.6:~low, 2026','Begins at dusk','Ends with the lamps lit',.72,1.05,3,12,288,7,0,1,[(12,.25),(36,.4,.7),(60,.45,.6),(84,.5,.7),(108,.6,.6),(132,.4),(156,.6,.8),(180,.85,.85),(192,.4,0),(216,.85),(246,1,.95),(258,.6,0),(288,.3,.2)],'An original piece, composed for these players by an AI, ant:opus-5.6:~low, in tools/evening.py.',
 {k:(v,{'Trumpet':5,'Trombone':4,'Flute 2':1.5}.get(k,0),0) for k,v in p.items()},[harm],1,evening.TUNE)
