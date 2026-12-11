from bisect import*
import glob
i=glob.glob('/input/*')[0]
a=map(int,open(i).read().split())
f=open('/output/'+i[7:-3]+'.out','w')
for _ in[0]*next(a):
 d=[]
 for _ in[0]*next(a):
  j=bisect_left(d,x:=next(a));d[j:j+1]=x,
 print(len(d),file=f)
