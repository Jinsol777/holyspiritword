import json,sys
items=json.load(open('items.json',encoding='utf-8'))
import hashlib,os
for it in items:
    f=f'../audio/{it["n"]}.mp3'
    if it.get('au') and os.path.exists(f): it['av']=hashlib.md5(open(f,'rb').read()).hexdigest()[:6]
html=open('template.html',encoding='utf-8').read().replace('__DATA__',json.dumps(items,ensure_ascii=False).replace('<','\\u003c'))
if len(sys.argv)>2 and sys.argv[2]=='gate':
    pw=open('gate_hash.txt').read().strip()
    g='''<div id="gate" style="position:fixed;inset:0;z-index:50;background:var(--bg);display:flex;align-items:center;justify-content:center;padding:24px">
<form id="gf" style="width:100%;max-width:340px;text-align:center"><h1 style="font-size:22px;margin:0 0 6px">2026 성령 사연 모음</h1>
<p style="color:var(--muted);margin:0 0 18px">비밀번호를 입력해 주세요</p>
<input id="gp" type="password" inputmode="numeric" autocomplete="off" style="width:100%;font-size:22px;letter-spacing:6px;text-align:center;padding:12px;border:1px solid var(--line);border-radius:12px;background:var(--card);color:var(--ink)">
<button style="margin-top:12px;width:100%;padding:13px;border:0;border-radius:12px;background:var(--acc);color:#fff;font-size:17px">들어가기</button>
<p id="ge" style="color:var(--done);min-height:1.4em;margin:10px 0 0"></p></form></div>
<script>{const H="'''+pw+'''";const h=s=>{let x=5381;for(const c of s)x=((x*33)^c.charCodeAt(0))>>>0;return String(x)};
const g=document.getElementById('gate');let ok=false;try{const v=JSON.parse(localStorage.getItem('sl_ok2')||'null');ok=!!v&&v.h===H&&Date.now()-v.t<86400000}catch(e){}
if(ok)g.remove();else{document.getElementById('gf').onsubmit=e=>{e.preventDefault();const v=document.getElementById('gp').value.trim();
if(h(v)===H){try{localStorage.setItem('sl_ok2',JSON.stringify({h:H,t:Date.now()}))}catch(e){}g.remove()}else{document.getElementById('ge').textContent='비밀번호가 맞지 않아요.'}}}}</script>'''
    og='<meta property="og:title" content="읽으면 따라오는 성령 사연 2026">\n<meta property="og:description" content="말씀을 소리 내어 읽으면, 읽은 곳까지 색이 따라와요">\n<meta property="og:image" content="https://jinsol777.github.io/holyspiritword/img/153.jpg">\n<meta property="og:type" content="website">\n'
    html=html.replace('<title>',og+'<title>',1)
    html=html.replace('<!--GATE-->',g).replace('<meta name="viewport"','<meta name="robots" content="noindex,nofollow">\n<meta name="viewport"',1)
else:
    html=html.replace('<!--GATE-->','')
bid=hashlib.md5(html.encode()).hexdigest()[:8]
html=html.replace('__BUILD__',bid)
open(sys.argv[1],'w',encoding='utf-8').write(html)
if True:
    json.dump({'b':bid,'av':{it['n']:it['av'] for it in items if it.get('av')}},open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),'v.json'),'w'))
