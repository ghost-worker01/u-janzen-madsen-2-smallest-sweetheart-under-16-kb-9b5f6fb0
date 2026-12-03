import json,os,re
os.umask(0o22)
w=re.compile(r'[^\W_]+').findall
n=lambda s:[x for x in w(s)if x[0].isupper()and x!='I']
M='happy yay sad hug tired nap anxious calm angry vent excited hype lonely alone bored game'.split()
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=sorted(x for x in os.listdir(I)if x.endswith('.in'))[0]
c=json.loads(open(I+'/'+f,'rb').read());o=O+'/'+f[:-3]+'.out'
g=c['message'];h=c['history']
m=M[M.index(c['mood'])+1]
v={x.lower()for x in w(g)if len(x)>2}
u=[t[6:]for t in h if t.startswith('user: ')and any(x.lower()in v for x in w(t[6:])if len(x)>2)]
r=c['name']+', '+m+'!'
q=list(dict.fromkeys(x for t in u for x in n(t)))
if q:r+=' '+' '.join(q)
L=[t[11:]for t in h if t.startswith('companion: ')]
i=0
while L and w(r.lower())==w(L[-1].lower())and i<3:r+=(' again',' once more',' right now')[i];i+=1
a=(json.dumps({'reply':r,'remember':list(dict.fromkeys(n(g)))})+'\n').encode()
os.makedirs(O,exist_ok=True);open(o,'wb').write(a)
