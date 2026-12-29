# hp.sh vol page...: Holmes-Parsons page as text part + apparatus halves
: "${ZS:?set ZS to the scratchpad folder}"; export ZS; S=$ZS; v=$1; shift
for n in $*; do ( pdftoppm -png -singlefile -gray -r 150 -f $n -l $n raw_sources/critical_editions/Holmes_Parsons_$v.pdf $S/hpx$n
python3 - $n <<'P'
import sys
from PIL import Image,ImageOps
import os;S=os.environ["ZS"].rstrip("/")+"/";n=sys.argv[1]
i=Image.open(S+f'hpx{n}.png').convert('L');W,H=i.size
i=i.crop((int(W*.07),int(H*.09),int(W*.95),int(H*.93)));W,H=i.size
i=ImageOps.autocontrast(i,cutoff=2)
a=i.crop((0,int(H*.25),W,int(H*.95)));a.save(S+f'hp{n}.png');print(n,a.size)
P
) & done; wait
