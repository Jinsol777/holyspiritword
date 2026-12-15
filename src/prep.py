import json,re,math,collections # IMGS
from kiwipiepy import Kiwi
a=json.load(open('all.json'))
def clean(t):
    t=t.replace('\r','')
    i=t.find('2026');  t=t[i:] if i>=0 else t
    t=re.sub(r'(\n\s*\d+\s*)*\n\s*\d{1,2}:\d{2}\s*[AP]M\s*$','',t.rstrip())
    t=re.sub(r'\n\s*(edited|수정됨)\s*$','',t)
    return t.strip()
items=[]
for x in a:
    d=x['d'] if x['d']!='Today' else 'December 15'
    if x['n'] in (147,156,171,183,184,206,210): t=open(f"p{x['n']}.txt").read()
    elif x['pdf']: items.append({'n':x['n'],'d':d,'t':'','pdf':True}); continue
    else: t=clean(x['t'])
    items.append({'n':x['n'],'d':d,'t':t})
RENUM={122:112}
for i in items:
    if i['n'] in RENUM and i['t'].startswith(f"2026년 성령 사연 {i['n']}"):
        old=i['n']; i['n']=RENUM[old]
        i['t']=i['t'].replace(f"2026년 성령 사연 {old}",f"2026년 성령 사연 {i['n']}",1)+f"\n\n※ 원래 글에는 {old}번으로 잘못 적혀 올라왔어요"
import os
have={i['n'] for i in items}
for n,d in json.load(open('extra/dates.json')).items():
    if int(n) not in have: items.append({'n':int(n),'d':d,'t':open(f'extra/{n}.txt').read().strip()})
items.sort(key=lambda i:i['n'])
kiwi=Kiwi()
STOP=set('하나님 성령 선생 말씀 사연 성령님 너희 나 우리 자 것 때 사람 안녕 평강 일 수 년 말 소리 오늘 생각 예수 예수님 성자 하나 마음 그것 이것 거기 여기 모두 자기 위 날 번 중 뜻 섭리사 시대 역사 세상 행 내 네 저 등 속 앞 뒤 곳 때문 이 그 저것 누구 무엇 다음 동안 지금 가지 정도 처음 2026 년도'.split())
docs={}
for it in items:
    if not it['t']: continue
    body='\n'.join(it['t'].split('\n')[1:])
    toks=[t.form for t in kiwi.tokenize(body) if t.tag in('NNG','NNP') and len(t.form)>=2 and t.form not in STOP]
    docs[it['n']]=toks
df=collections.Counter(w for ts in docs.values() for w in set(ts))
N=len(docs)
man=json.load(open('keywords.json'))
for it in items:
    k=man.get(str(it['n']))
    if not k and it['n'] in docs:
        ts=docs[it['n']]
        m=re.search(r'<([^<>\n]{2,20})>',it['t'])
        tf=collections.Counter(ts)
        sc={w:c*math.log(N/(df[w])) for w,c in tf.items() if df[w]>=2 and (c>=2 or len(ts)<60)} or {w:c for w,c in tf.items()}
        k=[w for w,_ in sorted(sc.items(),key=lambda x:-x[1])[:3]]
        if m: k=[m.group(1).strip()]+[w for w in k if w not in m.group(1)][:2]
    it['k']=k or []
import os
import glob
marks=json.load(open('extra/marks.json'))
for it in items:
    fs=sorted(glob.glob(f"site/img/{it['n']}.jpg"))+sorted(glob.glob(f"site/img/{it['n']}-*.jpg"))
    if fs: it['imgs']=[f[5:] for f in fs]
    if str(it['n']) in marks: it['mark']=marks[str(it['n'])]
json.dump(items,open('items.json','w'),ensure_ascii=False)
for it in items[:12]+items[100:106]: print(it['n'],it['d'],it['k'],'|',it['t'][:30].replace('\n',' '))
