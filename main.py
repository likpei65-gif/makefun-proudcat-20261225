
import os, zlib, struct, math
W=H=1024
px=bytearray(W*H*3)
def rect(x,y,w,h,c):
    x,y=int(x),int(y); w,h=int(w),int(h)
    x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    row=bytes(c)*(x1-x0)
    for yy in range(y0,y1):
        i=(yy*W+x0)*3; px[i:i+len(row)]=row
def circ(cx,cy,r,c):
    for yy in range(int(cy-r),int(cy+r)+1):
        if 0<=yy<H:
            dx=int((max(0,r*r-(yy-cy)**2))**.5); rect(cx-dx,yy,2*dx+1,1,c)
def ell(cx,cy,rx,ry,c):
    for yy in range(int(cy-ry),int(cy+ry)+1):
        if 0<=yy<H:
            t=(yy-cy)/ry; dx=int(rx*(max(0,1-t*t))**.5); rect(cx-dx,yy,2*dx+1,1,c)
def tri(x1,y1,x2,y2,x3,y3,c):
    miny,maxy=int(min(y1,y2,y3)),int(max(y1,y2,y3))
    for yy in range(miny,maxy+1):
        xs=[]
        for (ax,ay,bx,by) in [(x1,y1,x2,y2),(x2,y2,x3,y3),(x3,y3,x1,y1)]:
            if ay==by: continue
            if min(ay,by)<=yy<max(ay,by): xs.append(ax+(yy-ay)*(bx-ax)/(by-ay))
        if len(xs)>=2: rect(min(xs),yy,max(xs)-min(xs)+1,1,c)
def save():
    raw=b''.join(b'\x00'+bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
    def chunk(t,d): return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
    png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(raw,6))+chunk(b'IEND',b'')
    os.makedirs('/output',exist_ok=True)
    open('/output/entry.png','wb').write(png)

# room
rect(0,0,W,700,(238,226,205)); rect(0,700,W,324,(170,120,80))
for i in range(8): rect(0,700+i*42,W,4,(150,102,66))
rect(90,90,300,380,(190,215,230)); rect(90,90,300,18,(120,90,60)); rect(90,452,300,18,(120,90,60)); rect(90,90,18,380,(120,90,60)); rect(372,90,18,380,(120,90,60)); rect(231,90,14,380,(120,90,60))
circ(300,180,42,(255,214,110))
# overturned flowerpot + soil + plant
tri(150,830,330,830,285,720,(196,90,52)); tri(150,830,285,720,195,720,(172,74,42))
ell(430,845,190,42,(92,64,42)); ell(560,830,90,30,(110,78,50))
for (x,y) in [(380,800),(470,815),(540,795),(620,820)]: circ(x,y,16,(92,64,42))
for a in range(9):
    ang=a*0.7; x=300+int(120*math.cos(ang)); y=760+int(55*math.sin(ang)); ell(x,y,52,20,(72,150,82))
circ(300,760,26,(52,120,64))
# spilled coffee cup
rect(700,855,120,62,(250,250,248)); ell(760,855,60,16,(120,76,44))
ell(640,925,150,26,(122,78,46)); ell(830,930,90,20,(140,92,54))
# proud cat sitting center-right
body=(245,150,60); dark=(214,112,38); cream=(255,232,200)
ell(620,660,150,190,body)          # body
ell(620,720,92,130,cream)          # chest
circ(620,420,128,body)             # head
tri(520,350,545,215,605,320,body); tri(720,350,695,215,635,320,body)  # ears
tri(540,330,552,255,590,318,(255,180,170)); tri(700,330,688,255,650,318,(255,180,170))
for i,x in enumerate([565,620,675]): rect(x-8,305,16,55,dark)  # forehead stripes
# smug closed eyes
for cx in (565,675):
    for t in range(-34,35):
        y=425+int(14*(1-(t/34)**2)); rect(cx+t,y,5,7,(60,40,30))
circ(620,478,13,(230,110,120))      # nose
for t in range(-26,27):             # smirk
    y=512-int(abs(t)*0.35); rect(620+t,y,4,5,(90,55,40))
for s in (-1,1):                    # whiskers
    for dy in (-18,0,18):
        for t in range(90): rect(620+s*(45+t),478+dy+int(t*0.12*(1 if dy>=0 else -1)),4,3,(255,255,255))
ell(520,845,62,30,body); ell(720,845,62,30,body)  # paws
for x in (500,540,700,740): rect(x,828,6,26,dark)
# tail curling round
for t in range(160):
    ang=math.radians(200-t); x=620+int(215*math.cos(ang)); y=760+int(95*math.sin(ang)); circ(x,y,26,body)
circ(405,700,30,dark)
save()
