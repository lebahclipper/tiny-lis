from glob import*;from bisect import*
p,*_=glob('/input/*');a=map(int,open(p).read().split());n=next;o=''
for _ in[0]*n(a):
 t=[]
 for _ in[0]*n(a):
  j=bisect_left(t,x:=n(a));t[j:j+1]=x,
 o+=f'{len(t)}\n'
open('/output/'+p[7:-3]+'.out','w').write(o)