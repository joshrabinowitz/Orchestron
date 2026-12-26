"""Build sounds/*.js: download recordings, measure their pitch, trim, level, and compress them.

Run on a Mac (it uses afconvert): python3 tools/sounds.py [output folder, default sounds/]

To add an instrument, add its recordings to L below. In index.html, add its name to the
list that loads sounds/, and its volume to LOUD.
"""
import sys,os,json,subprocess,urllib.parse,wave,array,math,base64,re
HERE=os.path.dirname(os.path.abspath(__file__));S=os.path.join(HERE,'cache')
OUT=sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,'..','sounds')
for d in('vsco','work'):os.makedirs(f'{S}/{d}',exist_ok=True)
V='Strings/Solo Violin/';C='Strings/Cello Section/';H='Brass/F Horn/'
L={'Violin':{'sus':[V+f'Arco Vib/LLVln_ArcoVib_{n}_f.wav' for n in'C4 G4 C5 E5 A5 C6 E6 A6'.split()],
 'pz':[V+f'Pizz/LLVln_Pizz_{n}_f_RR1.wav' for n in'G4 C5 E5 A5 E6'.split()],
 'sp':[V+f'spic/LLVln_spic_{n}_v2_rr1.wav' for n in'C4 G4 C5 E5 G5 C6'.split()]},
'Cello':{'sus':[C+f'susvib/susvib_{n}_v3_1.wav' for n in'C1 G1 D2 A2 E3 B3'.split()],
 'pz':[C+f'pizzT/pizzT_{n}_v2_RR1.wav' for n in'C1 G1 D2 A2 E3'.split()],
 'sp':[C+f'spic/spic_{n}_v2_RR1.wav' for n in'C1 G1 D2 A2 E3'.split()]},
'Horn':{'sus':[H+f'sus/MOHorn_sus_{n}_v2_1.wav' for n in'D#1 A#1 D2 F2 A2 C3'.split()]+[H+'sus/MOHorn_sus_F4_v1_1.wav'],
 'sp':[H+f'stac/MOHorn_stac_{n}_v2_rr1.wav' for n in'D#1 A#1 D2 F2 A2 C3 D4'.split()]}}
NC={'C':0,'D':2,'D#':3,'E':4,'F':5,'G':7,'A':9,'A#':10,'B':11};LEN={'sus':3.2,'pz':1.0,'sp':.5}
def job(a):
    ins,kind,p=a;b=re.sub(r'\W','_',p);raw=f'{S}/vsco/{b}.wav'
    if not os.path.exists(raw):subprocess.run(['curl','-sf','-m','60','-o',raw,'https://raw.githubusercontent.com/sgossner/VSCO-2-CE/master/'+urllib.parse.quote(p)],check=True)
    w=f'{S}/work/{b}.wav';subprocess.run(['afconvert','-f','WAVE','-d','LEI16@44100',raw,w],check=True)
    f=wave.open(w);ch=f.getnchannels();x=array.array('h',f.readframes(f.getnframes()))
    if ch==2:x=[(x[i]+x[i+1])/2 for i in range(0,len(x)-1,2)]
    pk=max(map(abs,x));st=next(i for i,v in enumerate(x) if abs(v)>pk*(.06 if kind=='sus' else .1));x=x[max(0,st-130):][:int(44100*LEN[kind])]
    # pitch: autocorrelation at 22 kHz on the steady part
    import statistics
    ms=[]
    for T in ([.35,.55,.75,.95,1.15,1.35,1.55,1.75,1.95,2.15,2.35] if kind=='sus' else [.06]):
        o=int(44100*T);y=[(x[i]+x[i+1])/2 for i in range(o,min(len(x)-1,o+9000),2)];n=len(y)//2;e0=sum(v*v for v in y[:n])
        ac={}
        for lag in range(9,620):
            s=e=0
            for i in range(0,n,2):s+=y[i]*y[i+lag];e+=y[i+lag]**2
            ac[lag]=2*s/math.sqrt(2*e0*2*e+1)*1.0 if e else 0
        m=max(ac.values());lag=next(l for l in range(10,619) if ac[l]>.88*m and ac[l]>=ac[l-1] and ac[l]>=ac[l+1])
        a0,a1,a2=ac[lag-1],ac[lag],ac[lag+1];lag+=(a0-a2)/(2*(a0-2*a1+a2)) if a0-2*a1+a2 else 0
        midi=69+12*math.log2(22050/lag/440)
        ms.append(midi)
    md=statistics.median(ms);midi=statistics.mean([v for v in ms if abs(v-md)<.7])
    nm=re.search(r'_([A-G]#?)(\d)_',p);dc=(midi-NC[nm[1]]+6)%12-6
    q=x[int(.2*44100):int(1.6*44100)] if kind=='sus' else x[:int(.25*44100)]
    r=math.sqrt(sum(v*v for v in q)/len(q));g=32767*(.14 if kind=='sus' else .16)/r;g=min(g,32000/max(map(abs,x)))
    fade=int(44100*(.25 if kind=='sus' else .12));N=len(x);x=array.array('h',[int(v*g*min(1,(N-i)/fade)) for i,v in enumerate(x)])
    w2=f'{S}/work/{b}_t.wav';f=wave.open(w2,'wb');f.setnchannels(1);f.setsampwidth(2);f.setframerate(44100);f.writeframes(x.tobytes());f.close()
    m4=f'{S}/work/{b}.m4a';subprocess.run(['afconvert','-f','m4af','-d','aac','-b','72000',w2,m4],check=True)
    return ins,kind,nm[1]+nm[2],midi,dc,base64.b64encode(open(m4,'rb').read()).decode()
jobs=[(i,k,p) for i,d in L.items() for k,v in d.items() for p in v]
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    with ProcessPoolExecutor(6) as ex:R=list(ex.map(job,jobs))
    os.makedirs(OUT,exist_ok=True)
    import statistics
    lab=lambda n:12*int(n[-1])+12+NC[n[:-1]]
    off={}
    for i,k,n,m,dc,b in R:off.setdefault((i,k),[]).append(round((m-lab(n))/12)*12)
    R=[(i,k,n,lab(n)+statistics.mode(off[i,k])+dc,dc,b) for i,k,n,m,dc,b in R]
    for ins in L:
        o={}
        for i,k,n,m,dc,b in R:
            if i==ins:
                o.setdefault(k,[]).append([round(m,2),b]);print(ins,k,n,'measured %.2f'%m,'off label by %+.0f cents'%(dc*100),'<<<CHECK' if abs(dc)>.6 else '')
        t=f'(window.SND=window.SND||{{}}).{ins}={json.dumps(o,separators=(",",":"))};window.gotSound&&gotSound("{ins}");\n'
        open(f'{OUT}/{ins.lower()}.js','w').write(t);print(ins,len(t)//1024,'KB')
