from PIL import Image, ImageDraw
from pathlib import Path
Path("assets/icons").mkdir(parents=True, exist_ok=True)
for size in [48,72,96,144,192,512]:
    im=Image.new("RGBA",(size,size),(12,35,55,255))
    d=ImageDraw.Draw(im)
    m=size*.07
    d.rounded_rectangle((m,m,size-m,size-m),radius=size*.24,fill=(12,124,91,255))
    # warm circular accent
    d.ellipse((size*.16,size*.13,size*.84,size*.81),fill=(250,183,62,255))
    # shopping basket
    x=size*.24; y=size*.40; w=size*.52; h=size*.32
    d.rounded_rectangle((x,y,x+w,y+h),radius=size*.06,fill=(255,255,255,255))
    d.line((x+size*.06,y-size*.12,x+w-size*.06,y-size*.12),fill=(255,255,255,255),width=max(2,int(size*.055)))
    d.line((x+size*.12,y-size*.1,x+size*.22,y+size*.12),fill=(255,255,255,255),width=max(2,int(size*.045)))
    d.line((x+w-size*.12,y-size*.1,x+w-size*.22,y+size*.12),fill=(255,255,255,255),width=max(2,int(size*.045)))
    # receipt rising behind basket
    d.rounded_rectangle((size*.39,size*.20,size*.64,size*.53),radius=size*.025,fill=(255,255,255,255))
    d.line((size*.44,size*.29,size*.59,size*.29),fill=(12,124,91,255),width=max(1,int(size*.025)))
    d.line((size*.44,size*.36,size*.57,size*.36),fill=(12,124,91,255),width=max(1,int(size*.025)))
    d.rounded_rectangle((x,y,x+w,y+h),radius=size*.06,outline=(12,82,67,255),width=max(1,int(size*.025)))
    for xx in [x+size*.14,x+w-size*.14]:
        r=size*.04; d.ellipse((xx-r,y+h+size*.02,xx+r,y+h+size*.02+2*r),fill=(255,255,255,255))
    im.save(f"assets/icons/kasirku-{size}.png")
