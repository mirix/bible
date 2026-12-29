import sys
from PIL import Image
import os;S=os.environ['ZS'].rstrip('/')+'/'
ims=[]
for a in sys.argv[1:]:
    f,x0,y0,x1,y1=a.split(',');i=Image.open(S+f+'.png').convert('L').crop((int(x0),int(y0),int(x1),int(y1)));ims.append(i.resize((i.width*2,i.height*2)))
o=Image.new('L',(max(i.width for i in ims),sum(i.height+12 for i in ims)),128);y=0
for i in ims:o.paste(i,(0,y));y+=i.height+12
o.save(S+'z1.png')
