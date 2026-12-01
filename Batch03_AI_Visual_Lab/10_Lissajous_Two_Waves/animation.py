#!/usr/bin/env python3
"""ArchitectByAI AI Visual Lab — original Lissajous-curve video.

Actual parametric math: x=sin(3*t + phase), y=sin(4*t).
Reproducible video with Pillow, NumPy, FFmpeg (no third-party clips).
Run python animation.py in this folder; writes the delivery MP4 and QA PNGs.
"""
from pathlib import Path
import math, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).parent; W,H=480,854; FPS=20; DUR=18; N=FPS*DUR
BG=(7,12,28); INK=(241,247,253); MUTE=(158,179,205); ICE=(104,239,238); ROSE=(255,120,170)
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def font(n,bold=False):return ImageFont.truetype(FB if bold else F,n)
f9=font(11);f11=font(13);f15=font(16);f19=font(20,True);f25=font(25,True);f31=font(31,True)
def textcenter(d,s,y,f,color):
    box=d.textbbox((0,0),s,font=f);d.text(((W-(box[2]-box[0]))/2,y),s,font=f,fill=color)
def ease(x):
    x=max(0,min(1,x));return x*x*(3-2*x)

def draw_frame(t):
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    # dark atmospheric pinstripes and orbit field
    for x in range(26,W,58): d.line([(x,203),(x,690)],fill=(14,27,45),width=1)
    for y in range(214,689,62):d.line([(15,y),(465,y)],fill=(14,27,45),width=1)
    d.text((24,21),'ARCHITECTBYAI  |  AI VISUAL LAB',font=f11,fill=ICE)
    d.text((24,55),'CAN TWO WAVES',font=f31,fill=INK)
    d.text((24,92),'DRAW A FLOWER?',font=f31,fill=INK)
    # Early CTA inside first 3 seconds and recurring quiet series promise
    d.rounded_rectangle((23,145,457,184),radius=12,fill=(18,43,57))
    d.text((35,155),'FOLLOW @architectbyai',font=f15,fill=ICE)
    d.text((276,157),'Tools in bio',font=f11,fill=INK)
    cx,cy=240,437; R=202
    for rad in [R,round(R*.72),round(R*.36)]:d.ellipse((cx-rad,cy-rad,cx+rad,cy+rad),outline=(30,52,75),width=1)
    d.line((cx-R-4,cy,cx+R+4,cy),fill=(33,57,81))
    d.line((cx,cy-R-4,cx,cy+R+4),fill=(33,57,81))
    # Two ratio-waves draw a coherent 3:4 Lissajous figure. The phase is constant for a closed curve.
    total=2*math.pi
    progress=ease((t-.05)/9.7) if t<10 else 1
    portion=max(.065,progress)
    n=max(110,int(1450*portion))
    theta=np.linspace(0,total*portion,n)
    phase=math.pi/3
    xs=cx+R*.91*np.sin(3*theta+phase)
    ys=cy-R*.91*np.sin(4*theta)
    p=list(zip(xs.astype(int).tolist(),ys.astype(int).tolist()))
    # original glowing strokes via multilayer lines
    if len(p)>1:
        d.line(p,fill=(30,99,114),width=10,joint='curve')
        d.line(p,fill=(56,182,193),width=5,joint='curve')
        d.line(p,fill=ICE,width=2,joint='curve')
        for i in range(0,len(p)-1,max(1,len(p)//130)):
            xx,yy=p[i]; d.ellipse((xx-1,yy-1,xx+1,yy+1),fill=ROSE)
        hx,hy=p[-1];d.ellipse((hx-7,hy-7,hx+7,hy+7),fill=ROSE)
        d.ellipse((hx-3,hy-3,hx+3,hy+3),fill=INK)
    d.rounded_rectangle((28,651,452,704),radius=16,fill=(15,31,52),outline=(33,62,83),width=1)
    d.text((44,662),'WAVE X',font=f9,fill=MUTE);d.text((44,679),'sin(3t + π/3)',font=f15,fill=ICE)
    d.text((274,662),'WAVE Y',font=f9,fill=MUTE);d.text((274,679),'sin(4t)',font=f15,fill=ROSE)
    if t<3:
        textcenter(d,'2 simple waves. 1 impossible-looking shape.',724,f15,INK)
    elif t<10:
        textcenter(d,'Watch the ratios weave a closed curve.',724,f15,INK)
    elif t<14:
        textcenter(d,'No AI image generation. Just mathematics.',724,f15,INK)
    elif t<16:
        d.rounded_rectangle((15,716,465,788),radius=18,fill=(20,49,61),outline=ICE,width=2)
        textcenter(d,'SAVE THE EQUATION',723,f19,INK)
        textcenter(d,'x = sin(3t + π/3)  |  y = sin(4t)',757,f15,ICE)
    else:
        # exactly one featured offer, independent of the educational message
        d.rounded_rectangle((13,707,467,829),radius=20,fill=(18,43,62),outline=ICE,width=2)
        textcenter(d,'DATA INTELLIGENCE & ANALYTICS',723,f19,INK)
        textcenter(d,'Turn patterns into clearer decisions.',755,f15,MUTE)
        textcenter(d,'architectbyai.com',785,f19,ICE)
    if t<16:textcenter(d,'Visual Python + AI + Data Science  •  New experiments',816,f9,MUTE)
    return im

def main():
    outfile=ROOT/'B03_V10_Two_Waves_1080x1920.mp4'
    # Render directly to ffmpeg at original 480x854, upscale via Lanczos to 1080x1920.
    cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate',str(FPS),'-i','pipe:0','-vf','scale=1080:1920:flags=lanczos,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','20','-movflags','+faststart',str(outfile)]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    for i in range(N):
        p.stdin.write(draw_frame(i/FPS).tobytes())
        if i in (0,40,150,290,340):draw_frame(i/FPS).save(ROOT/f'qa_{i:03d}.png')
    p.stdin.close()
    if p.wait()!=0:raise SystemExit('FFmpeg encode failed')
    print(outfile)
if __name__=='__main__':main()