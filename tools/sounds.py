"""Build sounds/*.js: download recordings, measure their pitch, trim, level, and compress them.

Run on a Mac (it uses afconvert): python3 tools/sounds.py [output folder, default sounds/] [instruments, default all]

To add an instrument, add its recordings to L below, then its volume to LOUD in index.html.
The two singers are cut from longer recordings: see VOICES.
Resolve any line marked <<<CHECK: the measured pitch disagrees with the file's label.
"""
import sys,os,io,json,subprocess,urllib.parse,urllib.request,zipfile,random,statistics,wave,array,math,base64,re
HERE=os.path.dirname(os.path.abspath(__file__));S=os.path.join(HERE,'cache')
OUT=sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,'..','sounds')
for d in('vsco','work','voices'):os.makedirs(f'{S}/{d}',exist_ok=True)
V='Strings/Solo Violin/';C='Strings/Cello Section/';H='Brass/F Horn/'
L={'Violin':{'sus':[V+f'Arco Vib/LLVln_ArcoVib_{n}_f.wav' for n in'C4 G4 C5 E5 A5 C6 E6 A6'.split()],
 'pz':[V+f'Pizz/LLVln_Pizz_{n}_f_RR1.wav' for n in'G4 C5 E5 A5 E6'.split()],
 'sp':[V+f'spic/LLVln_spic_{n}_v2_rr1.wav' for n in'C4 G4 C5 E5 G5 C6'.split()]},
'Cello':{'sus':[C+f'susvib/susvib_{n}_v3_1.wav' for n in'C1 G1 D2 A2 E3 B3'.split()],
 'pz':[C+f'pizzT/pizzT_{n}_v2_RR1.wav' for n in'C1 G1 D2 A2 E3'.split()],
 'sp':[C+f'spic/spic_{n}_v2_RR1.wav' for n in'C1 G1 D2 A2 E3'.split()]},
'Horn':{'sus':[H+f'sus/MOHorn_sus_{n}_v2_1.wav' for n in'D#1 A#1 D2 F2 A2 C3'.split()]+[H+'sus/MOHorn_sus_F4_v1_1.wav'],
 'sp':[H+f'stac/MOHorn_stac_{n}_v2_rr1.wav' for n in'D#1 A#1 D2 F2 A2 C3 D4'.split()]}}
def add(ins,**kinds):L[ins]={k:[t.replace('*',n) for t,ns in v for n in ns.split()] for k,v in kinds.items()}
A='Strings/Viola Section/';B='Strings/Solo Contrabass/';W='Woodwinds/';T='Brass/'
add('Viola',sus=[(A+'susvib/ViolaEns_susvib_*_v2_1.wav','C2 G2 D3 A3 E4 B4 D5')],
 pz=[(A+'pizz/ViolaEns_pizz_*_v2_rr1.wav','C2 G2 D3 A3 E4')],
 sp=[(A+'spic/Violas_spic_*_v2_rr1.wav','C2 G2 D3 A3 E4 B4')])
add('Bass',sus=[(B+'SusVib/BKCtbss_SusVib_*_v3_rr1.wav','F#0 A#0 D1 F#1 A1 C#2 G#2')],
 pz=[(B+'Pizz/BKCtbss_Pizz_*_v3_rr1.wav','E0 A#0 E1'),(B+'Pizz/BKCtbss_Pizz_*_v1_rr1.wav','C#2 E2')],
 sp=[(B+'Spic/BKCtbss_Spic_*_v3_rr1.wav','E0 A#0 E1'),(B+'Spic/BKCtbss_Spic_*_v1_rr1.wav','G#1 E2')])
add('Flute',sus=[(W+'Flute/susvib/LDFlute_susvib_*_v1_1.wav','E3 A3 E4 A4 C5 E5 A5 C6')],
 sp=[(W+'Flute/stac/LDFlute_stac_*_v2_rr1.wav','A3 E4 A4 C5 E5 A5 C6')])
add('Oboe',sus=[(W+'Oboe/Vib/Oboe_Vib_*_v3_Main.wav','A#2 D3 F3 A#3 D4 F4 A#4 D5')],
 sp=[(W+'Oboe/Stacc/Oboe_Stacc_*_v3_rr1_Main.wav','A#2 F3 A#3 D4 F4 A#4 D5')])
add('Clarinet',sus=[(W+'Clarinet/susLong/DCClar_susLong_*_v2_rr1_sum.wav','F2 A#2 D3 F3 A#3 D4 A#4 D5')],
 sp=[(W+'Clarinet/stac/DCClar_stac_*_v2_rr1_sum.wav','F2 D3 A#3 D4 A#4 D5'),(W+'Clarinet/stac/DCClar_stac_*_v3_rr1_sum.wav','A#2')])
add('Bassoon',sus=[(W+'Bassoon/sus/PSBassoon_*_v2_1.wav','A#0 F1'),(W+'Bassoon/vib/PSBassoon_*_v2_1.wav','A1 C2 G2 C3 E3 A3 C4')],
 sp=[(W+'Bassoon/stac/PSBassoon_*_v2_rr1.wav','A#0 F1 A1 E2 A2 E3 C4')])
add('Trumpet',sus=[(T+'Trumpet/susvib/Sum_SHTrumpet_susvib_*_v2_rr1.wav','F2 A2 D#3 G3 A#3 D4 F4 C5')],
 sp=[(T+'Trumpet/stac/Sum_SHTrumpet_stac_*_v2_rr1.wav','F2 C3 G3 D4 A4')])
add('Trombone',sus=[(T+'Tenor Trombone/sus/tenortbn_sus_*_v2_1.wav','F1 A#1 D2 F2 C3 D#3 F3')],
 sp=[(T+'Tenor Trombone/stac/tenortbn_stac_*_v3_rr1.wav','F1 A#1 F2 A#2 D3 F3')])
add('Timpani',hit=[('Percussion/Timpani/Timpani*_Hit_v3_rr1_Sum.wav','1 2 3 4 5')])
# The celesta, from another library, already tuned: one key in every four, C4 to G#7
CELESTA='https://raw.githubusercontent.com/Digital-Defiance/copyist-celesta/main/samples/'
add('Celesta',hit=[('Celesta/*.wav','060_C4 064_E4 068_Gs4 072_C5 076_E5 080_Gs5 084_C6 088_E6 092_Gs6 096_C7 100_E7 104_Gs7')])
DRUM={'1':41.43,'2':46.79,'3':49.48,'4':52.43,'5':54.60} # measured fundamentals: drum files have no note names
SET={'Ctbss_Pizz_E2_v1':0,'Ctbss_Pizz_C#2_v1':.05,'Ctbss_Spic_E2_v1':0,'ViolaEns_pizz_G2_v2':.05,'DCClar_stac_A#2_v3':-.05,'Ctbss_Spic_E0_v3':.05,'ViolaEns_pizz_A3_v2':0} # semitones off label, measured from overtones: the autocorrelation misreads these
NC={'C':0,'C#':1,'D':2,'D#':3,'E':4,'F':5,'F#':6,'G':7,'G#':8,'A':9,'A#':10,'B':11};LEN={'sus':3.2,'pz':1.0,'sp':.5,'hit':2.4}
def job(a):
    ins,kind,p=a;b=re.sub(r'\W','_',p);raw=f'{S}/vsco/{b}.wav'
    if not os.path.exists(raw):subprocess.run(['curl','-sf','-m','60','-o',raw,CELESTA+p[8:] if ins=='Celesta' else 'https://raw.githubusercontent.com/sgossner/VSCO-2-CE/master/'+urllib.parse.quote(p)],check=True)
    w=f'{S}/work/{b}.wav';subprocess.run(['afconvert','-f','WAVE','-d','LEI16@44100',raw,w],check=True)
    f=wave.open(w);ch=f.getnchannels();x=array.array('h',f.readframes(f.getnframes()))
    if ch==2:x=[(x[i]+x[i+1])/2 for i in range(0,len(x)-1,2)]
    pk=max(map(abs,x));st=next(i for i,v in enumerate(x) if abs(v)>pk*(.06 if kind=='sus' else .1));x=x[max(0,st-130):][:int(44100*LEN[kind])]
    if ins=='Celesta':return finish(x,kind,b,ins,p[12:-4],int(p[8:11])+.08,0) # all of its notes are 8 cents sharp
    if kind=='hit':n=re.search(r'Timpani(\d)',p)[1];return finish(x,kind,b,ins,n,DRUM[n],0)
    # pitch: autocorrelation at 22 kHz on the steady part
    ms=[]
    for T in ([.35,.55,.75,.95,1.15,1.35,1.55,1.75,1.95,2.15,2.35] if kind=='sus' else [.06]):
        o=int(44100*T);y=[(x[i]+x[i+1])/2 for i in range(o,min(len(x)-1,o+9000),2)];n=len(y)//2;e0=sum(v*v for v in y[:n])
        ac={}
        for lag in range(9,620):
            s=e=0
            for i in range(0,n,2):s+=y[i]*y[i+lag];e+=y[i+lag]**2
            ac[lag]=2*s/math.sqrt(2*e0*2*e+1)*1.0 if e else 0
        m=max(ac.values());lag=next(l for q in(.88,.8,.7,.6,.5) for l in range(10,619) if ac[l]>q*m and ac[l]>=ac[l-1] and ac[l]>=ac[l+1])
        a0,a1,a2=ac[lag-1],ac[lag],ac[lag+1];lag+=(a0-a2)/(2*(a0-2*a1+a2)) if a0-2*a1+a2 else 0
        midi=69+12*math.log2(22050/lag/440)
        ms.append(midi)
    md=statistics.median(ms);midi=statistics.mean([v for v in ms if abs(v-md)<.7])
    nm=re.search(r'_([A-G]#?)(\d)_',p);dc=next((v for k,v in SET.items() if k in p),(midi-NC[nm[1]]+6)%12-6)
    return finish(x,kind,b,ins,nm[1]+nm[2],midi,dc)
def finish(x,kind,b,ins,name,midi,dc):
    q=x[int(.2*44100):int(1.6*44100)] if kind=='sus' else x[:int(.25*44100)]
    r=math.sqrt(sum(v*v for v in q)/len(q));g=32767*(.14 if kind=='sus' else .16)/r;g=min(g,32000/max(map(abs,x)))
    fade=int(44100*{'sus':.25,'hit':1}.get(kind,.12));N=len(x);x=array.array('h',[int(v*g*min(1,(N-i)/fade)) for i,v in enumerate(x)])
    w2=f'{S}/work/{b}_t.wav';f=wave.open(w2,'wb');f.setnchannels(1);f.setsampwidth(2);f.setframerate(44100);f.writeframes(x.tobytes());f.close()
    m4=f'{S}/work/{b}.m4a';subprocess.run(['afconvert','-f','m4af','-d','aac','-b','72000',w2,m4],check=True)
    return ins,kind,name,midi,dc,base64.b64encode(open(m4,'rb').read()).decode()
# The singers: one VocalSet singer each, on a plain "oo" without vibrato. [file, start and end of the steady part, in seconds]
VOCALSET='https://zenodo.org/api/records/1193957/files/VocalSet.zip/content'
VOICES={'Soprano':('female5','f5',[('arpeggios',.5,1.34),('arpeggios',1.46,2.3),('arpeggios',2.42,3.32),('long',6.5,10.2),('long',12.43,14.65)]),
 'Baritone':('male8','m8',[('long',.5,2.72),('arpeggios',4.52,5.36),('arpeggios',2.12,2.78),('long',3.26,5.84),('long',6.2,8.47)])}
class Remote(io.RawIOBase): # read a few files from the 2 GB zip without downloading it all
    def __init__(s):
        with urllib.request.urlopen(urllib.request.Request(VOCALSET,headers={'Range':'bytes=0-0'}),timeout=60) as r:s.url=r.geturl();s.n=int(r.headers['Content-Range'].split('/')[1])
        s.p=0
    def seekable(s):return True
    def readable(s):return True
    def tell(s):return s.p
    def seek(s,o,w=0):s.p=o+(0,s.p,s.n)[w];return s.p
    def readinto(s,b):
        if s.p>=s.n:return 0
        with urllib.request.urlopen(urllib.request.Request(s.url,headers={'Range':f'bytes={s.p}-{min(s.n,s.p+len(b))-1}'}),timeout=60) as r:d=r.read()
        b[:len(d)]=d;s.p+=len(d);return len(d)
def vocalset():
    z=None
    for who,k,_ in VOICES.values():
        for kind in('long','arpeggios'):
            to=f'{S}/voices/{k}_{kind}.wav'
            if os.path.exists(to):continue
            z=z or zipfile.ZipFile(io.BufferedReader(Remote(),1<<20));folder='long_tones' if kind=='long' else kind
            n=[n for n in z.namelist() if f'/{who}/{folder}/straight/' in n and n.endswith('_u.wav') and '__MACOSX' not in n];assert len(n)==1,n
            open(to,'wb').write(z.read(n[0]))
def voice(a):
    ins,k,(kind,t0,t1)=a;R=44100;f=wave.open(f'{S}/voices/{k}_{kind}.wav');assert (f.getframerate(),f.getnchannels(),f.getsampwidth())==(R,1,2)
    f.setpos(int((t0+.06)*R));x=list(array.array('h',f.readframes(int((t1-t0-.1)*R))));N=len(x)
    # even out the loudness, so repeats don't pulse
    q=[0];[q.append(q[-1]+v*v) for v in x];h=R//12;x=[v/math.sqrt((q[min(N,i+h)]-q[max(0,i-h)])/(min(N,i+h)-max(0,i-h))+1)*3000 for i,v in enumerate(x)]
    # pitch: the median of short measurements
    ms=[]
    for o in range(0,N-6000,2200):
        y=x[o:o+6000];n=3000;c={g:sum(y[i]*y[i+g] for i in range(0,n,3)) for g in range(55,480)};top=max(c.values());g=next(g for g in range(56,479) if c[g]>.93*top and c[g]>=c[g-1] and c[g]>=c[g+1])
        a,b,d=c[g-1],c[g],c[g+1];ms.append(69+12*math.log2(R/(g+(a-d)/(2*(a-2*b+d)))/440))
    midi=statistics.median(ms)
    # 7 seconds, longer than any note they sing: overlap pieces of the steady part, each lined up with the wave before it
    X=int(.14*R);G=min(int(.7*R),int(N*.75));per=int(R/(440*2**((midi-69)/12)))+2;rnd=random.Random(k+kind);out=x[:G]
    while len(out)<7*R:
        tail=out[-X:];p=rnd.randrange(0,N-G-per);p+=max(range(per),key=lambda s:sum(tail[i]*x[p+s+i] for i in range(0,X,5)))
        out[-X:]=[tail[i]*(1-i/X)+x[p+i]*i/X for i in range(X)];out+=x[p+X:p+G]
    NN='C C# D D# E F F# G G# A A# B'.split();r=round(midi);return finish(out[:7*R],'sus',f'voice_{ins}_{r}',ins,NN[r%12]+str(r//12-1),midi,0)
ONLY=sys.argv[2:]
if ONLY:L={k:v for k,v in L.items() if k in ONLY};VOICES={k:v for k,v in VOICES.items() if k in ONLY}
jobs=[(i,k,p) for i,d in L.items() for k,v in d.items() for p in v]
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    vocalset()
    with ProcessPoolExecutor(6) as ex:V_=ex.map(voice,[(i,k,c) for i,(_,k,cs) in VOICES.items() for c in cs]);R=list(ex.map(job,jobs));V_=list(V_)
    os.makedirs(OUT,exist_ok=True)
    lab=lambda n:12*int(n[-1])+12+NC[n[:-1]]
    off={}
    for i,k,n,m,dc,b in R:
        if k!='hit':off.setdefault((i,k),[]).append(round((m-lab(n))/12)*12)
    R=[(i,k,n,m if k=='hit' else lab(n)+statistics.mode(off[i,k])+dc,dc,b) for i,k,n,m,dc,b in R]
    for ins in L:
        o={}
        for i,k,n,m,dc,b in R:
            if i==ins:
                o.setdefault(k,[]).append([round(m,2),b]);print(ins,k,n,'measured %.2f'%m,'off label by %+.0f cents'%(dc*100),'<<<CHECK' if abs(dc)>.6 else '')
        t=f'(window.SND=window.SND||{{}}).{ins}={json.dumps(o,separators=(",",":"))};window.gotSound&&gotSound("{ins}");\n'
        open(f'{OUT}/{ins.lower()}.js','w').write(t);print(ins,len(t)//1024,'KB')
    for ins in VOICES:
        o=sorted([round(m,2),b] for i,k,n,m,dc,b in V_ if i==ins);print(ins,'measured',[m for m,b in o])
        open(f'{OUT}/{ins.lower()}.js','w').write(f'/* From VocalSet by Wilkins, Seetharaman, Wahl, and Pardo, CC BY 4.0, https://doi.org/10.5281/zenodo.1193957. Changed: see README.md */\n(window.SND=window.SND||{{}}).{ins}={json.dumps(dict(sus=o),separators=(",",":"))};window.gotSound&&gotSound("{ins}");\n')
