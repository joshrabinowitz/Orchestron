"""A small MIDI reader. load(path) returns (tracks, tempos, time signatures), with times in quarter notes."""
import struct
def load(path):
    b=open(path,'rb').read();assert b[:4]==b'MThd';hl,fmt,nt,div=struct.unpack('>IHHH',b[4:14]);p=8+hl;T=[];tempo=[];sig=[]
    while p<len(b)-8:
        L=struct.unpack('>I',b[p+4:p+8])[0];d=b[p+8:p+8+L];ok=b[p:p+4]==b'MTrk';p+=8+L
        if not ok:continue
        i=t=0;st=0;name='';on={};N=[];pr=set()
        def vl():
            nonlocal i
            v=0
            while 1:
                c=d[i];i+=1;v=v<<7|c&127
                if c<128:return v
        while i<len(d):
            t+=vl()
            if d[i]&128:st=d[i];i+=1
            if st==255:
                k=d[i];i+=1;n=vl();x=d[i:i+n];i+=n
                if k==3:name=x.decode('latin1')
                if k==81:tempo.append((t/div,int.from_bytes(x,'big')/1e6))
                if k==88:sig.append((t/div,x[0],2**x[1]))
            elif st in(240,247):n=vl();i+=n
            else:
                h=st&240;a=d[i];i+=1
                if h not in(192,208):v=d[i];i+=1
                if h==192:pr.add(a)
                if h==144 and v:on.setdefault(a,[]).append((t,v))
                elif h in(128,144) and on.get(a):s,vv=on[a].pop(0);N.append((s/div,(t-s)/div,a,vv))
        if N:T.append((name,sorted(pr),sorted(N)))
    return T,tempo,sig
