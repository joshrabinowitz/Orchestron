"""Evening Waltz, an original piece composed for these players by an AI, ant:opus-5.6:~low, 2026. Run it to check it.

G major, 96 bars of 3 beats: introduction 1-4, theme 5-20, theme with a second tune under it 21-36, middle in E minor
37-60, bridge 61-64, full return 65-80, ending 81-96. The tunes, second tunes, chords, and bass are written out below.
voicings() then fits three inner voices to each chord, moving each as little as it can.

Notes are pitch and length in beats; r is a rest; '|' ends a bar. Chords are name:beats (a whole bar if no beats).
"""
from itertools import combinations
PC=dict(zip('C C# Db D D# Eb E F F# G G# Ab A A# Bb B'.split(),(0,1,1,2,3,3,4,5,6,7,8,8,9,10,10,11)))
BARS=96
CALL='D4 2 B3 1 | Eb4 2 C4 1 | D4 2 G4 1 | F#4 3'
ASK='D5 2 B5 1 | A5 2 F#5 .5 G5 .5 | B4 2 G5 1 | F#5 2 D5 .5 E5 .5 | E5 1.5 F#5 .5 G5 1 | D5 2 G5 1 | C6 1.5 B5 .5 A5 1 | G5 1 F#5 2'
ANSWER='D5 2 B5 1 | A5 2 F#5 .5 G5 .5 | B5 2 E6 1 | D6 1.5 C6 .5 B5 1 | C6 2 G5 1 | A5 1.5 G5 .5 C5 1 | D5 1 B5 1 A5 1 | '
DARK='B3 1.5 C4 .5 B3 1 | E4 2 C4 1 | A3 1.5 B3 .5 A3 1 | D4 2 B3 1 | G3 1.5 A3 .5 G3 1 | C4 2 A3 1 | F#3 1 A3 1 C4 1 | B3 2 r 1'
RISE='B4 1.5 C5 .5 B4 1 | E5 2 C5 1 | A4 1.5 B4 .5 A4 1 | D5 2 B4 1 | G#5 1.5 F#5 .5 E5 1 | A5 2 E5 1 | A#5 1.5 B5 .5 C#6 1 | B5 2 A5 1'
PEAK='G5 1.5 A5 .5 G5 1 | A5 1.5 B5 .5 A5 1 | B5 1.5 C6 .5 B5 1 | E6 2 B5 1 | C6 1.5 D6 .5 E6 1 | E6 1.5 C#6 .5 E6 1 | D6 3 | C6 2 A5 1'
BRIDGE='A5 2 E5 1 | G5 2 D5 1 | Eb5 2 G5 1 | D5 1 E5 1 F#5 1'
END='C6 2 A5 1 | D6 2 B5 1 | B5 1.5 A5 .5 G5 1 | G5 2 E5 1 | D5 1 B5 1 A5 1 | G5 3'
LAST='D5 2 B5 1 | A5 2 G5 1 | D5 2 B5 1 | G5 2 Eb5 1 | D5 3 | E5 3 | D5 2 B5 1 | A5 3 | G5 6'
UNDER='B3 1.5 C4 .5 D4 1 | F#4 1 E4 .5 D4 .5 A3 1 | G3 1 A3 .5 B3 .5 E4 1 | D4 1.5 C4 .5 B3 1 | G3 1 C4 1 E4 1 | G4 1.5 F#4 .5 D4 1 | E4 1.5 D4 .5 C4 1 | C4 2 A3 1 | '
UNDER2='B3 1.5 C4 .5 D4 1 | F#4 1 D#4 1 B3 1 | E4 1.5 F#4 .5 G4 1 | G4 2 D4 1 | C4 1 E4 1 G4 1 | Eb4 1.5 D4 .5 C4 1 | B3 1 D4 1 C4 1 | B3 3'
REPLY='E3 1 G3 1 B3 1 | E3 1 A3 1 G3 1 | F#3 1 D3 1 E3 .5 F#3 .5 | G3 1 B3 1 D4 1 | D4 1 B3 1 D4 1 | C4 1.5 B3 .5 A3 1 | C#4 1 E4 1 F#4 1 | D#4 1 B3 1 F#3 1'
HORN='D4 3 | D#4 3 | E4 3 | F#4 3 | G4 3 | G4 2 D4 1 | E4 2 G4 1 | D4 1 C4 2 | B3 3 | F#4 3 | G4 3 | D4 3 | C4 3 | C4 3 | B3 2 C4 1 | Bb3 3 | A3 3 | B3 3'
CHORDS=('G | Cm6/G | G | D7 | '
 +(A1:='G | D/F# | Em | Bm/D | C | G/B | Am7 | D7sus:1 D7:2 | ')+(A2:='G | B7/F# | Em | G7/F | C/E | Cm6/Eb | G/D:2 D7:1 | ')+'G | '+A1+A2+'G | '
 +'Em | Am | D7 | G | C | F#m7b5 | B7 | Em | Em | Am | D7 | G | E7/G# | Am | F#7/A# | B7 | '
 +'C | D/C | Bm7/D | Em | C | A7/C# | G/D | D7 | Am7/D | G/D | Am7b5/C | D7 | '
 +A1.replace('D/F#','B7/F#')+A2.replace('B7/F#','B7/D#')+'Eb | F | G | Em7 | Am7 | G/D:2 D7:1 | G | G | Cm6/G | G | Cm/G | G | C/G | G | D7/G | G | G')
# the bass, one note a bar, as the cellos sound it; the double bass is an octave lower
WALK='G3 F#3 E3 D3 C3 B2 A2 D3 ';WALK2='G3 F#3 E3 F3 E3 Eb3 D3 G2 '
BASS=('G2 G2 G2 D3 '+(WALK+WALK2)*2+'E3 A2 D3 G2 C3 F#2 B2 E2 E3 A2 D3 G2 G#2 A2 A#2 B2 C3 C3 D3 E3 C3 C#3 D3 D3 D3 D3 C3 D3 '
 +WALK+'G3 D#3 E3 F3 E3 Eb3 D3 Eb3 F3 G3 E3 A2 D3 G2'+' G2'*10).split()
KIND={'':(0,4,7),'m':(0,3,7),'7':(0,4,7,10),'m7':(0,3,7,10),'m6':(0,3,7,9),'m7b5':(0,3,6,10),'7sus':(0,5,7,10)}
def pitch(p):return 12*int(p[-1])+12+PC[p[:-1]]
def line(text,first):
    """[(beat, length, pitch)], starting at bar `first`, checking every bar"""
    out=[];t=start=(first-1)*3
    for b in text.strip(' |').split('|'):
        w=b.split();at=t
        for p,d in zip(w[::2],w[1::2]):
            if p!='r':out.append((t,float(d),pitch(p)))
            t+=float(d)
        assert (t-at)%3==0,(first,b)
    return out
def chords():
    out=[];t=0
    for i,b in enumerate(CHORDS.split('|')):
        for c in b.split():
            name,_,d=c.partition(':');name=name.split('/')[0];r=name[:2] if name[1:2] in('#','b') else name[:1]
            out.append((t,float(d or 3),[(PC[r]+x)%12 for x in KIND[name[len(r):]]],pitch(BASS[i])));t+=float(d or 3)
        assert t==(i+1)*3,(i+1,b)
    assert t==BARS*3==len(BASS)*3,(t/3,len(BASS))
    return out
TUNE=line(CALL,1)+line(ASK+' | '+ANSWER+'G5 3',5)+line(ASK+' | '+ANSWER+'G5 3',21)+line(DARK,37)+line(RISE,45)+line(PEAK,53)+line(BRIDGE,61)+line(ASK+' | '+ANSWER+'G5 3',65)+line(END,81)+line(LAST,87)
def at(v,t):return next((n for s,d,n in v if s-.01<=t<s+d-.01),None)
def parallel(a,b,c,d):return a!=c and b!=d and (a-b)%12 in(0,7) and (a-b)%12==(c-d)%12 and (c>a)==(d>b)
def voicings():
    H=chords();best={None:(0,[])}
    for t,d,pcs,bass in H:
        tune=[n for s,l,n in TUNE if s<t+d-.01 and s+l>t+.01];cello=109<=t<132;hi=76 if cello else min(71,min(tune)-1) if min(tune)>65 else 71;lo=57 if cello else 52
        new={}
        for v in combinations([n for n in range(lo,hi+1) if n%12 in pcs],3):
            if v[2]-v[0]>16 or v[0]<=bass:continue
            have={n%12 for n in v}|{bass%12}
            need=60*(pcs[1] not in have)+(50*(pcs[3] not in have) if len(pcs)>3 else 0)+6*(pcs[2] not in have)+12*(3-len({n%12 for n in v}))
            need+=9*sum(abs(n-m)%12 in(1,11) for n in v for m in tune)+4*(v[1]-v[0]<3)+4*(v[2]-v[1]<3)+.25*abs(sum(v)/3-(66 if cello else 61))
            for old,(c,path) in best.items():
                k=c+need
                if old:
                    k+=sum(abs(a-b)*.8+(abs(a-b)>4)*5 for a,b in zip(old,v));pb,pt=path[-1][3],at(TUNE,t-.1);nt=at(TUNE,t)
                    P=list(zip(old,v));k+=30*sum(parallel(a,pb,b,bass) for a,b in P)+30*sum(parallel(x[0],y[0],x[1],y[1]) for x,y in combinations(P,2))
                    if pt and nt:k+=20*sum(parallel(a,pt,b,nt) for a,b in P)
                if v not in new or k<new[v][0]:new[v]=(k,path+[(t,d,v,bass)])
        # keep the best few, or this grows without end
        best=dict(sorted(new.items(),key=lambda x:x[1][0])[:60]);assert best,('no voicing',t/3+1)
    return min(best.values(),key=lambda x:x[0])[1]
def join(v): # hold a repeated note through a chord change inside a bar
    out=[]
    for s,d,n in v:
        if out and out[-1][2]==n and abs(out[-1][0]+out[-1][1]-s)<.01 and s%3:out[-1]=(out[-1][0],out[-1][1]+d,n)
        else:out.append((s,d,n))
    return out
def parts():
    V=voicings();bar=lambda v,*spans:[x for x in v if any(3*a-3-.01<=x[0]<3*b-.01 for a,b in spans)]
    low,mid,high=[join([(t,d,v[i]) for t,d,v,_ in V]) for i in range(3)]
    bass=join([(t,d,b) for t,d,_,b in V]);bass=[x for x in bass if x[0]<282]+[(282,6,43)]
    soft=lambda v:[(s,d*.97,n) for s,d,n in v]
    def ripple(a,b,n): # broken chords, n notes a beat, up then down
        shape={2:(0,1,2,1,2,1),3:(0,1,2,1,0,1,2,1,0)}[n];o=[]
        for t,d,v,_ in V:
            if 3*a-3<=t<3*b:o+=[(t+i/n,1/n,v[shape[round((t%3)*n)+i]]) for i in range(round(d*n))]
        return o
    waltz=lambda v:[(s+k,.7,n) for s,d,n in v if d==3 for k in(1,2)] # beats 2 and 3
    def below(a,b): # the tune's shadow: the chord note at least a third under it; passing notes stay put
        o=[]
        for s,d,n in bar(TUNE,(a,b)):
            pcs=next(p for t,l,p,_ in chords() if t-.01<=s<t+l-.01)
            if n%12 not in pcs and o and n-o[-1][2]>2:o[-1]=(o[-1][0],s+d-o[-1][0],o[-1][2]);continue
            if n%12 not in pcs:o.append((s,d,next(m for m in(n-3,n-4) if m%12 in(0,2,4,6,7,9,11))));continue
            o.append((s,d,next(m for m in range(n-3,0,-1) if m%12 in pcs)))
        return o
    T=lambda *s:bar(TUNE,*s);under=lambda b:line(UNDER+UNDER2,b);up=lambda v,k:[(s,d,n+k) for s,d,n in v]
    full=[x for x in under(65) if int(x[0]//3)+1 not in(66,74)]+line('F#4 1 D#4 1 B3 1',66)+line('F#4 2 B3 1',74);full=[x for x in full if x[0]<237]
    chime=lambda b,v:[(3*b-3+i*.5,.5,pitch(p)) for i,p in enumerate(v.split())]
    out={
     'Flute':T((5,20),(29,36),(53,60),(65,86),(93,96)),
     'Oboe':T((21,28),(45,52),(61,64))+T((65,86))+T((91,92)),
     'Clarinet':T((1,4))+soft(bar(mid,(13,20)))+under(21)+soft(bar(low,(37,44)))+ripple(45,60,2)+soft(bar(low,(61,64)))+full+soft(bar(low,(80,86)))+up(T((89,90)),-12),
     'Viola':ripple(1,36,2)+waltz(bar(low,(37,44)))+soft(bar(low,(45,52)))+ripple(53,64,2)+ripple(65,82,3)+ripple(83,92,2)+soft(bar(low,(93,96))),
     'Viola 2':soft(bar(high,(5,36)))+waltz(bar(mid,(37,44)))+soft(bar(high,(45,94))),
     'Cello':bar(bass,(1,36))+T((37,44))+line(REPLY,45)+bar(bass,(53,64))+full+bar(bass,(80,96)),
     'Cello 2':bar(bass,(5,20))+bar(bass,(21,96)),
     'Bass':up(bar(bass,(5,36)),-12)+[(s,1 if 108<=s<132 else d,n-12) for s,d,n in bar(bass,(37,96))],
     'Bassoon':soft(bar(low,(13,36)))+bar(bass,(37,44))+soft(bar(low,(45,52)))+bar(bass,(53,64))+soft(bar(low,(65,86))),
     'Horn':soft(bar(mid,(21,36)))+waltz(bar(high,(37,44)))+soft(bar(mid,(45,64)))+line(HORN,65)+soft(bar(mid,(83,92))),
     'Violin':soft(bar(high,(45,52)))+up(T((53,60),(65,86)),-12),
     'Flute 2':below(29,36)+below(53,60)+below(65,86)+below(93,94),
     'Trumpet':soft(bar(high,(57,60),(73,82))),
     'Trombone':soft(bar(low,(57,60),(73,83))),
     'Timpani':[(3*b-3,d,n) for b,d,n in((57,1,43),(59,3,50),(60,3,50),(65,1,43),(69,1,43),(72,2,50),(73,1,43),(79,2,50),(82,2,43),(85,2,50),(86,2,43))],
     'Celesta':chime(20,'G5 B5 D6 G6 D6 B5')+chime(36,'G5 B5 D6 G6 D6 B5')+up(T((61,64)),12)+up(T((87,88)),12)+chime(91,'G5 B5 D6 G6 D6 B5')+chime(95,'G5 B5 D6 G6 B6 D7')}
    return {k:sorted(v) for k,v in out.items()},[(t,d,n) for t,d,v,b in V for n in(*v,b)]
# the first baritone's long notes: 'beat note length', as in songs.py
SING=['180 E4 3, 183 D4 3, 186 D#4 3, 189 D4 3, 237 D#4 3, 240 C4 3, 243 D4 3, 258 D4 3, 261 D#4 3, 264 D4 3, 267 D#4 3, 270 D4 3, 273 E4 3, 276 D4 6, 282 B3 6']
# the soprano's
HIGH='180 C5 3, 183 B4 3, 186 C5 3, 189 A4 3, 237 G4 3, 240 A4 3, 243 B4 3, 270 B4 3, 273 C5 3, 276 B4 3, 279 A4 3, 282 G4 6'
if __name__=='__main__':
    N='C C# D Eb E F F# G G# A Bb B'.split();name=lambda n:N[n%12]+str(n//12-1);P,harm=parts()
    print(BARS,'bars, all lengths right')
    for k,v in P.items():
        print(k.ljust(9),len(v),'notes',name(min(x[2] for x in v)),'to',name(max(x[2] for x in v)),'overlaps',sum(a[0]+a[1]>b[0]+.01 for a,b in zip(v,v[1:])))
    V=voicings();print('inner voices:');print(' '.join(f'{int(t//3)+1}:'+'.'.join(map(name,(b,*v))) for t,d,v,b in V))
    print('parallels, tune and bass:',[int(b[0]//3)+1 for a,b in zip(V,V[1:]) if (p:=at(TUNE,b[0]-.1)) and (q:=at(TUNE,b[0])) and parallel(p,a[3],q,b[3])])
    print('parallels, inner and bass:',[int(b[0]//3)+1 for a,b in zip(V,V[1:]) for i in range(3) if parallel(a[2][i],a[3],b[2][i],b[3])])
    seen={}
    for i in range(BARS*6): # clashes a half step apart, on each half beat
        t=i/2;S=[(n,k) for k,v in P.items() for s,d,n in v if s-.01<=t<s+d-.05]
        for (a,j),(b,k) in combinations(S,2):
            if abs(a-b)%12 in(1,11):seen.setdefault((int(t//3)+1,t%3+1,*sorted((name(a),name(b)))),set()).update((j,k))
    print('half-step clashes:',len(seen));[print(' bar',b,'beat',x,p,q,'/'.join(sorted(w))) for (b,x,p,q),w in sorted(seen.items())]
