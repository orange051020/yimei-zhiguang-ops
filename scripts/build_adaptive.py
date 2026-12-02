# -*- coding: utf-8 -*-
"""
最终版：自适应屏高，内容密实无空白
每屏元素：日期+英文 / 大标题+拼音 / 满宽大图 / 8-10行正文 / 第二张图 / 品牌落款 / 线描贯穿
高度由内容决定，不预留空白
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
    """按宽度等比裁一张图"""
    src=cool(Image.open(os.path.join(FR,fn)).convert('RGB'))
    h=int(src.height*w/src.width)
    return src.resize((w,h),Image.LANCZOS)

def botanical(d,x,y,h,color=LINE):
    """线描茎贯穿，叶片清晰"""
    for i in range(max(1,h//100)):
        yy=y+i*100
        d.line([(x,y),(x,y+h)],fill=(228,233,238),width=2)
        for sgn in (-1,1):
            lx=x+sgn*(58+16*math.sin(i)); ly=yy+32
            d.line([(x,yy+50),(lx,ly)],fill=color,width=2)
            d.ellipse((lx-34,ly-13,lx+34,ly+13),outline=color,width=2)

CONTENT=[
 dict(title=["备考人别硬扛","给紧绷一小时的松"],py="BEI KAO REN BIE YING KANG",en=("PREPARATION","NECK & SHOULDER"),
      p1="f1.0.jpg",p2="f22.8.jpg",date="2026 · 备考季",
      body=["图书馆坐了一整天，题刷了一套又一套。","肩膀先撑不住，脖子发僵，脑子也跟着昏沉。","这不是矫情，是身体在提醒你——该歇一会儿了。","走进这里，先把节奏放慢。","仪器靠墙备好，毛巾和干花摆在床边。","灯调暗，声音放轻，把图书馆的紧张关在门外。","躺下的那一刻，人比想象中安静得更快。","给自己一小时，把紧绷交出去。"]),
 dict(title=["从肩背开始","把紧绷慢慢松开"],py="CONG JIAN BEI KAI SHI",en=("SHOULDER","SLOW RELEASE"),
      p1="f10.0.jpg",p2="f14.5.jpg",date="CHAPTER 02 · RELEASE",
      body=["在久坐与低头之间，藏着说不出的僵。","力道缓缓渗入，舒缓颈项紧绷，轻柔梳理背部脉络。","抚平备考的焦躁，让呼吸跟着慢下来。","当掌心的温度贴上背，感知身体慢慢舒展。","手掌贴着背，顺着往下推。","把压了一整天的劲儿，一点点揉开。","告别疲惫与纷乱，让身心归于平缓、从容、自在。"]),
 dict(title=["这不是偷懒","是给脑子换气"],py="ZHE BU SHI TOU LAN",en=("REST","FRESH AGAIN"),
      p1="f19.5.jpg",p2="f6.3.jpg",date="CHAPTER 03 · RECHARGE",
      body=["题还会等你，但身体不会。","一次放松换一次清醒，比硬扛多走一步。","四六级要过，人也别垮。","把紧绷留在这里，把状态带回图书馆。","在两张护理床之间，把紧绷放下来。","慢一点，也是一种效率。"]),
 dict(title=["忙里偷闲","留一点时间给自己"],py="MANG LI TOU XIAN",en=("REST","YOU MATTER MORE"),
      p1="f25.5.jpg",p2="f1.0.jpg",date="伊美之光 · YIMEI ZHIGUANG",
      body=["备考很重要，但你更重要。","叠好的毛巾，旁边一枝绿植。","用的都备在床边，人已经松下来。","伊美之光 · 华商店","广州华商学院 创科楼707","到店前可先私信预约，我们给你留一张铺好的床。"]),
]

def build_screen(sc):
    # 先算内容高度
    y=180
    y+=60                                  # side caps
    for t in sc["title"]: y+=100           # 大标题2行
    y+=70                                  # 拼音
    # 图1
    im1=photo(None,sc["p1"],940); h1=im1.height
    y+=h1+70
    # 日期
    y+=60
    # 正文8-10行
    y+=len(sc["body"])*78+120
    # 图2
    im2=photo(None,sc["p2"],760); h2=im2.height
    y+=h2+140
    H=y+200
    s=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(s)
    botanical(d,70,180,H-360); botanical(d,930,500,H-700)
    side(d,sc["en"][0],sc["en"][1],180)
    y=300
    for t in sc["title"]: y=ctext(d,t,F(SERIF,74),y)+32
    y+=20
    y=ctext(d,sc["py"],F(SANS,20),y,fill=MUTE)+60
    s.paste(im1,(30,y)); y+=h1+70
    y=ctext(d,sc["date"],F(SANS,22),y,fill=MUTE)+80
    for line in sc["body"]: y=ctext(d,line,F(SANS,34),y,fill=(56,64,72))+78
    y+=100
    s.paste(im2,((W-760)//2,y)); y+=h2+140
    ctext(d,"伊美之光 · 华商店",F(SERIF,38),y,fill=INK)
    return s

def build(name):
    ims=[build_screen(sc) for sc in CONTENT]
    TH=sum(i.height for i in ims)
    full=Image.new('RGB',(W,TH),BG); y=0
    for im in ims: full.paste(im,(0,y)); y+=im.height
    out=os.path.join(OUT,f"伊美之光-公众号长图-{name}-终版.jpg")
    full.save(out,quality=93)
    print("SAVED:",out,full.size,os.path.getsize(out))
    for i,im in enumerate(ims): print(" 屏",i+1,im.size)

build("A_备考主题")
