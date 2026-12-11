import subprocess, os
D='/tmp/claude-0/s/402485810102/scratchpad'; C=D+'/clips'; B=D+'/build'
F='/usr/share/fonts/opentype/inter/'
def run(c): subprocess.run(c,check=True)
def tf(name,text):
    p=f'{B}/{name}.txt'; open(p,'w').write(text); return p
sites=[('dts',0,'1','SYSTEM DESIGN','designed-to-scale.vercel.app'),
       ('proto',0,'2','NETWORKING','protocol-explorer-alpha.vercel.app'),
       ('elec',2,'3','ELECTRONICS 101','electronics-101-six.vercel.app'),
       ('ard',5,'4','LEARN ARDUINO','learn-arduino-red.vercel.app'),
       ('rover',5,'5','ROVERKIT','roverkit.vercel.app'),
       ('algo',0,'6','ALGORITHMS','byte-sized-algorithms.vercel.app')]
DUR=13
parts=[]
enc=['-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-r','30']
for k,ss,n,title,url in sites:
    vf=(f"drawbox=x=0:y=0:w=iw:h=200:color=0x0b1020@0.88:t=fill,"
        f"drawbox=x=40:y=44:w=92:h=92:color=0xff3b6b@1:t=fill,"
        f"drawtext=fontfile={F}Inter-Black.otf:textfile={tf(k+'n',n)}:fontsize=64:fontcolor=white:x=40+(92-tw)/2:y=56,"
        f"drawtext=fontfile={F}Inter-Black.otf:textfile={tf(k+'t',title)}:fontsize=58:fontcolor=white:x=160:y=42,"
        f"drawtext=fontfile={F}Inter-SemiBold.otf:textfile={tf(k+'u',url)}:fontsize=34:fontcolor=0x3fd2e0:x=162:y=118,"
        f"fade=t=in:st=0:d=0.25")
    o=f'{B}/{k}.mp4'
    run(['ffmpeg','-y','-v','error','-ss',str(ss),'-i',f'{C}/{k}.mp4','-t',str(DUR),'-vf',vf,*enc,o]); parts.append(o)
# intro card
bg='color=c=0x0b1020:s=1080x1920:r=30'
intro=(f"drawtext=fontfile={F}Inter-Black.otf:text='6 WEBSITES':fontsize=150:fontcolor=white:x=(w-tw)/2:y=700,"
       f"drawtext=fontfile={F}Inter-ExtraBold.otf:textfile={tf('i2','every engineer must know')}:fontsize=64:fontcolor=0x3fd2e0:x=(w-tw)/2:y=880,"
       f"drawtext=fontfile={F}Inter-SemiBold.otf:textfile={tf('i3','see each one running')}:fontsize=44:fontcolor=0x8f9bc7:x=(w-tw)/2:y=990,"
       f"fade=t=out:st=2.6:d=0.4")
run(['ffmpeg','-y','-v','error','-f','lavfi','-i',bg,'-t','3','-vf',intro,*enc,f'{B}/intro.mp4'])
# outro card
lines=[('1','System Design'),('2','Networking'),('3','Electronics'),('4','Arduino'),('5','RoverKit'),('6','Algorithms')]
vf=[f"drawtext=fontfile={F}Inter-Black.otf:textfile={tf('o1','Save these 6')}:fontsize=96:fontcolor=white:x=(w-tw)/2:y=430"]
for i,(n,t) in enumerate(lines):
    y=640+i*120
    vf.append(f"drawbox=x=250:y={y}:w=80:h=80:color=0xff3b6b@1:t=fill")
    vf.append(f"drawtext=fontfile={F}Inter-Black.otf:text='{n}':fontsize=54:fontcolor=white:x=250+(80-tw)/2:y={y+13}")
    vf.append(f"drawtext=fontfile={F}Inter-ExtraBold.otf:textfile={tf('ol'+n,t)}:fontsize=58:fontcolor=white:x=360:y={y+10}")
vf.append(f"drawbox=x=290:y=1420:w=500:h=120:color=0x5b8cff@1:t=fill")
vf.append(f"drawtext=fontfile={F}Inter-Black.otf:textfile={tf('of','Follow for more')}:fontsize=56:fontcolor=white:x=(w-tw)/2:y=1450")
vf.append("fade=t=in:st=0:d=0.3")
run(['ffmpeg','-y','-v','error','-f','lavfi','-i',bg,'-t','4','-vf',','.join(vf),*enc,f'{B}/outro.mp4'])
lst=f'{B}/list.txt'; open(lst,'w').write(''.join(f"file '{p}'\n" for p in [f'{B}/intro.mp4',*parts,f'{B}/outro.mp4']))
out='/home/user/MDP/ml-tool-video/6-engineering-websites-demo.mp4'
run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',lst,'-f','lavfi','-t','85','-i','anullsrc=r=44100:cl=stereo','-shortest','-c:v','copy','-c:a','aac','-movflags','+faststart',out])
print(out)
