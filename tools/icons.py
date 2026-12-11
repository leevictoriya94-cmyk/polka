from PIL import Image, ImageDraw
S=1024
im=Image.new('RGB',(S,S),'#f5eee3');d=ImageDraw.Draw(im)
d.ellipse((150,170,874,894),fill='#ece5fa')
books=[(250,700,'#7d68b8'),(290,590,'#f2c9a0'),(230,480,'#cdbfee'),(280,370,'#f0b8c4')]
for i,(x,y,c) in enumerate(books):
    w=480 if i%2==0 else 440
    d.rounded_rectangle((x,y,x+w,y+100),radius=26,fill=c)
    d.rounded_rectangle((x+w-70,y+16,x+w-18,y+84),radius=10,fill='#fffaf3')
    d.line((x+40,y+50,x+w-110,y+50),fill=(255,255,255),width=8)
# heart on top
def heart(cx,cy,r,fill):
    d.ellipse((cx-r,cy-r,cx,cy),fill=fill);d.ellipse((cx,cy-r,cx+r,cy),fill=fill)
    d.polygon([(cx-r+6,cy-r/2+30),(cx+r-6,cy-r/2+30),(cx,cy+r*0.95)],fill=fill)
heart(512,250,110,'#d4859f')
im.resize((512,512),Image.LANCZOS).save('/home/user/books-pwa/icon-512.png')
im.resize((192,192),Image.LANCZOS).save('/home/user/books-pwa/icon-192.png')
im.resize((180,180),Image.LANCZOS).save('/home/user/books-pwa/apple-touch-icon.png')
im.resize((64,64),Image.LANCZOS).save('/home/user/books-pwa/favicon.png')
