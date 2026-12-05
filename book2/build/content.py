import re,glob
TITLE="Sur le rebord du ciel, je t'écris"
SUB="80 lettres d'un chat à celui qui l'a aimé"
AUTHOR="Ysaline Corbier"
PARTS=[
 ("Première partie","Ce que je n'ai jamais dit",1,16,"Un chat dit tout, mais jamais comme on l'attend."),
 ("Deuxième partie","Les saisons de nous deux",17,32,"Les jours ordinaires sont les plus grands."),
 ("Troisième partie","Le seuil",33,48,"Ralentir, c'est une autre façon d'être ensemble."),
 ("Quatrième partie","De l'autre côté de la fenêtre",49,64,"Là-haut, j'aime à croire que les fenêtres restent ouvertes."),
 ("Cinquième partie","Continue",65,80,"Je t'écris encore. Toi, vis."),
]
def typo(s):
    s=s.replace("'", "’")
    s=re.sub(r'«\s*','« ',s); s=re.sub(r'\s*»',' »',s)
    s=re.sub(r'\s+([;?!])',' \\1',s); s=re.sub(r'\s+:',' :',s)
    return s
def load():
    L={}
    for f in sorted(glob.glob('../src/part*.txt')):
        for blk in re.split(r'(?m)^=== ',open(f,encoding='utf8').read())[1:]:
            head,body=blk.split('\n',1)
            n,title=[x.strip() for x in head.split('|',1)]
            left,right=body.split('\n---\n')
            def paras(t): return [typo(p.strip().replace('\n',' ')) for p in t.strip().split('\n\n') if p.strip()]
            lp=paras(left)
            rt=right.strip().split('\n')
            close=None
            if rt[-1].startswith('> '): close=typo(rt[-1][2:]); rt=rt[:-1]
            rp=paras('\n'.join(rt))
            L[int(n)]=dict(n=int(n),title=typo(title),left=lp,right=rp,close=close)
    for blk in re.split(r'(?m)^=(\d+)\n',open('../src/ext.txt',encoding='utf8').read())[1:] and []: pass
    parts=re.split(r'(?m)^=(\d+)( end)?\n',open('../src/ext.txt',encoding='utf8').read())
    for i in range(1,len(parts),3):
        n=int(parts[i]); ps=[typo(p.strip()) for p in parts[i+2].strip().split('\n\n') if p.strip()]
        if parts[i+1]:
            allp=L[n]['left']+L[n]['right']; L[n]['left']=allp[:-1]+ps; L[n]['right']=allp[-1:]
        else: L[n]['left']=L[n]['left']+ps
    return L
