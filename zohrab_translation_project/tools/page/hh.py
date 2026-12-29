# headers of HP4 pages: hh.py n1 n2 ...
import sys,subprocess
from PIL import Image
import os;S=os.environ['ZS'].rstrip('/')+'/';P=str(__import__('pathlib').Path(__file__).resolve().parents[2])+'/raw_sources/critical_editions/Holmes_Parsons_4.pdf'
ps=[subprocess.Popen(['pdftoppm','-png','-singlefile','-gray','-r','70','-f',n,'-l',n,P,S+'hq'+n]) for n in sys.argv[1:]]
[p.wait() for p in ps]
ims=[Image.open(S+f'hq{n}.png').convert('L') for n in sys.argv[1:]]
ims=[i.crop((0,0,i.width,int(i.height*.22))) for i in ims]
w=max(i.width for i in ims);h=max(i.height for i in ims)
o=Image.new('L',(w*2,h*((len(ims)+1)//2)),255)
for k,i in enumerate(ims): o.paste(i,((k%2)*w,(k//2)*h))
o.save(S+'hq.png');print(o.size)
