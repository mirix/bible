# headers of Holmes-Parsons pages: hh.py vol n1 n2 ...
import sys,subprocess
from PIL import Image
import os;S=os.environ['ZS'].rstrip('/')+'/';sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from books import part
v,N=sys.argv[1],sys.argv[2:];F={n:part('Holmes_Parsons_'+v,int(n)) for n in N}
ps=[subprocess.Popen(['pdftoppm','-png','-singlefile','-gray','-r','70','-f',str(F[n][1]),'-l',str(F[n][1]),F[n][0],S+'hq'+n]) for n in N]
[p.wait() for p in ps]
ims=[Image.open(S+f'hq{n}.png').convert('L') for n in N]
ims=[i.crop((0,0,i.width,int(i.height*.22))) for i in ims]
w=max(i.width for i in ims);h=max(i.height for i in ims)
o=Image.new('L',(w*2,h*((len(ims)+1)//2)),255)
for k,i in enumerate(ims): o.paste(i,((k%2)*w,(k//2)*h))
o.save(S+'hq.png');print(o.size)
