# -*- coding: utf-8 -*-
"""
A版健身人群改版：自适应屏高
改动：1) 标题修病句、换健身方向  2) 正文按健身痛点重写  3) 图片统一800宽居中  4) 保持4屏自适应
"""
from PIL import Image, ImageDraw, ImageFont
import os, math

BASE=r'C:\Users\12726\Desktop\新媒体运营\伊美之光-肩颈SPA-小红书图文'
FR=r'C:\Users\12726\AppData\Local\Temp\clean_frames'
OUT=os.path.join(BASE,'公众号长图')
W=1000
BG=(236,240,243); INK=(34,42,50); MUTE=(135,145,155); LINE=(220,226,232)
SERIF=r'C:\Windows\Fonts\simsun.ttc'; SANS=r"C:\Windows\Fonts\msyh.ttc"
F=lambda p,s: ImageFont.truetype(p,s)

def cool(im):
    r,g,b=im.split(); r=r.point(lambda v:int(v*0.90)); b=b.point(lambda v:min(255,int(v*1.10)))
    return Image.merge('RGB',(r,g,b))
def ctext(d,t,font,y,fill=INK):
    bb=d.textbbox((0,0),t,font=font); d.text(((W-(bb[2]-bb[0]))//2,y),t,font=font,fill=fill)
    return y+(bb[3]-bb[1])
def side(d,l,r,y):
    f=F(SANS,18); d.text((70,y),l,font=f,fill=MUTE)
    bb=d.textbbox((0,0),r,font=f); d.text((W-70-(bb[2]-bb[0]),y),r,font=f,fill=MUTE)

def photo(im,fn,w):
    src=cool(Image.open(os.path.join(FR,fn)).convert('RGB'))
    h=int(src.height*w/src.width)
    return src.resize((w,h),Image.LANCZOS)

def botanical(d,x,y,h,color=LINE):
    for i in range(max(1,h//100)):
        yy=y+i*100
        d.line([(x,y),(x,y+h)],fill=(228,233,238),width=2)
        for sgn in (-1,1):
            lx=x+sgn*(58+16*math.sin(i)); ly=yy+32
            d.line([(x,yy+50),(lx,ly)],fill=color,width=2)
            d.ellipse((lx-34,ly-13,lx+34,ly+13),outline=color,width=2)

IMGW=800  # 全部图片统一800宽

CONTENT=[
 dict(title=["来看看","你今天健身成果浪费了吗"],py="LAI KAN KAN · JIAN SHEN CHENG GUO",en=("FITNESS","RECOVERY HOUR"),
      p1="f1.0.jpg",p2="f22.8.jpg",date="2026 · 练后修复季",
      body=["健身房练完，人是爽的，肩颈是僵的。","推举时用了多大的力，练完脖子就有多硬。","拉伸做了，紧绷还是被带回了宿舍。","肌肉需要恢复，肩颈也一样。","走进这里，先把节奏放慢。","灯调暗，声音放轻，把杠铃的重量关在门外。","躺下的那一刻，人比想象中松得更快。","给自己一小时，把练后的紧绷交出去。"]),
 dict(title=["练后一两天","是肩颈最僵的时候"],py="LIAN HOU YI LIANG TIAN",en=("RECOVERY","NECK & SHOULDER"),
      p1="f10.0.jpg",p2="f14.5.jpg",date="CHAPTER 02 · RECOVERY",
      body=["抬手摸后脑都费劲，翻身都要酝酿一下。","力道缓缓渗入，松开练硬的肩颈，梳理背部的酸胀。","只练不松，肌肉一直绷着，线条反而出不来。","当掌心的温度贴上背，僵住的部位慢慢化开。","手掌贴着背，顺着往下推。","把练剩的酸胀，一点点揉散。","松下来的肌肉，才有该有的形状。"]),
 dict(title=["别让肩颈","拖了全身的后腿"],py="BIE RANG JIAN JING",en=("GROWTH","RECOVER FIRST"),
      p1="f19.5.jpg",p2="f6.3.jpg",date="CHAPTER 03 · RECOVER",
      body=["练是长肌肉，松是给线条。","只加重不放松，越练越僵，体态反而垮。","下一次训练前，先把这一次的紧绷清零。","把酸胀留在这里，把状态带回健身房。","慢一点，恢复也是一种训练。"]),
 dict(title=["练后留一小时","给辛苦的身体"],py="LIAN HOU LIU YI XIAO SHI",en=("REST","YOU TRAIN HARD"),
      p1="f25.5.jpg",p2="f1.0.jpg",date="伊美之光 · YIMEI ZHIGUANG",
      body=["举得动铁，也要放得下肩。","叠好的毛巾，旁边一枝绿植。","用的都备在床边，人已经松下来。","伊美之光 · 华商店","广州华商学院 创科楼707","到店前可先私信预约，我们给你留一张铺好的床。"]),
]

def build_screen(sc):
    # 用真实字体度量预算高度，与绘制阶段完全一致
    tmp=ImageDraw.Draw(Image.new('RGB',(10,10)))
    th=lambda t,f: (lambda bb: bb[3]-bb[1])(tmp.textbbox((0,0),t,font=f))
    y=180+60
    for t in sc["title"]:
        fs=min(74,880//len(t)); y+=th(t,F(SERIF,fs))+32
    y+=th(sc["py"],F(SANS,20))+60
    im1=photo(None,sc["p1"],IMGW); h1=im1.height; y+=h1+70
    y+=th(sc["date"],F(SANS,22))+80
    for line in sc["body"]: y+=th(line,F(SANS,34))+78
    y+=100
    im2=photo(None,sc["p2"],IMGW); h2=im2.height; y+=h2+140
    y+=th("伊美之光 · 华商店",F(SERIF,38))
    H=y+160
    s=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(s)
    botanical(d,70,180,H-360); botanical(d,930,500,H-700)
    side(d,sc["en"][0],sc["en"][1],180)
    y=300
    for t in sc["title"]:
        fs=min(74, 880//len(t))          # 长句自动缩字号
        y=ctext(d,t,F(SERIF,fs),y)+32
    y+=20
    y=ctext(d,sc["py"],F(SANS,20),y,fill=MUTE)+60
    s.paste(im1,((W-IMGW)//2,y)); y+=h1+70
    y=ctext(d,sc["date"],F(SANS,22),y,fill=MUTE)+80
    for line in sc["body"]: y=ctext(d,line,F(SANS,34),y,fill=(56,64,72))+78
    y+=100
    s.paste(im2,((W-IMGW)//2,y)); y+=h2+140
    ctext(d,"伊美之光 · 华商店",F(SERIF,38),y,fill=INK)
    return s

def build(name):
    ims=[build_screen(sc) for sc in CONTENT]
    TH=sum(i.height for i in ims)
    full=Image.new('RGB',(W,TH),BG); y=0
    for im in ims: full.paste(im,(0,y)); y+=im.height
    out=os.path.join(OUT,f"伊美之光-公众号长图-{name}.jpg")
    full.save(out,quality=93)
    print("SAVED:",out,full.size,os.path.getsize(out))
    for i,im in enumerate(ims): print(" 屏",i+1,im.size)

build("A_健身主题-终版")
