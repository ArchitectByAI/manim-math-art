#!/usr/bin/env python3
"""ArchitectByAI Batch03 V08, original reproducible Python/Pillow motion design.
Fictional sales sheet with genuine recomputed arithmetic: 120*25+80*40=6200,
and after one erroneous 80->800 input: 120*25+800*40=35000.
Requires Pillow and ffmpeg. Does NOT depict an actual business spreadsheet.
"""
import math, subprocess, argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).parent; W,H=540,960; FPS=20; FRAMES=360
DARK=(7,13,28); PANEL=(14,26,46); LINE=(53,75,100); INK=(238,247,255)
CYAN=(60,227,222); PINK=(255,111,150); MUTED=(156,185,206); GOLD=(249,203,107)
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(size,b=False): return ImageFont.truetype(BOLD if b else FONT,size)
F={n:ft(n,n>=20) for n in [11,12,13,14,15,17,18,20,22,24,26,28,30,32,35,40,44,47]}
def ease(x):
 x=max(0,min(1,x));return x*x*(3-2*x)
def tween(t,t0,d):return ease((t-t0)/d)
def text(d,xy,s,size=17,color=INK):d.text(xy,s,font=F[size],fill=color)
def centered(d,s,y,size=22,color=INK):
 bb=d.textbbox((0,0),s,font=F[size]);text(d,((W-(bb[2]-bb[0]))/2,y),s,size,color)
def rect(d,x,y,w,h,fill=PANEL,r=12,outline=None,width=1):d.rounded_rectangle((x,y,x+w,y+h),radius=r,fill=fill,outline=outline,width=width)
def cell(d,x,y,w,h,label,value,fill=PANEL,stroke=LINE,highlight=False):
 rect(d,x,y,w,h,fill,r=10,outline=stroke,width=2)
 text(d,(x+12,y+9),label,11,MUTED)
 valcolor=CYAN if highlight else INK
 text(d,(x+12,y+31),value,22,valcolor)
def glow(d,x,y,r,c):
 for i in [4,3,2]:d.ellipse((x-r-i,y-r-i,x+r+i,y+r+i),outline=c,width=1)
def frame(t):
 im=Image.new('RGB',(W,H),DARK);d=ImageDraw.Draw(im)
 for yy in range(0,H,36):d.line((0,yy,W,yy),fill=(10,20,34),width=1)
 for xx in range(0,W,36):d.line((xx,0,xx,H),fill=(10,20,34),width=1)
 text(d,(26,27),'ARCHITECTBYAI   |   AI VISUAL LAB',13,CYAN)
 text(d,(26,73),'CAN ONE TYPO',35,INK);text(d,(26,117),'BREAK THE TOTAL?',35,INK)
 text(d,(27,167),'Follow for visual Python + AI experiments',13,MUTED)
 # upper live sheet
 rect(d,20,218,500,457,(14,28,47),r=20,outline=(46,81,104),width=2)
 text(d,(40,237),'ILLUSTRATIVE SALES SHEET',13,MUTED)
 text(d,(39,272),'ITEM',12,MUTED);text(d,(210,272),'QTY',12,MUTED);text(d,(338,272),'UNIT PRICE',12,MUTED)
 for yy in [302,373,444]:d.line((38,yy,503,yy),fill=(50,73,92),width=1)
 text(d,(39,322),'A',20,INK);text(d,(210,322),'120',20,INK);text(d,(346,322),'$25',20,INK)
 text(d,(39,394),'B',20,INK)
 typo=tween(t,5.1,.3)
 if t<5.1:qty='80'
 else:qty='800'
 # typewriter-like extra zero arriving
 if 4.5<t<5.1 and (int(t*8)%2)==0:qty='80|'
 col=PINK if typo else INK
 rect(d,201,386,114,50,(39,23,45) if typo else (22,42,62),r=9,outline=PINK if typo else LINE,width=2 if typo else 1)
 text(d,(212,395),qty,22,col)
 text(d,(346,394),'$40',20,INK)
 if t>=5.1:
  p=tween(t,5.1,1.25)
  for i in range(5):
   x=300+i*24; y=415+int(45*p)
   d.ellipse((x,y,x+6,y+6),fill=PINK)
 # subtotal cells
 text(d,(39,475),'ROW A',12,MUTED);text(d,(265,475),'ROW B',12,MUTED)
 rect(d,39,496,215,67,(19,47,60),r=12,outline=(59,154,159))
 text(d,(54,511),'120 x $25',13,MUTED);text(d,(54,531),'$3,000',26,CYAN)
 rect(d,265,496,236,67,(42,25,45) if typo else (19,47,60),r=12,outline=PINK if typo else (59,154,159),width=2)
 text(d,(280,511),'800 x $40' if typo else '80 x $40',13,MUTED)
 text(d,(280,531),'$32,000' if typo else '$3,200',26,PINK if typo else CYAN)
 # flowing pulse from changed cell to total
 if t>=6.1 and t<12.6:
  p=(t-6.1)%1.25/1.25
  cx=370; cy=572+104*p
  d.line((370,563,370,648),fill=(90,40,72),width=5)
  glow(d,cx,cy,5,PINK)
 # summary panel
 rect(d,20,697,500,119,(22,34,53),r=18,outline=(56,83,100),width=2)
 text(d,(41,718),'GRAND TOTAL',15,MUTED)
 wrong=tween(t,7.3,.75)
 old=6200; new=35000
 shown=round(old+(new-old)*wrong)
 text(d,(39,744),f'${shown:,}',40,PINK if wrong else CYAN)
 if t>=8.2: text(d,(310,751),'+ $28,800',20,PINK)
 # insight captions and save card
 if t<3.0:
  centered(d,'TWO ROWS. ONE SIMPLE TOTAL.',848,18,INK)
  centered(d,'Everything looks normal...',876,15,MUTED)
 elif t<7.8:
  centered(d,'80 BECOMES 800',845,26,PINK)
  centered(d,'One extra zero changes a formula.',879,15,MUTED)
 elif t<13.9:
  centered(d,'THE ERROR SPREADS',843,24,INK)
  centered(d,'$6,200  ->  $35,000',880,20,PINK)
 elif t<16:
  rect(d,17,824,506,114,(16,49,58),r=15,outline=CYAN,width=2)
  centered(d,'SAVE THIS CHECK',831,22,CYAN)
  centered(d,'VERIFY INPUTS + RECONCILE TOTALS',864,15,INK)
  centered(d,'One wrong cell can change the result.',893,13,MUTED)
 else:
  rect(d,12,820,516,132,(16,41,55),r=16,outline=CYAN,width=2)
  centered(d,'BUILD CONFIDENCE IN EXCEL',829,20,INK)
  centered(d,'EXCEL ESSENTIALS',856,26,CYAN)
  centered(d,'Explore the toolkit',894,15,INK)
  centered(d,'architectbyai.com',918,20,INK)
 # subtle moving progress rail
 d.rectangle((20,946,520,949),fill=(38,57,74))
 d.rectangle((20,946,20+int((500*(t/18))),949),fill=CYAN)
 return im

def main():
 pa=argparse.ArgumentParser();pa.add_argument('--output',default=str(ROOT/'B03_V08_One_Typo_1080x1920.mp4'));a=pa.parse_args()
 # Generate at native 540x960 and upscale using Lanczos in ffmpeg.
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','pipe:0','-vf','scale=1080:1920:flags=lanczos','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',a.output]
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for i in range(FRAMES):
  proc.stdin.write(frame(i/FPS).tobytes())
  if i%100==0:print('frame',i,flush=True)
 proc.stdin.close()
 if proc.wait():raise RuntimeError('ffmpeg video encoding failed')
 for key,t in [('cover',.6),('typo',5.8),('total',9),('save',14.7),('end',17)]:frame(t).resize((1080,1920)).save(ROOT/(key+'.png'))
 print(a.output,flush=True)
if __name__=='__main__':main()