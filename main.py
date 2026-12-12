from bisect import*
import os
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split());n=next
for _ in[0]*n(a):
 t=[]
 for _ in[0]*n(a):x=n(a);i=bisect_left(t,x);t[i:i+1]=x,
 print(len(t),file=open('/output/'+f[:-2]+'out','a'))
