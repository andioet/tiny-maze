from glob import*
f,=glob('/input/*');a=iter(open(f).read().split());o=''
for _ in[0]*int(next(a)):
 R=int(next(a));w=int(next(a))+1;r=[next(a)for _ in[0]*R]
 g='#'*w+'#'.join(r)+'#'*w;e=g.find('E');v=q={g.find('S')};d=0
 while q and e not in q:
  q={p+s for p in q for s in(1,-1,w,-w)if g[p+s]!='#'}-v;v|=q;d+=1
 o+=f'{d*(e in q)or-1}\n'
open('/output/'+f[7:-2]+'out','w').write(o)