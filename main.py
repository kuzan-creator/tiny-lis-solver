import os,bisect
i=os.listdir('/input')[0]
a=map(int,open('/input/'+i).read().split())
w=open('/output/'+i[:-2]+'out','w')
for _ in range(next(a)):
 d=[]
 for _ in range(next(a)):v=next(a);j=bisect.bisect_left(d,v);d[j:j+1]=v,
 print(len(d),file=w)