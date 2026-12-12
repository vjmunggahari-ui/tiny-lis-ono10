from bisect import*;import os
f=os.listdir('/input')[0]
o=open('/output/'+f[:-3]+'.out','w')
d=map(int,open('/input/'+f,'rb').read().split());b=bisect_left
for _ in[0]*next(d):
 t=[]
 for x in map(next,[d]*next(d)):t[(i:=b(t,x)):i+1]=x,
 print(len(t),file=o)