import re,json,collections
q=[re.sub(r'^\d+\.\s+(?=[А-ЯӘҒҚҢӨҰҮҺІ])','',re.sub(r'\s+',' ',l).strip()) for l in open('q/questions.txt',encoding='utf8').read().strip().split('\n')]
R=[];bad=[]
for f in('a1','a2','a3'):
    for l in open(f'q/{f}.txt',encoding='utf8').read().strip().split('\n'):
        p=[x.strip() for x in l.split('|')];m=re.match(r'(\d+) ([a-g])(\?)?$',p[0])
        if not m or len(p)!=7: bad.append((l[:60],len(p)));continue
        n=int(m[1])
        if n!=len(R)+1: bad.append((n,'order'))
        if len({x.lower() for x in p[1:6]})!=5: bad.append((n,'dup'))
        if re.search(r'[a-zA-Z]',''.join(p[1:])): bad.append((n,'latin',re.findall(r'\S*[a-zA-Z]+\S*',' '.join(p[1:]))))
        R.append(dict(q=q[n-1],o=p[1:6],e=p[6],t=m[2],**({'c':1} if m[3] else {})))
for l in open('q/longer.txt',encoding='utf8'):
    n,t=l.strip().split('|');R[int(n)-1]['o'][1]=t
    if len(set(R[int(n)-1]['o']))!=5: bad.append((n,'dup2'))
assert len(R)==360==len(q),(len(R),len(q))
print('bad',[b for b in bad if 'latin' not in b]);print(collections.Counter(r['t'] for r in R),'unsure',sum('c' in r for r in R))
ln=[(len(r['o'][0])-max(map(len,r['o'][1:])),i+1) for i,r in enumerate(R)]
print('correct is longest',sum(d>0 for d,_ in ln),'much longer',[(i,d) for d,i in ln if d>9])
json.dump(R,open('questions.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
import random
G=[(17,160),(92,94),(105,106),(113,114),(103,104),(196,197),(198,199),(178,180),(177,182),(203,205,252,218),(27,28,29),(84,258),(119,120),(93,86),(342,344),(298,300),(138,232),(129,130,132),(268,284),(67,68),(70,71),(223,229,253),(42,337),(166,167),(213,296),(245,246),(141,248),(140,142,299),(95,96),(204,206),(192,194),(35,40),(276,277),(191,327),(136,270),(126,357),(124,125),(212,69),(3,241),(226,44),(48,49),(164,283),(158,155),(131,186,201,303)]
grp={n:i for i,g in enumerate(G) for n in g}
need=dict(a=8,b=11,c=4,d=4,e=9,f=8,g=6);assert sum(need.values())==50
rnd=random.Random(2026);used=set();E=[]
for _ in range(3):
    x=[];seen=set()
    for t,k in need.items():
        l=[i+1 for i,r in enumerate(R) if r['t']==t and i+1 not in used and 'c' not in r];rnd.shuffle(l)
        for n in l:
            if k and grp.get(n,-n) not in seen: x.append(n);seen.add(grp.get(n,-n));k-=1
        assert k==0,t
    used|=set(x);rnd.shuffle(x);E.append([n-1 for n in x])
assert len(set(sum(E,[])))==150
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
p=open('page.html',encoding='utf8').read().replace('__DATA__',J(R)).replace('__EXAMS__',J(E)).replace('__META__','description').replace('__HOT__','start();\n')
open('../index.html','w',encoding='utf8').write(p);print('page',len(p))
