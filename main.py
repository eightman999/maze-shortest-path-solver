# Reads every maze from the single /input/*.in file.
# Runs a breadth-first search over the flattened grid string from S to E.
# The search is deterministic and uses a fixed neighbour order: up, down, left, right in flattened-index terms.
# Writes the shortest step counts (or -1 if unreachable) to the matching /output file.
import glob
f=glob.glob('/input/*.in')[0]
L=open(f).read().split('\n')
o=[]
i=1
for _ in range(int(L[0])):
 R,C=map(int,L[i].split());i+=1
 g=''.join(L[i:i+R]);i+=R
 s=g.index('S');e=g.index('E')
 d={s:0};q=[s]
 while q:
  p=q.pop(0)
  for n in(p-C,p+C,p-1,p+1):
   if 0<=n<len(g) and g[n]!='#' and n not in d and abs(n%C-p%C)+abs(n//C-p//C)==1:d[n]=d[p]+1;q.append(n)
 o+=str(d.get(e,-1)),
open(f.replace('input','output')[:-2]+'out','w').write('\n'.join(o))
