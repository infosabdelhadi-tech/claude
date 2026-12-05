import re
t=open('/tmp/claude-0/s/151164832870/scratchpad/t.txt',encoding='utf8').read().split('\f')
heads=[(int(re.search(r'LETTRE\s*#(\d+)',p,re.I).group(1)),i+1) for i,p in enumerate(t) if re.search(r'LETTRE\s*#(\d+)',p,re.I)]
bad=[]
ends={12,36,52,62,80}
for a,b in zip(heads,heads[1:]):
    g=b[1]-a[1]
    if g!=2 and a[0] not in ends: bad.append(a[0])
last=heads[-1]
print('bad',bad, 'misplaced',[h for h in heads if h[1]%2])
import json,os
T=json.load(open('tier.json')) if os.path.exists('tier.json') else {}
for n in bad: T[str(n)]=T.get(str(n),0)+1
json.dump(T,open('tier.json','w'))
