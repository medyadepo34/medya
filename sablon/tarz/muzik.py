"""Ozgun 13 sn reklam muzikleri (FluidR3 GM, kendi bestemiz). python3 muzik.py -> out/muzik-gece.wav, out/muzik-gunduz.wav"""
import mido, os, subprocess
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),"out"); SF="/usr/share/sounds/sf2/FluidR3_GM.sf2"
def yaz(n,ch,notes,bpm):  # ch:{kanal:(program,ses,pan)}  notes:(kanal,vurus,sure,nota,siddet)
    m=mido.MidiFile(ticks_per_beat=480); t=mido.MidiTrack(); m.tracks.append(t); t.append(mido.MetaMessage("set_tempo",tempo=mido.bpm2tempo(bpm)))
    for c,(p,v,pan) in ch.items():
        t.append(mido.Message("program_change",channel=c,program=p))
        for k,x in((7,v),(10,pan),(91,75),(93,20)): t.append(mido.Message("control_change",channel=c,control=k,value=x))
    e=[]
    for c,b,d,k,v in notes: e+=[(b,1,c,k,v),(b+d,0,c,k,0)]
    last=0
    for b,o,c,k,v in sorted(e):
        x=round(b*480); t.append(mido.Message("note_on" if o else "note_off",channel=c,note=k,velocity=v,time=x-last)); last=x
    f=f"{T}/muzik-{n}"; m.save(f+".mid")
    subprocess.run(["fluidsynth","-ni","-g","0.7","-r","44100","-F",f+"-ham.wav",SF,f+".mid"],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f+"-ham.wav","-af","apad,atrim=0:13,loudnorm=I=-15:TP=-1.5:LRA=9,afade=t=out:st=11.8:d=1.2","-ar","44100",f+".wav"],check=True)
# gece: 3/4 ninni, Re majör, 120 bpm (olcu 1,5 sn)
N=[]; ak=[(50,57,62,66),(47,54,62,66),(43,55,59,62),(45,57,61,64),(50,57,62,66),(43,55,59,62),(45,55,61,64),(50,57,62,66)]
ez=[(0,2,78),(2,1,81),(3,2,83),(5,1,81),(6,1,79),(7,1,78),(8,1,74),(9,3,76),(12,2,78),(14,1,81),(15,1,83),(16,1,86),(17,1,83),(18,2,81),(20,1,76),(21,5,86)]
for i,a in enumerate(ak):
    b=i*3; L=5 if i==7 else 3
    for j,k in enumerate((a[0],a[1],a[2],a[3],a[2]+12,a[3])): N.append((1,b+j*.5,L-j*.5,k,54-j))
    for k in a[1:]: N.append((2,b,L,k,44))
    N.append((3,b,L,a[0]-12 if a[0]>45 else a[0],50))
for b,d,k in ez: N+=[(0,b,d,k,84),(4,b,d,k-12,40)]
for j,k in enumerate((78,81,86,90,93)): N.append((0,22+j*.25,3,k,58))
yaz("gece",{0:(10,118,70),1:(46,95,50),2:(48,62,64),3:(32,70,64),4:(73,60,80)},N,120)
# gunduz: 4/4 neseli, Do majör, 120 bpm (olcu 2 sn)
N=[]; ak=[(48,(60,64,67,72)),(45,(60,64,69,72)),(41,(60,65,69,72)),(43,(59,62,67,71)),(48,(60,64,67,72)),(48,(60,64,67,72))]
for i,(bs,a) in enumerate(ak):
    b=i*4
    if i==5: 
        for j,k in enumerate(a): N.append((1,b+j*.04,4,k,82))
        N+=[(3,b,4,bs-12,85),(2,b,.5,48,70),(0,b,3,84,95),(0,b+.5,3,88,80),(0,b+1,3,91,80),(9,b,1,49,42)]; break
    for x,v in((0,84),(1,62),(1.5,70),(2.5,72),(3,62),(3.5,66)):
        for j,k in enumerate(a): N.append((1,b+x+j*.015,.45,k,v-j*3))
    for x,k in((0,bs),(1.5,bs+7),(2,bs+12),(3,bs+7)): N.append((3,b+x,.8,k-12,86))
    for x in(.5,1.5,2.5,3.5): N+=[(2,b+x,.3,k,58) for k in a[1:3]]
    for x in range(8): N.append((9,b+x*.5,.2,70,38+(x%2)*14))
    for x in(1,3): N.append((9,b+x,.2,39 if i>1 else 37,46))
    for x in(0,2): N.append((9,b+x,.2,36,60))
ez=[(0,.5,79),(.5,.5,76),(1,1,79),(2,.5,84),(2.5,.5,83),(3,1,79),(4,.5,81),(4.5,.5,79),(5,1,76),(6,1.5,72),(8,.5,77),(8.5,.5,79),(9,1,81),(10,.5,84),(10.5,.5,81),(11,1,77),(12,.5,79),(12.5,.5,81),(13,.5,83),(13.5,.5,86),(14,1.5,83),(16,.5,84),(16.5,.5,88),(17,1,86),(18,.5,84),(18.5,.5,81),(19,.5,79),(19.5,.5,83)]
for b,d,k in ez: N+=[(0,b,d,k,92),(4,b,d*.9,k,66)]
yaz("gunduz",{0:(9,88,74),1:(24,100,48),2:(45,85,84),3:(32,100,64),4:(78,72,60),9:(0,88,64)},N,120)
