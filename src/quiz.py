# 성령 퀴즈: 200번 이상 글에 빈칸(qz) 정보를 넣는다. 실행: python3 quiz.py (items.json 갱신)
import json,re,math,collections
from kiwipiepy import Kiwi
items=json.load(open('items.json',encoding='utf-8'))
kiwi=Kiwi()
STOP=set('하나님 성령 선생 말씀 사연 성령님 너희 우리 사람 안녕 평강 소리 오늘 생각 예수 예수님 성자 하나 마음 그것 이것 거기 여기 모두 자기 때문 누구 무엇 다음 동안 지금 가지 정도 처음 2026 년도 자들 이야기 그때 이제 하루 그대로 그거 이거 저거 얼마 만큼 이상 때문'.split())
def toks(t):
    out=[]
    for p in re.split(r'\n\s*\n',t):
        for l in [l.strip() for l in p.split('\n') if l.strip()]:
            out+=l.split()
    return out
def clean_hit(t,w):
    ms=[m for m in kiwi.tokenize(re.sub(r'^[‘“"\'(]+','',t)) if m.tag not in('SF','SP','SS','SSO','SSC','SW')]
    if not ms or ms[0].form!=w or not ms[0].tag.startswith('NN'): return False
    return len(ms)==1 or not ms[1].tag.startswith(('NN','XSN','XR'))
def nouns(s): return [t.form for t in kiwi.tokenize(s) if t.tag in('NNG','NNP') and len(t.form)>=2 and t.form not in STOP]
docs={it['n']:nouns('\n'.join(it['t'].split('\n')[1:])) for it in items if it.get('t')}
df=collections.Counter(w for ts in docs.values() for w in set(ts)); N=len(docs)
ref=len(toks(next(i for i in items if i['n']==246)['t'])[1:])
for it in items:
    it.pop('qz',None)
    if it['n']<200 or not it.get('t'): continue
    tk=toks(it['t']); body=len(tk)  # 0..: 제목 토큰은 건너뜀
    title_len=len(it['t'].split('\n')[0].split())
    want=min(20,max(4,round(7*(body-title_len)/ref)))
    tf=collections.Counter(docs[it['n']])
    sc={w:c*math.log(N/df[w]) for w,c in tf.items()}
    for k in it.get('k',[]):
        if k in sc: sc[k]+=100
    cand=[w for w,_ in sorted(sc.items(),key=lambda x:-x[1])]
    picked=[];used=set()
    for w in cand:
        if len(picked)>=want: break
        if any(w in p or p in w for p,_ in picked): continue
        # 그 단어로 시작하는 토큰(앞 따옴표 허용) 중, 이미 고른 자리와 먼 곳
        occ=[i for i,t in enumerate(tk) if i>=title_len and re.match(r'^[‘“"\'(]*'+re.escape(w),t) and clean_hit(t,w)]
        if not occ: continue
        i=occ[len(occ)//2] if len(occ)>2 else occ[0]
        if any(abs(i-j)<3 for _,j in picked): 
            alt=[o for o in occ if all(abs(o-j)>=3 for _,j in picked)]
            if not alt: continue
            i=alt[0]
        picked.append((w,i))
    it['qz']=sorted([[i,w] for w,i in picked])
json.dump(items,open('items.json','w',encoding='utf-8'),ensure_ascii=False)
for it in items:
    if it['n'] in (200,210,246,247,248): print(it['n'],len(it.get('qz',[])),[w for _,w in it.get('qz',[])])
