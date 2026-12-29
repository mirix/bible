# zg.py <book> <chapter> [all]: Goettingen variants (CATSS) for a chapter of the Twelve, one entry per line.
# Without "all": only entries that cite Arm, the Hebrew (MT), the Lucianic group (L) or an asterisk/obelus.
import sys,re,html
from pathlib import Path
D=Path(__file__).resolve().parents[2]/'raw_sources/critical_editions/CATSS_lxxvar/4Prophets/MinorProphets'
F=dict(Hosea='01Hosea.html',Joel='02Joel-beta.htm',Amos='03Amos.html',Obadiah='04Obadiah.html',Jonah='05Jonah.html',Micah='06Micah.html',Nahum='07Nahum.html',Habakkuk='08Habakkuk.html',Zephaniah='09Zephaniah.html',Haggai='10Haggai.html',Zechariah='11Zechariah.html',Malachi='12Malachi.html')
B=dict(zip('abgdezhqiklmncoprstufxyw','αβγδεζηθικλμνξοπρστυφχψω'))
def beta(m):
    s=re.sub(r'[*()/\\=|+]','',html.unescape(re.sub('<[^>]*>','',m[1]))).lower()
    s=''.join(B.get(c,c) for c in s)
    return re.sub('σ\\b','ς',s)
def load(b):
    raw=(D/F[b]).read_bytes()
    try:t=raw.decode('utf-8')
    except UnicodeDecodeError:t=raw.decode('cp1252',errors='replace')
    t=re.sub(r'&lt;(/?(?:gk|lt|it|sy|s|sp|stxt|smg|sc)?)&gt;',r'<\1>',t)
    if 'beta' in F[b]:
        t=re.sub(r'(?s)<gk>(.*?)</(?:gk)?>',beta,t)
        t=re.sub(r'(?s)&lt;1(.*?)&gt;1',beta,t)
        t=re.sub(r'(?s)&lt;2(.*?)&gt;2',r'\1',t)
    t=re.sub(r'(?s)<(style|script).*?</\1>','',t)
    t=re.sub(r'(?i)<br\s*/?>|</p>|</pre>|</div>','\n\n',t)
    return html.unescape(re.sub(r'<[^>]*>','',t)).replace('\xa0',' ').replace('\r','')
def joel(c):  # apparatus only: '##c' opens a chapter, '#v' a verse, '@' ends an entry
    t=' '.join(load('Joel').split())
    p=re.split(r'##(\d+)',t)
    for i in range(1,len(p),2):
        if p[i]==c: print(re.sub(r'\s*@\s*','\n  ',re.sub(r'\s#(\d+)',r'\n## '+c+r':\1',p[i+1])))
def main(b,c,every):
    v=None
    for p in re.split(r'\n\s*\n',load(b)):
        p=' '.join(p.split())
        if not p: continue
        m=re.match(r'[~#]+\s*(?:x(\d+)y(\d+)|(\d+)[.:](\d+)|()y(\d+))(.*)',p)
        if m:
            v=(m[1] or m[3] or '1',m[2] or m[4] or m[6]); lem=''
            if v[0]==c: print(f'\n## {v[0]}:{v[1]}{m[7]}',end='')
            continue
        if not v or v[0]!=c: continue
        var=re.match(r'^[^\w\s\[(.,]*\s*[:+]',p)
        if not var:
            lem=p; shown=False
            if ']' not in p: print('',p,end=''); continue
        hit=every or re.search(r'Arm|MT|※|÷|\bL\b|L\'|rel\.',p)
        if var:
            if hit:
                if not shown: print('\n  <',lem.split(']')[0],'>',end='')
                shown=True; print(' ||',p,end='')
        elif hit: print('\n ',p,end=''); shown=True
        else: print('',p.split(']')[0],end='')
    print()
joel(sys.argv[2]) if sys.argv[1]=='Joel' else main(sys.argv[1],sys.argv[2],len(sys.argv)>3)
