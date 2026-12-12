from bisect import*;import os
f=os.listdir('/input')[0]
o=open('/output/'+f[:-3]+'.out','w')
d=map(int,open('/input/'+f,'rb').read().split());b=bisect_left
for _ in[0]*next(d):
 t=[];a=t.append;l=0
 for x in map(next,[d]*next(d)):
  i=b(t,x)
  if i<l:t[i]=x
  else:a(x);l+=1
 print(l,file=o)