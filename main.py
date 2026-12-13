from glob import*;f,=glob('/input/*');t=open(f).read().split()[1:];w=open('/output/'+f[7:-2]+'out','w')
while t:
 R,C=map(int,t[:2]);C+=1;g='#'*C+'#'.join(t[2:2+R])+'#'*C;t=t[2+R:];s,e=map(g.find,'SE');s={s};v=s;d=0
 while s and{e}-s:s={p+o for p in s for o in(1,-1,C,-C)if g[p+o]>'#'}-v;v|=s;d+=1
 print(d*any(s)or-1,file=w)