#!/usr/bin/env python3
"""ArchitectByAI Batch03 V09: How Does a Page Become Important?
Original deterministic Python/Pillow PageRank animation with seven hypothetical pages.
Real power iteration with damping=.85 on a synthetic directed graph. Not search-engine
rankings or real SEO performance; PageRank is one classic link-analysis idea.
Reproduce: python animation.py --out B03_V09_PageRank_1080x1920.mp4
Requires Pillow, NumPy and ffmpeg on PATH. Silent original footage.
"""
from __future__ import annotations
import argparse, math, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parent
W,H,FPS,SECS=540,960,20,18
C_BG=(7,12,28); C_PANEL=(13,25,45); C_TEXT=(238,245,255)
CYAN=(75,233,223); GOLD=(255,204,112); BLUE=(104,147,236)
SUB=(170,192,214)
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def f(size,b=False):return ImageFont.truetype(BOLD if b else FONT,size)
F={n:f(n,n>=19) for n in [11,12,13,14,15,16,17,18,19,20,21,22,23,25,27,31]}
NAMES='ABCDEFG'
# Directed incoming endorsements, deliberately uneven.
EDGES=[('A','B'),('A','D'),('A','E'),('B','D'),('C','A'),('C','D'),('D','E'),('D','B'),('E','D'),('F','D'),('F','C'),('G','D'),('G','F')]
POS={'A':(128,315),'B':(338,302),'C':(102,472),'D':(267,461),'E':(424,486),'F':(170,635),'G':(405,634)}

def pagerank_history():
    n=len(NAMES);M=np.zeros((n,n));
    for a,b in EDGES:M[NAMES.index(b),NAMES.index(a)]+=1
    for i in range(n):M[:,i]/=np.sum(M[:,i])
    v=np.ones(n)/n;hist=[v.copy()]
    for _ in range(32):
        v=.15/n+.85*M@v
        hist.append(v.copy())
    return np.array(hist),M
HIST,M=pagerank_history();WIN=int(np.argmax(HIST[-1]));assert NAMES[WIN]=='D'
assert np.allclose(np.sum(HIST,axis=1),1)

def ease(x):
    x=min(1,max(0,x));return x*x*(3-2*x)

def lerp(a,b,s):return a+(b-a)*s

def txt_center(d,st,y,font,color):
    b=d.textbbox((0,0),st,font=font);d.text(((W-(b[2]-b[0]))/2,y),st,font=font,fill=color)

def rounded(d,box,r,fill,outline=None,width=1):d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=width)

def arrow(d,a,b,color,width=2):
    x1,y1=a;x2,y2=b;v=np.array([x2-x1,y2-y1],float);norm=np.linalg.norm(v)
    if norm<1:return
    unit=v/norm;perp=np.array([-unit[1],unit[0]])
    start=np.array(a)+unit*27;end=np.array(b)-unit*28
    d.line((tuple(start),tuple(end)),fill=color,width=width)
    tip=end;d.polygon([tuple(tip),tuple(tip-unit*10+perp*4),tuple(tip-unit*10-perp*4)],fill=color)

def frame(t):
    im=Image.new('RGB',(W,H),C_BG);d=ImageDraw.Draw(im)
    # Art directed title: fixed in first frame and remains legible on mobile
    d.text((25,27),'ARCHITECTBYAI  |  AI VISUAL LAB',font=F[13],fill=CYAN)
    d.text((25,68),'WHY DOES ONE',font=F[31],fill=C_TEXT)
    d.text((25,109),'PAGE WIN?',font=F[31],fill=C_TEXT)
    d.text((25,159),'Follow for visual Python + AI experiments',font=F[13],fill=SUB)
    rounded(d,(17,204,523,754),22,C_PANEL,(50,68,95),2)
    d.text((34,222),'7 PAGES. 13 LINKS. ONE WINNER.',font=F[13],fill=SUB)
    # glow lines and traveling packets from second 0 onward
    prog=ease((t-2.5)/8.5)
    idx=min(32,int(prog*32))
    mix=prog*32-idx if idx<32 else 0
    rank=HIST[idx]*(1-mix)+HIST[min(idx+1,32)]*mix
    for k,(a,b) in enumerate(EDGES):
        col=(53,79,109) if t<2.4 else (59,100,126)
        arrow(d,POS[a],POS[b],col,2)
        # Flow visualizes directed link paths. Motion is illustrative, not literal packet transfer.
        p=(t*.48+k*.172)%1
        if t>=1.6 or k%2==0:
            v=np.array(POS[b],float)-np.array(POS[a],float);un=v/np.linalg.norm(v)
            xy=np.array(POS[a],float)+un*28+(v-un*56)*p
            d.ellipse((xy[0]-3,xy[1]-3,xy[0]+3,xy[1]+3),fill=CYAN if b=='D' else BLUE)
    for n,(x,y) in POS.items():
        i=NAMES.index(n);val=rank[i]
        radius=22+int(val*38*ease((t-2.2)/7.5))
        if n=='D':
            pulse=3*math.sin(t*3.3)
            d.ellipse((x-radius-7-pulse,y-radius-7-pulse,x+radius+7+pulse,y+radius+7+pulse),outline=(64,117,117),width=2)
        fill=(27,51,80) if n!='D' else (30,101,105)
        border=BLUE if n!='D' else CYAN
        d.ellipse((x-radius,y-radius,x+radius,y+radius),fill=fill,outline=border,width=3)
        b0=d.textbbox((0,0),n,font=F[22]);d.text((x-(b0[2]-b0[0])/2,y-17),n,font=F[22],fill=C_TEXT)
        if t>=3.2:
            label=f'{100*val:.1f}%';b0=d.textbbox((0,0),label,font=F[11])
            d.text((x-(b0[2]-b0[0])/2,y+12),label,font=F[11],fill=CYAN if n=='D' else SUB)
    d.text((34,701),'LINKS VOTE — AND SOME VOTES WEIGH MORE',font=F[12],fill=SUB)
    # True evolving rank values shown as share of probability mass. No invented traffic.
    rounded(d,(17,769,523,931),20,(16,29,49),(50,68,95),1)
    if t<2.8:
        txt_center(d,'LINKS CONNECT THE WEB',787,F[19],C_TEXT)
        txt_center(d,'Watch the ranking emerge',824,F[15],SUB)
    elif t<11.8:
        txt_center(d,'IMPORTANCE FLOWS THROUGH LINKS',783,F[18],C_TEXT)
        d.text((39,823),'PAGE D',font=F[15],fill=CYAN)
        d.text((416,823),f'{rank[3]*100:.1f}%',font=F[16],fill=C_TEXT)
        d.rounded_rectangle((39,857,501,870),7,fill=(43,59,76))
        d.rounded_rectangle((39,857,39+max(6,462*rank[3]/.45),870),7,fill=CYAN)
        txt_center(d,'REAL PAGERANK ITERATIONS  ·  SYNTHETIC WEB',894,F[11],SUB)
    elif t<14:
        txt_center(d,'PAGE D RISES TO #1',785,F[23],CYAN)
        txt_center(d,f'FINAL LINK RANK: {HIST[-1][3]*100:.1f}%',826,F[19],C_TEXT)
        txt_center(d,'A link from an influential page matters more',880,F[12],SUB)
    elif t<16:
        txt_center(d,'SAVE THE IDEA',784,F[22],GOLD)
        txt_center(d,'PAGERANK IS ABOUT',827,F[20],C_TEXT)
        txt_center(d,'WHO LINKS TO YOU',863,F[20],CYAN)
        txt_center(d,'Not simply how many links you get',899,F[12],SUB)
    else:
        rounded(d,(24,778,516,923),18,(17,47,63),CYAN,2)
        txt_center(d,'SEO & WEBSITE',798,F[23],C_TEXT)
        txt_center(d,'OPTIMIZATION',834,F[25],CYAN)
        txt_center(d,'architectbyai.com',884,F[20],C_TEXT)
    return im

def main():
    p=argparse.ArgumentParser();p.add_argument('--out',default=str(ROOT/'B03_V09_PageRank_1080x1920.mp4'));args=p.parse_args()
    cmd=['ffmpeg','-y','-hide_banner','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','pipe:0','-vf','scale=1080:1920:flags=lanczos','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',args.out]
    proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    for i in range(FPS*SECS):
        proc.stdin.write(frame(i/FPS).tobytes())
        if i%90==0:print('frame',i,flush=True)
    proc.stdin.close();code=proc.wait()
    if code:raise RuntimeError(f'ffmpeg returned {code}')
    for name,t in [('cover',0),('motion',5),('ranked',12.5),('save',15),('end',17.1)]:frame(t).save(ROOT/f'{name}.png')
    print('final rank',[(n,round(float(x),5)) for n,x in zip(NAMES,HIST[-1])],flush=True)
if __name__=='__main__':main()