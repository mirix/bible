# left column of odd pages, full from the edge, in 2 parts
import sys
from PIL import Image
import os;S=os.environ['ZS'].rstrip('/')+'/'
for p in sys.argv[1:]:
    im=Image.open(f'{S}{p}.png').convert('L');W,H=im.size
    for n,(a,b) in {'a':(.03,.47),'b':(.45,.90)}.items():
        c=im.crop((0,int(H*a),int(W*.47),int(H*b)));c.resize((1150,int(c.height*1150/c.width)),3).save(f"{S}p{p}L{n}.png")
