from PIL import Image,ImageDraw,ImageFont,ImageFilter
import math,subprocess,random
from pathlib import Path
P=Path(__file__).parent; W,H=540,960;FPS=18;DURATION=18
fontpath='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';boldpath='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def f(sz,b=False):return ImageFont.truetype(boldpath if b else fontpath,sz)
BG='#071721'; WHITE='#EDF8F5'; CYAN='#74E4D6'; MUTED='#9AB6B5'; PINK='#E9B4A4'
def rounded(d,xy,r,fill,outline=None,width=1):d.rounded_rectangle(xy,r,fill=fill,outline=outline,width=width)
def txt(d,x,y,s,size=18,color=WHITE,b=False):d.text((x,y),s,font=f(size,b),fill=color)
def crop_fit(im,w,h):
 im=im.convert('RGB');sf=min(w/im.width,h/im.height)
 im=im.resize((int(im.width*sf),int(im.height*sf)),Image.Resampling.LANCZOS)
 canvas=Image.new('RGB',(w,h),'#E7EBE5');canvas.paste(im,((w-im.width)//2,(h-im.height)//2));return canvas
def webpanel(mode='after',mobile=False,hover=False):
 w,h=(390,625) if mobile else (890,570)
 im=Image.new('RGB',(w,h),'#F6F3EB' if mode=='after' else '#FAFAFA');d=ImageDraw.Draw(im)
 if mode=='before':
  txt(d,28,22,'Aurelia Interiors',29,'#222222',1);d.line((25,74,w-25,74),fill='#AAA',width=2)
  txt(d,27,98,'Home   About    Services   Contact',17,'#444444');txt(d,27,178,'Interior design',40,'#222222',1)
  txt(d,27,247,'We offer interior design solutions.',16,'#555555');txt(d,27,271,'Call us for details.',16,'#555555')
  rounded(d,(27,318,167,365),2,'#E0E0E0','#A0A0A0');txt(d,49,328,'Learn more',14,'#222222')
  rounded(d,(27,397,w-27,h-29),0,'#DDDDDD','#AAAAAA');txt(d,42,420,'IMAGE PLACEHOLDER',15,'#888888')
  return im
 green='#1A343A';sea='#397B81'
 txt(d,30,19,'A U R E L I A .',25,green,1);txt(d,w-260,26,'SPACES     STUDIO     CONTACT' if not mobile else 'MENU',12,sea,1)
 d.line((28,68,w-28,68),fill='#C2D8D4',width=2)
 if mobile:
  txt(d,29,95,'ARCHITECTURE  /  INTERIORS',11,sea,1);txt(d,29,132,'Spaces',49,green);txt(d,29,186,'worth feeling.',40,sea)
  txt(d,30,252,'Thoughtful interiors shaped',15,green);txt(d,30,273,'by light, materials and life.',15,green)
  rounded(d,(29,315,286,366),2,'#397B81' if hover else green);txt(d,48,328,'EXPLORE THE STUDIO  ↗',15,'#FFFFFF',1)
  x0,y0,x1,y1=25,397,w-25,605
 else:
  txt(d,41,104,'ARCHITECTURE  /  INTERIORS  /  ATMOSPHERE',12,sea,1)
  txt(d,43,165,'Spaces',67,green);txt(d,41,250,'worth feeling.',54,sea)
  txt(d,46,343,'Thoughtful interiors shaped by light,',17,'#627D7A');txt(d,46,369,'materials and the way you live.',17,'#627D7A')
  rounded(d,(45,420,333,476),3,'#397B81' if hover else green);txt(d,63,435,'EXPLORE THE STUDIO  ↗',15,'#FFFFFF',1)
  x0,y0,x1,y1=510,100,w-35,512
 rounded(d,(x0,y0,x1,y1),110,'#BCD8CB')
 d.rounded_rectangle((x0+23,y0+40,x1-22,y1-35),90,fill='#E6E6D4')
 d.rounded_rectangle((x0+50,y0+55,x1-40,y1-83),75,fill='#94BBB0')
 d.ellipse((x0+70,y0+85,x1-40,y0+165),fill='#C9DFD7')
 d.rectangle((x0,y1-87,x1,y1),fill='#C0AA91')
 d.rounded_rectangle((x0+50,y1-130,x1-35,y1-57),35,fill='#EFE0C7')
 d.rounded_rectangle((x0+57,y1-87,x1-43,y1-57),18,fill='#D7C4A7')
 d.ellipse((x1-140,y1-61,x1-42,y1-44),fill='#59625E')
 if not mobile:
  rounded(d,(x1-195,y1-128,x1-8,y1-82),5,'#FFF7E7');txt(d,x1-185,y1-117,'Designed to feel',12,green);txt(d,x1-185,y1-101,'like home.',12,sea)
 return im
BEFORE=webpanel('before');AFTER=webpanel();MOBILE=webpanel(mobile=True);HOVER=webpanel(hover=True)
def slide(t):
 im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
 for i in range(22):
  x=(i*87+27)%W;y=(i*167+80)%H;d.ellipse((x,y,x+2,y+2),fill='#1B3B45')
 txt(d,32,27,'ARCHITECTBYAI  /  WEB DESIGN LAB',15,CYAN,1)
 txt(d,32,76,'WHAT IF YOUR',33,WHITE,1)
 txt(d,32,117,'WEBSITE FELT ALIVE?',30,WHITE,1)
 txt(d,32,170,'FOLLOW FOR BEAUTIFUL CODE  •  PROFILE → WEBSITE',13,MUTED,1)
 # upper card showing actual html/css/js text style
 rounded(d,(22,225,518,438),20,'#101E29','#294753',2)
 txt(d,41,244,'</>  HTML + CSS + JAVASCRIPT',16,CYAN,1)
 lines=['<section class="hero">','  <h1>Spaces worth feeling.</h1>','  <button>Explore the studio</button>','</section>','.hero { display: grid; gap: 42px; }','button:hover { transform: translateY(-5px); }']
 for j,s in enumerate(lines):
  col='#B9D7D7' if j<4 else '#E0B7A8'
  visible=min(len(s),max(0,int((t*27-j*9)))) if t<5 else len(s)
  txt(d,45,282+j*23,s[:visible],13,col)
 # page compare stage and stage tags
 if t<3.2:
  progress=max(0,min(1,t/3.2));target=BEFORE;label='BEFORE / ORDINARY TEMPLATE'
 elif t<10.7:
  target=AFTER;label='AFTER / ORIGINAL INTERACTIVE DESIGN'
 elif t<13.8:
  target=MOBILE;label='RESPONSIVE / MOBILE EXPERIENCE'
 elif t<16:
  target=HOVER;label='SAVE: DESIGN + MOTION + RESPONSIVENESS'
 else:
  target=AFTER;label='ARCHITECTBYAI  /  WEBSITE DEVELOPMENT'
 rounded(d,(20,460,520,875),18,'#122D36','#457B7D',2)
 txt(d,37,479,label,15,CYAN,1)
 if target is MOBILE:
  target=target.resize((235,376),Image.Resampling.LANCZOS)
  im.paste(target,(153,517))
 else:
  shot=crop_fit(target,454,342)
  if 3.2<t<6.7:
   # wipe from original mock to final website, visibly reveal the redesign
   before=crop_fit(BEFORE,454,342);a=max(0,min(1,(t-3.2)/3.5));border=int(454*a)
   before.paste(shot.crop((0,0,border,342)),(0,0));shot=before
   d.line((43+border,518,43+border,856),fill=CYAN,width=4)
  im.paste(shot,(43,517))
  d=ImageDraw.Draw(im)
  if 7.6<t<10.7:
   # interactive CTA hover from runnable site model
   circ=(int(120+72*math.sin((t-7.6)*1.2)),int(812-140*min(1,(t-7.6)/3)))
   d.ellipse((circ[0]-11,circ[1]-11,circ[0]+11,circ[1]+11),fill=CYAN,outline='#1B4850',width=4)
 if t<16:
  txt(d,35,900,'ORIGINAL FICTIONAL WEBSITE DEMONSTRATION',12,MUTED)
 elif t>=16:
  rounded(d,(15,875,525,952),14,'#133F46',CYAN,2)
  txt(d,32,887,'YOUR BRAND DESERVES BETTER.',19,WHITE,1)
  txt(d,32,916,'Website Development  |  architectbyai.com',15,CYAN,1)
 return im

def main():
 out=P/'WebDesignLab_01_Transformation_1080x1920.mp4'
 cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','pipe:0','-vf','scale=1080:1920:flags=lanczos','-an','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(out)]
 p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for i in range(FPS*DURATION):
  frame=slide(i/FPS);p.stdin.write(frame.tobytes())
  if i in [0,65,150,235,295]:frame.save(P/f'qa_{i}.png')
 p.stdin.close();assert p.wait()==0
 print(out,out.stat().st_size)
if __name__=='__main__':main()