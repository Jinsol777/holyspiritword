import json,re,sys
raw=open('data.txt',encoding='utf-8').read()
items=[]
for blk in raw.split('@@@')[1:]:
    head,body=blk.split('\n',1)
    m=re.match(r'N=(\d+)\|D=(.+)',head.strip())
    items.append({'n':int(m.group(1)),'d':m.group(2).strip(),'t':body.strip()})
items+= [{'n':156,'d':'September 2','t':open('p156.txt',encoding='utf-8').read()},{'n':171,'d':'September 24','t':open('p171.txt',encoding='utf-8').read()}]
kw=json.load(open('keywords.json',encoding='utf-8'))
for it in items: it['k']=kw.get(str(it['n']),[])
html=open('template.html',encoding='utf-8').read().replace('__DATA__',json.dumps(items,ensure_ascii=False).replace('<','\\u003c'))
open(sys.argv[1],'w',encoding='utf-8').write(html)
