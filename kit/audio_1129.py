import numpy as np, wave
src=open('audio_h.py').read().split('# 写真スライド型')[0].replace('DUR=26.0','DUR=18.0')
exec(src)
# 11/29 家電（本当の金額入り）：得した体験の話。ニ長調（D-Bm-G-A）で明るく、11/25・11/28 より速め。場面の切り替わりごとに軽い音
D3,A2,B2,G2,Fs3,A3,D4,Fs4,A4,B3,G3,E4,Cs4,E3,G4=146.8,110,123.5,98,185,220,293.7,370,440,246.9,196,329.6,277.2,164.8,392
prog=[(D3,A3,D4,Fs4,A4),(B2,Fs3,B3,D4,Fs4),(G2,D3,B3,D4,G4),(A2,E3,A3,Cs4,E4)]
bar=DUR/12
for k in range(12): put(pad(prog[k%4],bar+0.5),k*bar,0.15)
step=bar/4
for k in range(int(DUR/step)):
    ch=prog[int(k*step/bar)%4]; f=ch[[1,4,2,3][k%4]]*2
    put(tone(f,0.8,0.004,0.35),k*step,0.10,0.3+0.4*((k*3)%4)/3)
    if k%2==1: put(pop(0.05),k*step,1,0.5)
CUTS=(1.1,2.6,4.9,6.4,7.8,9.2,11.6,13.6,15.4)
for a in CUTS: put(swell(0.3,0.16),a-0.25,1); put(shimmer(0.45,0.05),a,1)
put(boom(0.5),0,0.6); put(chime(1174.7,0.16),0.02)
put(boom(0.45),3.4,0.6); put(chime(1760,0.16),3.45)
for i,a in enumerate((5.0,6.5,7.9,9.3)): put(chime([1174.7,1318.5,1480,1760][i],0.17),a)
put(pop(0.15),9.8); put(pop(0.15),10.4)
put(chime(1480,0.15),13.8)
put(pop(0.15),16.25); put(pop(0.15),16.55); put(chime(2349.3,0.12),16.7)
x=np.stack([L,R],1); x=np.tanh(x*1.1)*0.86; f=int(0.6*SR); x[-f:]*=np.linspace(1,0,f)[:,None]
w=wave.open('new1129.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
print('peak',float(np.abs(x).max()))
