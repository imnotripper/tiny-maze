import os;g=os.getenv
I=g('MAKEFUN_INPUT_DIR','/input');O=g('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
t=open(I+'/'+f).read().split();w=open(O+'/'+f[:-2]+'out','w');i=1
for _ in[0]*int(t[0]):
 R,C=map(int,t[i:i+2]);a='#'.join(t[i+2:i+2+R]);i+=2+R;C+=1
 d={a.index('S'):0};q=[*d]
 for p in q:
  for x in p-C,p+C,p-1,p+1:
   if len(a)>x>=0 and a[x]!='#'and x not in d:d[x]=d[p]+1;q+=[x]
 w.write(f"{d.get(a.index('E'),-1)}\n")
