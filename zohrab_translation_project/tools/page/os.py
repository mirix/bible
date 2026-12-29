# os.py <first PDF page> <last>: English translation (right-hand pages) of the Old Syriac Gospels, Burkitt 1904, from the text layer.
# C = Curetonian, S = Sinaitic. For reading only: check doubtful words on the page (tools: pdftoppm).
import sys, subprocess, re
f = 'raw_sources/supplementary/Old_Syriac_Gospels_Burkitt_1904_Vol1.pdf'
for n in range(int(sys.argv[1]) | 1, int(sys.argv[2]) + 1, 2):
    t = subprocess.run(['pdftotext', '-layout', '-f', str(n), '-l', str(n), f, '-'], capture_output=True, text=True).stdout
    print(f'== PDF {n}'); print('\n'.join(re.sub(r'\s{2,}', '  ', l).strip() for l in t.split('\n') if l.strip()))
