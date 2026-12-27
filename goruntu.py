import cv2,numpy as np,glob,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
from cfg import *
W,H=1280,720;GF='fontlar/'  # Poppins-Bold.ttf ve Poppins-Medium.ttf (Google Fonts)
f=lambda n,s:ImageFont.truetype(GF+n,s)
def load(k):
    c=cv2.VideoCapture(glob.glob(U+k+'*')[0]);o=[]
    while 1:
        r,x=c.read()
        if not r:return o
        o.append(x)
def pmap(m,t):return np.interp(t,[a for a,_ in m],[b for _,b in m])
class Clip:
    def __init__(s,i):s.i=i;s.fr=load(S[i][0]);s.m=S[i][5];s.k=-1;s.dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST);s.gx,s.gy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
    def get(s,t):
        p=pmap(s.m,t)*24;p=min(max(p,0),len(s.fr)-1.001);k=int(p);a=p-k;A,B=s.fr[k],s.fr[k+1]
        if a<.04:o=A.copy()
        elif a>.96:o=B.copy()
        else:
            if s.k!=k:
                g=[cv2.resize(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY),(640,360)) for x in(A,B)]
                up=lambda q:cv2.resize(q,(W,H))*2
                s.F=up(s.dis.calc(g[0],g[1],None));s.G=up(s.dis.calc(g[1],g[0],None));s.k=k
            a=float(a)
            x=cv2.remap(A,s.gx-a*s.F[...,0],s.gy-a*s.F[...,1],1,borderMode=cv2.BORDER_REPLICATE)
            y=cv2.remap(B,s.gx-(1-a)*s.G[...,0],s.gy-(1-a)*s.G[...,1],1,borderMode=cv2.BORDER_REPLICATE)
            o=cv2.addWeighted(x,1-a,y,a,0)
        return o
def zoom(x,z,cx=W/2,cy=H/2):
    return cv2.warpAffine(x,np.float32([[z,0,cx-z*cx],[0,z,cy-z*cy]]),(W,H),borderMode=cv2.BORDER_REFLECT)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
sm=lambda a:max(0,min(1,a))**2*(3-2*max(0,min(1,a)))
def blend(a,b,m): # m uint8 mask -> b
    m3=cv2.merge([m,m,m]);return cv2.add(cv2.multiply(a,255-m3,scale=1/255),cv2.multiply(b,m3,scale=1/255))
TR=['flash_g','zoom','iris','zoom','iris','zoom','iris','flash_p','mix']
def trans(a,b,p,k):
    e=sm(p)
    if k=='mix':return cv2.addWeighted(a,1-e,b,e,0)
    if k=='zoom':
        a=zoom(a,1+.7*e*e);b=zoom(b,1.35-.35*e);n=int(26*np.sin(np.pi*p))|1
        return cv2.blur(cv2.addWeighted(a,1-e,b,e,0),(n,n))
    if k=='iris':
        r=np.sqrt((xx-640)**2+(yy-360)**2);R=e*860;m=(np.clip((R-r)/70+.0,0,1)*255).astype(np.uint8)
        o=blend(zoom(a,1+.12*e),zoom(b,1.12-.12*e),m)
        g=(np.exp(-((r-R+35)/30)**2)*130*np.sin(np.pi*p)).astype(np.uint8);return cv2.add(o,cv2.merge([g,g,(g*.7).astype(np.uint8)]))
    col=(150,255,130) if k=='flash_g' else (215,170,255)
    o=zoom(cv2.addWeighted(a,1-e,b,e,0),1+.15*np.sin(np.pi*p));q=np.sin(np.pi*p)**1.5*.45
    return cv2.addWeighted(o,1-q,np.full_like(o,col),q,0)
def over(o,im,x,y,al):
    h,w=im.shape[:2];r=o[y:y+h,x:x+w];m=im[...,3:].astype(np.float32)/255*al
    r[:]=(r*(1-m)+im[...,2::-1]*m).astype(np.uint8)
def cap(t):
    F=f('Poppins-Medium.ttf',33);w=int(F.getlength(t))+52;i=Image.new('RGBA',(w,60));d=ImageDraw.Draw(i)
    d.rounded_rectangle((0,0,w-1,59),16,fill=(8,12,24,165));d.text((26,30),t,font=F,fill='white',anchor='lm');return np.array(i)
def lab(t,c):
    F=f('Poppins-Bold.ttf',44);w=int(F.getlength(t))+62;i=Image.new('RGBA',(w,78));d=ImageDraw.Draw(i)
    d.rounded_rectangle((0,0,w-1,77),14,fill=(8,12,24,185));d.rounded_rectangle((14,16,22,62),4,fill=c+(255,));d.text((38,40),t,font=F,fill='white',anchor='lm');return np.array(i)
def ttl():
    i=Image.new('RGBA',(1100,190));d=ImageDraw.Draw(i)
    for y,t,F,c in((62,'GÖREV: HÜCREDEN ÇIK',f('Poppins-Bold.ttf',74),(255,255,255,255)),(145,'Yapıları tanı, çıkışı bul.',f('Poppins-Medium.ttf',36),(255,205,225,255))):d.text((550,y),t,font=F,fill=c,anchor='mm',stroke_width=4,stroke_fill=(30,8,34,230))
    return np.array(i)
CC=[(at(a)-.05,at(b)+.3,cap(t)) for a,b,t in C];LL=[(at(a),at(b)+.25,lab(t,c)) for a,b,t,c in L];TT=ttl()
cl={}
def get(i):
    if i not in cl:
        for k in[k for k in cl if k<i-1]:del cl[k]
        cl[i]=Clip(i)
    return cl[i]
def frame(n):
    t=n/FPS;i=max(k for k in range(9) if t>=T[k]);u=t-T[i];o=get(i).get(u)
    if i and u<D:o=trans(get(i-1).get(S[i-1][1]+u),o,u/D,TR[i-1])
    fd=lambda a,b:min(1,(t-a)/.2,(b-t)/.2)
    for a,b,im in LL:
        if a<=t<b:q=fd(a,b);over(o,im,48-int(18*(1-q)),44,q)
    if t>T[8]+7.3:o=cv2.convertScaleAbs(o,alpha=1-.45*sm((t-T[8]-7.3)/.5));over(o,TT,90,505,sm((t-T[8]-7.3)/.5))
    for a,b,im in CC:
        if a<=t<b:over(o,im,(W-im.shape[1])//2,626,fd(a,b))
    q=min(1,t/.6,(END-t)/.5)
    return cv2.convertScaleAbs(o,alpha=max(q,0)) if q<1 else o
N=int(END*FPS)
if __name__=='__main__':
    if sys.argv[1]=='s':
        ts=[float(x) for x in sys.argv[2:]];im=[cv2.resize(frame(int(t*FPS)),(640,360)) for t in ts]
        while len(im)%3:im.append(im[0]*0)
        cv2.imwrite('st.jpg',np.vstack([np.hstack(im[j:j+3]) for j in range(0,len(im),3)]))
    else:
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1280x720 -r 24 -i - -c:v libx264 -crf 20 -preset veryfast -maxrate 5M -bufsize 10M -pix_fmt yuv420p -movflags +faststart v_tmp.mp4'.split(),stdin=subprocess.PIPE)
        for n in range(N):p.stdin.write(cv2.cvtColor(frame(n),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close();assert p.wait()==0;import os;os.rename('v_tmp.mp4','v.mp4')
