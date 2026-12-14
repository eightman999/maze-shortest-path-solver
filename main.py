from collections import deque
from glob import glob
f=glob('/input/*.in')[0]
t=open(f).read().split()
i=1;o=[]
for _ in range(int(t[0])):
 R,C=int(t[i]),int(t[i+1]);i+=2
 g=''.join(t[i:i+R]);i+=R
 s=g.index('S');D={s:0};q=deque([s])
 while q:
  p=q.popleft()
  for n in p-C,p+C,p-1,p+1:
   if 0<=n<len(g) and g[n]!='#' and n not in D and abs(n%C-p%C)+abs(n//C-p//C)==1:
    D[n]=D[p]+1;q+=[n]
 o+=str(D.get(g.index('E'),-1)),
open(f.replace('input','output')[:-3]+'.out','w').write('\n'.join(o))
