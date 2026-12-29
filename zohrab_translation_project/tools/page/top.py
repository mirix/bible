# top.py pages: top strip of both columns stacked -> pNNNT.png
import sys
from PIL import Image
import os;S=os.environ['ZS'].rstrip('/')+'/'
for p in sys.argv[1:]:
    im=Image.open(f'{S}{p}.png').convert('L');W,H=im.size
    c=im.crop((0,0,W,int(H*.12)));c.resize((1800,int(c.height*1800/c.width)),3).save(f'{S}p{p}T.png')
