# mg.py page... : left strip of odd pages (or any), full page margin, two halves side by side -> pNNNM.png
import sys,subprocess
from PIL import Image
import os;S=os.environ['ZS'].rstrip('/')+'/';D=str(__import__('pathlib').Path(__file__).resolve().parents[2])+'/sources/armenian/scans/Zohrab_1805_OneVolume_2_Psalms_Ezekiel.pdf'
for a in sys.argv[1:]:
    p=int(a);subprocess.run(['pdftoppm','-png','-singlefile','-gray','-r','175','-f',str(p-392),'-l',str(p-392),'-x','0','-y','70','-W','420','-H','1400',D,S+'mg'],check=True)
    i=Image.open(S+'mg.png');o=Image.new('L',(860*1,720*1),128);o.paste(i.crop((0,0,420,715)),(0,0));o.paste(i.crop((0,690,420,1400)),(440,0));o.resize((1290,1080)).save(S+f'p{a}M.png')
