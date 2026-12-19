import numpy as np, wave
src=open('audio_h.py').read().split('# 写真スライド型')[0].replace('DUR=26.0','DUR=11.0')
exec(src)
# 12/19 早見表 その12（40年と50年・金利の例2.5%）：変イ長調（12/18 より高め・明るい感じ）・和音の順 I-V-IV-V・細かい音は 下→まん中→上→まん中
F2,C3,F3,A3,C4,F4,A4,D3,D4,Bb2,Bb3,G3,E4,G4,C5,D5,F5=[v*1.1892 for v in (87.3,130.8,174.6,220,261.6,349.2,440,146.8,293.7,116.5,233.1,196,329.6,392,523.3,587.3,698.5)]
prog0=[(F2,C3,A3,C4,F4),(C3,G3,C4,E4,G4),(D3,A3,D4,F4,A4),(Bb2,F3,Bb3,D4,F4)]; prog=[prog0[0],prog0[1],prog0[3],prog0[1]]
bar=DUR/8
for k in range(8): put(pad(prog[k%4],bar+0.4),k*bar,0.13)
step=bar/4
for k in range(int(DUR/step)):
    ch=prog[int(k*step/bar)%4]; f=ch[[1,2,4,3][k%4]]*2
    put(tone(f,0.5,0.004,0.3),k*step,0.075,0.7-0.4*(k%3)/2)
    if k%2==0: put(pop(0.06),k*step,1,0.5)
put(boom(0.45),0,0.6); put(chime(1661.2,0.16),0.02)
scale=[v*1.1892 for v in (523.3,587.3,659.3,698.5,784,880,932.3,1046.5,1174.7,1318.5,1396.9)]
for k in range(11):
    t=0.5+0.66*k
    put(pop(0.22),t,1,0.3 if k%2 else 0.7); put(chime(scale[k],0.13),t+0.01,1,0.3 if k%2 else 0.7)
put(swell(0.3,0.16),7.35,1); put(shimmer(0.6,0.06),7.6,1); put(chime(1661.2,0.16),7.62); put(chime(2489,0.10),7.8); put(pop(0.22),8.5,1,0.5); put(chime(1661.2,0.13),8.52); put(chime(2093,0.10),8.7)
x=np.stack([L,R],1); x=np.tanh(x*1.1)*0.86; f=int(0.5*SR); x[-f:]*=np.linspace(1,0,f)[:,None]
w=wave.open('new1219.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
print('peak',float(np.abs(x).max()))
