import re,sys,json
MON=['January','February','March','April','May','June','July','August','September','October','November','December']
d=json.load(open('extra/dates.json'))
for f in sys.argv[1:]:
    raw=open(f,encoding='utf-8').read().replace('\r','')
    lines=raw.split('\n')
    out=[];date=None;blog='\u200b' in raw
    for l in lines:
        s=l.strip()
        if s.startswith('[출처]'): continue
        m=re.fullmatch(r'(2026)(\d\d)(\d\d)',s)
        if m: date=f"{MON[int(m.group(2))-1]} {int(m.group(3))}"; continue
        if s=='': 
            if not blog: out.append('')
            continue
        if s.replace('​','')=='' : out.append(''); continue
        out.append(s)
    t='\n'.join(out); t=re.sub(r'\n{3,}','\n\n',t).strip()
    n=int(re.search(r'성령\s*(?:사연|말씀)\s*(\d+)',t).group(1))
    open(f'extra/{n}.txt','w',encoding='utf-8').write(t+'\n')
    if date: d[str(n)]=date
    print(n,date,repr(t[:60]))
json.dump(d,open('extra/dates.json','w'))
