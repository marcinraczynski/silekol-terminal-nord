"""Uzupełnia łyse place na trawniku (zdjęcie z drona 2.10.2026) trawą z sąsiedztwa tego samego zdjęcia."""
import cv2,numpy as np,sys
src,out=sys.argv[1:3]
full=cv2.imread(src); X,Y=1180,830; im=full[Y:2250,X:2820].copy(); H,W=im.shape[:2]
poly=np.array([(480,14),(410,72),(407,178),(425,245),(425,345),(442,380),(442,436),(470,446),(470,545),(408,606),(410,700),(385,745),(370,790),(360,830),(320,925),(290,1010),(245,1110),(190,1195),(130,1295),(65,1375),(40,1419),(925,1419),(990,1335),(1118,1225),(1238,1086),(1335,960),(1415,850),(1476,745),(1526,620),(1556,500),(1566,430),(1577,360),(1571,300),(1541,222),(1480,170),(1300,103),(1190,45),(1145,58),(1055,52),(1050,72),(1020,94),(910,108),(800,96),(794,128),(622,130),(618,74),(550,74),(492,32)])
lawn=np.zeros((H,W),np.uint8); cv2.fillPoly(lawn,[poly],255)
keep=np.zeros_like(lawn)
for a,b in [((1550,155),(1534,300)),((1592,160),(1548,160)),((1502,412),(1485,570)),((1243,862),(1228,872)),((1234,866),(1221,1047)),((418,235),(418,334)),((402,598),(405,745))]: cv2.line(keep,a,b,255,11)
cv2.rectangle(keep,(422,180),(462,242),255,-1); cv2.rectangle(keep,(1566,366),(1584,396),255,-1); cv2.rectangle(keep,(936,1364),(975,1419),255,-1)
cv2.ellipse(keep,((978,1142),(90,150),0),255,-1); cv2.line(keep,(960,1180),(960,1240),255,30)
f=cv2.GaussianBlur(im,(0,0),1.6).astype(np.float32); b,g,r=cv2.split(f); ex=g-r; lum=f.mean(2)
loc=cv2.GaussianBlur(cv2.medianBlur(im,31).astype(np.float32),(0,0),12).mean(2)
core=((ex<20)&(lum>loc+24)&(lum>62))|((ex<7)&(lum>78))|((ex<13)&(lum>105)&(g-b<45))
m=(core&(lawn>0)&(keep==0)).astype(np.uint8)*255
m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
n,l,st,_=cv2.connectedComponentsWithStats(m)
m=np.isin(l,[i for i in range(1,n) if st[i,4]>=5]).astype(np.uint8)*255
el=lambda k:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))
m=cv2.dilate(m,el(13)); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,el(15)); m&=lawn; m&=~cv2.dilate(keep,el(3))
if len(sys.argv)>3:
    v=im.copy(); v[m>0]=v[m>0]*0.5+np.array([0,0,127]); cv2.imwrite(sys.argv[3],v)
# źródło: czysta trawa
bad=((lawn==0)|(m>0)|(cv2.dilate(keep,el(15))>0)).astype(np.uint8)
low=cv2.GaussianBlur(im,(0,0),10).astype(np.float32); rng=np.random.default_rng(3); res=im.astype(np.float32).copy()
ii=np.zeros((H+1,W+1)); 
# dzielimy duże plamy na kafle, żeby każdy miał bliskie źródło
T=56; yy,xx=np.mgrid[0:H,0:W]
n,l,st,_=cv2.connectedComponentsWithStats(m)
acc=np.zeros((H,W,3),np.float32); wsum=np.zeros((H,W),np.float32)
# wygładzone tło koloru: interpolacja z czystej trawy wokół
ok=(1-bad).astype(np.float32); base=np.zeros((H,W,3),np.float32); have=np.zeros((H,W),np.float32)
for s in (10,20,40,80):
    w=cv2.GaussianBlur(ok,(0,0),s); c=cv2.GaussianBlur(im.astype(np.float32)*ok[...,None],(0,0),s)/np.maximum(w,1e-4)[...,None]
    a=np.clip((w-0.05)/0.25,0,1)*(1-have); base+=c*a[...,None]; have+=a
base+=cv2.GaussianBlur(im.astype(np.float32),(0,0),80)*0+c*(1-have)[...,None]
# detal (wysokie częstotliwości) klonowany z czystych kafli
wn=cv2.GaussianBlur(ok,(0,0),14); clean=cv2.GaussianBlur(im.astype(np.float32)*ok[...,None],(0,0),14)/np.maximum(wn,1e-3)[...,None]
det=im.astype(np.float32)-clean
integ=cv2.integral(bad)
def isclean(x0,y0,x1,y1): return integ[y1,x1]-integ[y0,x1]-integ[y1,x0]+integ[y0,x0]==0
win1=np.minimum(1,np.minimum(np.arange(T)+1,T-np.arange(T))/14); win=np.outer(win1,win1).astype(np.float32)
miss=0
for y0 in range(0,H-T,T-14):
  for x0 in range(0,W-T,T-14):
    if not m[y0:y0+T,x0:x0+T].any(): continue
    tgt=base[y0:y0+T,x0:x0+T].mean((0,1)); best=None
    for R in (260,500,900):
        for _ in range(500):
            x=int(x0+rng.integers(-R,R)); y=int(y0+rng.integers(-R//3,R//3))
            if x<0 or y<0 or x+T>=W or y+T>=H or not isclean(x,y,x+T,y+T): continue
            d=np.abs(clean[y:y+T,x:x+T].mean((0,1))-tgt).sum()+rng.random()*3
            if best is None or d<best[0]: best=(d,x,y)
        if best and best[0]<25: break
    if best is None: miss+=1; continue
    _,x,y=best; p=det[y:y+T,x:x+T]
    acc[y0:y0+T,x0:x0+T]+=p*win[...,None]; wsum[y0:y0+T,x0:x0+T]+=win**2
fill=base+acc/np.sqrt(np.maximum(wsum,1e-3))[...,None]
al=cv2.GaussianBlur(cv2.erode(m,el(3)),(0,0),2.2).astype(np.float32)/255; al[(lawn==0)|(keep>0)]=0
res=res*(1-al[...,None])+fill*al[...,None]
full[Y:2250,X:2820]=np.clip(res,0,255); cv2.imwrite(out,full,[cv2.IMWRITE_JPEG_QUALITY,95]); print('mask%',(m>0).sum()/(lawn>0).sum()*100,'miss',miss)
