O="$1"   # output folder, e.g. output_translation/OT_31_Hosea
H='## Textual & Philological Apparatus'
T="$2"   # book name
W(){ n=$1; { printf '# %s %s\n\n## Translation\n\n' "$T" $n; cat; } | python3 -c "
import sys,re
t=sys.stdin.read().replace('@H',sys.argv[1]);n=int(sys.argv[3])
t=re.sub(r'(?m)^@(\d+) ',lambda m:f'**{n}:{m[1]}** ',t)
t=re.sub(r'(?m)^- @([\d–, ]+?)( \([^)]*\))?:? ',lambda m:f'- **{n}:{m[1]}**{m[2] or \"\"} ',t)
open(sys.argv[2],'w').write(t)" "$H" $O/Chapter_$(printf %02d $n).md $n; }
