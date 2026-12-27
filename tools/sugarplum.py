"""Dance of the Sugar Plum Fairy, entered by hand for tools/songs.py. Run it to check it.

Source: Tchaikovsky, The Nutcracker Suite, Op. 71a, arranged for piano four hands by E. Langer, edited by
C. Sternberg (New York: G. Schirmer, 1918; public domain), pages 24-27:
https://archive.org/details/suiteforfullorch00tcha

voices() returns four lists of (beat, length, MIDI pitch): the upper player's right and left hands, then the lower
player's right and left hands. Pitches are as they sound, with the 8va marks applied. 52 bars of 2 beats.

One bar per '/'. A note is a length then pitches (e.B5+G6), or r for a rest. '|' separates two voices in one bar.
=5 repeats bar 5; =5^ repeats it an octave up.

Differences from the print: C4 is sharp in bar 7, as in bars 15, 39, and 47 (the print leaves the sharp out).
In bar 30 the print gives the upper player A in the first chord and the lower player B; both are kept.
"""
LEN={'H':2,'Q':1.5,'q':1,'e':.5,'s':.25,'t':.125,'x':1/16,'3':1/6,'y':1/12}
BARS=52
UP_RIGHT='''H.r / H.r / H.r / H.r
/ e.r s.B5+G6 s.G5+E6 e.B5+G6 e.A5+F#6
/ e.F#5+D#6 e.G5+E6 s.G#5+D6 s.G#5+D6 e.G#5+D6
/ s.G5+C#6 s.G5+C#6 e.G5+C#6 s.F#5+C6 s.F#5+C6 e.F#5+C6
/ s.E5+B5 s.E6 s.E5+C6 s.E6 e.E5+B5 e.r
/ e.r s.C5+G5 s.E5 e.C5+G5 e.C5+F#5
/ e.D#5+F#5+C6 e.E5+G5+B5 s.C#6+G6 s.C#6+G6 e.C#6+G6
/ s.B5+D6+F#6 s.B5+D6+F#6 e.B5+D6+F#6 s.A#5+E6 s.A#5+E6 e.A#5+E6
/ s.F#5+B5+D#6 s.F#6 s.A#5+E6 s.F#6 e.B5+D#6 e.r
/ =5 / =6 / =7 / =8
/ e.r s.A#5+E6 s.F#5+C#6 e.A#5+E6 e.F#5+B5+D#6
/ e.r s.G#5+D6 s.E5+B5 e.G#5+D6 e.E5+A5+C#6
/ e.r s.F#5+C6 s.D5+A5 e.F#5+C6 e.D5+G5+B5
/ e.D#5+D#6 t.B5 t.D#6 t.F#6 t.B6 e.B5+E6 e.B5+B6
/ s.r s.E5+G5+C#6 s.r s.F#5+A5+D#6 s.r s.G5+C#6+E6 s.r s.A5+D#6+F#6
/ s.r s.B5+E6+G6 s.r s.G5+C#6+E6 s.r s.F#5+B5+D#6 e.r
/ H.r
/ Q.r e.B5+B6
/ =21 / =22 / =23 / =24
/ s.r s.E5+G5+C#6 s.r s.F#5+A5+D#6 s.r s.G5+C#6+E6 e.B5+B6
/ s.r s.F#5+A5+D#6 s.r s.G5+C#6+E6 s.r s.A5+D#6+F#6 e.B5+B6
/ s.r s.G5+C#6+E6 s.r s.A5+D#6+F#6 s.r s.B5+E6+G6 s.B5+B6 s.B5+E6+G6
/ s.C6+E6+A6 s.C6+E6+A6 s.B5+B6 s.C6+E6+A6 e.D#6+F#6+B6 x.D4 x.F#4 x.A4 x.C5 x.D5 x.F#5 x.A5 x.C6
/ x.D#4 x.F#4 x.A4 x.B4 x.D#5 x.F#5 x.A5 x.B5 x.D4 x.F#4 x.A4 x.C5 x.D5 x.F#5 x.A5 x.C6 x.D#4 x.F#4 x.A4 x.B4 x.D#5 x.F#5 x.A5 x.B5 x.F4 x.A4 x.C5 x.E5 x.F5 x.A5 x.C6 x.E6
/ x.F#4 x.A4 x.B4 x.D#5 x.F#5 x.A5 x.B5 x.D#6 x.F4 x.A4 x.C5 x.E5 x.F5 x.A5 x.C6 x.E6 x.F#4 x.A4 x.B4 x.D#5 x.F#5 x.A5 x.B5 x.D#6 x.A4 x.C5 x.D#5 x.G5 x.A5 x.C6 x.D#6 x.G6
/ y.B4 y.D#5 y.F#5 y.B5 y.D#6 y.F#6 x.A4 x.C5 x.D#5 x.G5 x.A5 x.C6 x.D#6 x.G6 y.B4 y.D#5 y.F#5 y.B5 y.D#6 y.F#6 x.D5 x.F#5 x.A5 x.C6 x.D6 x.F#6 x.A6 x.C7
/ x.D#5 x.F#5 x.A5 x.B5 x.D#6 x.F#6 x.A6 x.B6 x.D5 x.F#5 x.A5 x.C6 x.D6 x.F#6 x.A6 x.C7 x.D#5 x.F#5 x.A5 x.B5 x.D#6 x.F#6 x.A6 x.B6 e.r
/ =5^ / =6^ / =7^ / =8^ / =9^ / =10^
/ s.B6+D7+F#7 s.B6+D7+F#7 e.B6+D7+F#7 s.A#6+C#7+E7 s.A#6+C#7+E7 e.A#6+C#7+E7
/ s.B6+D#7 s.F#7 s.A#6+E7 s.F#7 e.B6+D#7 e.r
/ =5^ / =6^ / =7^ / =8^
/ e.r s.A#6+E7 s.F#6+C#7 e.A#6+E7 e.B6+D#7
/ e.r s.G#6+D7 s.E6+B6 e.G#6+D7 e.A6+C#7
/ e.r s.F#6+C7 s.D6+A6 e.F#6+C7 e.G6+B6
/ e.r t.B5 t.D#6 t.F#6 t.B6 e.B5+E6 e.r'''
UP_LEFT='''H.r / H.r / H.r / H.r
/ e.r s.E5 s.B4 e.E5 e.C5+E5
/ e.A4+C5 e.A#4+C#5 s.B4+F5 s.B4+F5 e.B4+F5
/ s.A#4+E5 s.A#4+E5 e.A#4+E5 s.A4+D#5 s.A4+D#5 e.A4+D#5
/ s.G4 s.B4+G5 s.A4 s.C5+F#5 e.G4 e.r
/ e.r s.E4 s.G4 e.E4 e.D#4
/ e.A4 e.G4 s.E5+A#5 s.E5+A#5 e.E5+A#5
/ s.D5+F#5+G#5 s.D5+F#5+G#5 e.D5+F#5+G#5 s.C#5+F#5 s.C#5+F#5 e.C#5+F#5
/ s.B4 s.D#5 s.F#5 s.r e.B4+F#5 e.r
/ =5 / =6 / =7 / =8
/ e.r s.F#4+C#5 s.A#4+E5 e.F#4+C#5 e.B4+D#5
/ e.r s.E4+B4 s.G#4+D5 e.E4+B4 e.A4+C#5
/ e.r s.D4+A4 s.F#4+C5 e.D4+A4 q.G4+B4
/ t.A5 t.F#5 t.D#5 t.B4 e.E5+G5 e.B4
/ s.E4+G4+C#5 s.r s.F#4+A4+D#5 s.r s.G4+C#5+E5 s.r s.A4+D#5+F#5 s.r
/ s.B4+E5+G5 s.r s.G4+C#5+E5 s.r s.F#4+B4+D#5 s.r e.r
/ e.r e.D#4 e.E4 s.B3 s.r
/ e.r e.C#4 e.D4 e.B4
/ =21 / =22 / =23 / =24
/ s.E4+G4+C#5 s.r s.F#4+A4+D#5 s.r s.G4+C#5+E5 s.r e.B4
/ s.F#4+A4+D#5 s.r s.G4+C#5+E5 s.r s.A4+D#5+F#5 s.r e.B4
/ s.G4+C#5+E5 s.r s.A4+D#5+F#5 s.r s.B4+E5+G5 s.r s.B4 s.B4+E5+G5
/ s.C5+E5+A5 s.C5+E5+A5 s.B4 s.C5+E5+A5 e.D#5+F#5+B5 e.r
/ H.r / H.r / H.r / H.r
/ =5^ / =6^ / =7^ / =8^ / =9^ / =10^ / =11^ / =12^ / =5^ / =6^ / =7^ / =8^
/ e.r s.F#5+C#6 s.A#5+E6 e.F#5+C#6 e.B5+F#6
/ e.r s.E5+B5 s.G#5+D6 e.E5+B5 e.A5+E6
/ e.r s.D5+A5 s.F#5+C6 e.D5+A5 e.G5+D6
/ e.r t.A5 t.F#5 t.D#5 t.B4 e.E5+G5 e.E5'''
LOW_RIGHT='''e.r e.G3+B3+E4 e.r e.A3+C4+F#4
/ e.r e.A#3+C#4+G4 e.r e.A3+C4+D#4
/ =1 / =2 / =1
/ e.r e.A#3+C#4+G4 e.r e.B3+D4+G#4
/ e.r e.C#4+E4 e.r e.D#4+F#4
/ e.B3+E4 e.A3+E4 e.B3+E4 t.E3 t.D3 t.C3 t.B2
/ e.r e.E3+G3+C4 e.r e.F#3+C4
/ e.r e.B2+E3+B3 e.r e.A#3+C#4+E4
/ e.F#3 e.G#3+B3+D4 e.r e.A#3+C#4+E4+F#4
/ e.B3+D#4+F#4 e.A#3+E4+F#4 e.B3+D#4+F#4 t.B2 t.A2 t.G2 t.F#2
/ =1 / =6 / =7
/ e.B3+E4 e.A3+E4 e.B3+E4 t.G4 t.F#4 t.E4 t.D4
/ Q.C#4 t.F#4 t.E4 t.D#4 t.C#4
/ Q.B3 t.E4 t.D4 t.C#4 t.B3
/ Q.A3 t.D4 t.C4 t.B3 t.A3
/ e.B3+D#4 e.B3+A4 e.B3+G4 e.B3
/ e.E3+G3+C#4 e.F#3+A3+D#4 e.G3+C#4+E4 e.A3+D#4+F#4
/ e.B3+E4+G4 e.G3+C#4+E4 e.F#3+B3+D#4 3.B3 3.C#4 3.B3
/ Q.B3 e.r | 3.A3 3.G3 3.G3 3.G3 3.G3 3.G3 3.G3 3.G3 3.G3 3.G3 3.B3 3.A3
/ Q.A3 e.B3 | 3.G3 3.F#3 3.F#3 3.F#3 3.F#3 3.F#3 3.F#3 3.F#3 3.F#3 e.r
/ =21 / =22 / =23 / =24
/ e.E3+G3+C#4 e.F#3+A3+D#4 e.G3+C#4+E4 e.B3
/ e.F#3+B3+D#4 e.G3+C#4+E4 e.A3+D#4+F#4 e.B3
/ e.G3+C#4+E4 e.A3+D#4+F#4 e.B3+E4+G4 s.B3 s.B3+E4+G4
/ e.C4+E4+A4 s.B3 s.C4+E4+A4 e.B3+D#4+F#4+B4 e.r
/ H.r / H.r / H.r
/ Q.r t.B4 t.A4 t.G4 t.F#4
/ s.E4 s.E4 s.G4+B4+E5 s.G4+B4+E5 e.r s.A4+C5+F#5 s.A4+C5+F#5
/ e.r s.A#4+C#5+G5 s.A#4+C#5+G5 e.r s.B4+D5+G#5 s.B4+D5+G#5
/ e.r s.C#5+E5 s.C#5+E5 e.r s.D#5+F#5 s.D#5+F#5
/ e.G4+B4+E5 e.A4+C5+E5 s.G4+B4+E5 s.G4+B4+E5 t.E4 t.D4 t.C4 t.B3
/ e.r s.E4+G4+C5 s.E4+G4+C5 e.r s.F#4+C5 s.F#4+C5
/ e.r s.E4+B4+E5 s.E4+B4+E5 e.r s.F#4+A#4+C#5+E5 s.F#4+A#4+C#5+E5
/ s.F#4 s.F#4 s.B4+D5+F#5 s.B4+D5+F#5 e.r s.A#4+C#5+E5+F#5 s.A#4+C#5+E5+F#5
/ e.F#4+B4+D#5+F#5 e.F#4+A#4+E5+F#5 s.F#4+B4+D#5+F#5 s.F#4+B4+D#5+F#5 t.B4 t.A4 t.G4 t.F#4
/ =37 / =38 / =39
/ e.G4+B4+E5 e.A4+C5+E5 e.G4+B4+E5 t.G5 t.F#5 t.E5 t.D5
/ =17^ / =18^ / =19^
/ s.B4+D#5 s.D#5 s.A4+B4+D#5 s.r e.G4+B4 e.E4+G4+B4'''
LOW_LEFT='''e.E2+E3 e.r e.E2+E3 e.r
/ =1 / =1 / =1 / =1 / =1 / =1
/ e.E3 e.E3 e.E3 e.r
/ q.A#1+A#2 q.A1+A2
/ q.G1+G2 q.F#1+F#2
/ e.F#2 e.r q.F#1+F#2
/ e.B1+B2 e.C2+C3 e.B1+B2 e.r
/ q.E1+E2 e.E1+E2 e.r
/ e.E1+E2 e.r e.E2 e.r
/ e.E2 e.r e.E2 e.r
/ =8
/ Q.F#3+A#3+E4 s.B3 s.r
/ Q.E3+G#3+D4 s.A3 s.r
/ Q.D3+F#3+C4 s.G3 s.r
/ e.G3 e.F#3+A3 e.E3+G3 e.B1+B2
/ H.B1+B2
/ Q.B1+B2 e.D#3+F#3
/ Q.E3 e.C#3+E3
/ Q.D3 e.B1+B2
/ =21 / =22 / =23 / =24
/ Q.B2 e.B1+B2 / =29 / =29
/ e.B2 e.B1+B2 e.B2 e.r
/ H.r / H.r / H.r
/ Q.r t.B3 t.A3 t.G3 t.F#3
/ s.E3 s.E3 e.r s.E3+E4 s.E3+E4 e.r
/ s.E3+E4 s.E3+E4 e.r s.E3+E4 s.E3+E4 e.r
/ =38
/ e.E4 e.E4 s.E4 s.E4 e.r
/ s.A#2+A#3 s.A#2+A#3 e.r s.A2+A3 s.A2+A3 e.r
/ s.G2+G3 s.G2+G3 e.r s.F#2+F#3 s.F#2+F#3 e.r
/ s.F#3 s.F#3 e.r s.F#2+F#3 s.F#2+F#3 e.r
/ e.B2+B3 e.C3+C4 s.B2+B3 s.B2+B3 t.B3 t.A3 t.G3 t.F#3
/ =37 / =38 / =38
/ e.E3+E4 e.E3+E4 e.E3+E4 e.r
/ Q.A#4+E5 s.B4 s.r | e.r s.F#4 s.F#4 q.r
/ Q.G#4+D5 s.A4 s.r | e.r s.E4 s.E4 q.r
/ Q.F#4+C5 s.G4 s.r | e.r s.D4 s.D4 q.r
/ e.G4 e.F#4 e.E4 e.E3+B3'''
STEP={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def pitch(p):return 12*int(p[-1])+12+STEP[p[0]]+('#' in p)
def bar(text):
    """One bar: notes, and how long each voice in it lasts."""
    out=[];ends=[]
    for voice in text.split('|'):
        t=0
        for w in voice.split():
            d,ps=w.split('.')
            if ps!='r':out+=[(t,LEN[d],pitch(p)) for p in ps.split('+')]
            t+=LEN[d]
        ends.append(t)
    return out,ends
def staff(text,name):
    done=[]
    for i,b in enumerate(text.split('/')):
        b=b.strip()
        if b[0]=='=':
            up=12*b.endswith('^');done.append([(s,d,n+up) for s,d,n in done[int(b.strip('=^'))-1]]);continue
        notes,ends=bar(b)
        # bar 19's tie holds into bar 20 in the upper left hand, so those two bars are 2.5 and 1.5 beats
        want={19:2.5,20:1.5}.get(i+1,2) if name=='UP_LEFT' else 2
        assert all(abs(e-want)<1e-6 for e in ends),(name,'bar',i+1,'lasts',ends)
        late=.5 if want==1.5 else 0
        done.append([(s+late,d,n) for s,d,n in notes])
    assert len(done)==BARS,(name,len(done),'bars')
    return [(i*2+s,d,n) for i,b in enumerate(done) for s,d,n in b]
def voices():return [staff(globals()[k],k) for k in('UP_RIGHT','UP_LEFT','LOW_RIGHT','LOW_LEFT')]
if __name__=='__main__':
    N='C C# D D# E F F# G G# A A# B'.split();name=lambda n:N[n%12]+str(n//12-1)
    for k,v in zip(('upper right','upper left','lower right','lower left'),voices()):
        print(f'{k}: {len(v)} notes, {name(min(x[2] for x in v))} to {name(max(x[2] for x in v))}, {BARS} bars, all lengths right')
