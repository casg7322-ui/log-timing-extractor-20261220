import glob as g
f,=g.glob('/input/*')
open('/out'+f[3:-2]+'out','w').write(str(sum(map(int,g.re.findall('took=(\d{1,30})ms',open(f).read())))))