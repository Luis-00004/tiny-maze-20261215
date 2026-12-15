import os
n, = os.listdir('/input')
file=open('/input/'+n)
next(file)
o=open('/output/'+n[:-2]+'out','w')
for line in file:
  r, c=map(int, line.split());c+=1;g=''.join(next(file) for row in range(r))+c*'#';e=g.find('E');f=s={g.find('S')};d=0
  while e not in f and f:d+=1;f={i+j for j in (c, -1, 1, -c) for i in f if g[i+j]>'#'}-s;s|=f
  print(d if e in f else -1, file=o)