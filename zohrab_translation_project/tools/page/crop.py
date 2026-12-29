# crop.py page...: cuts NNN.png into upper/lower left/right and footnotes
import sys
from PIL import Image
import os;S=os.environ['ZS'].rstrip('/')+'/'
for p in sys.argv[1:]:
    im=Image.open(f'{S}{p}.png').convert('L'); W,H=im.size
    y0,ym,y1=int(H*.035),int(H*.44),int(H*.86)
    for n,(x0,x1,a,b) in {1:(.02,.55,y0,ym+20),2:(.02,.55,ym-20,y1),3:(.45,1,y0,ym+20),4:(.45,1,ym-20,y1)}.items():
        c=im.crop((int(W*x0),a,int(W*x1),b)); c=c.resize((1150,int(c.height*1150/c.width)),3); c.save(f'{S}p{p}_{n}.png')
    c=im.crop((0,int(H*.80),W,H)); c.resize((1650,int(c.height*1650/W)),3).save(f'{S}p{p}_5.png')
