import re,html,markdown
f='posts/2026-12-29_TW_本週六篇.md';t=open(f).read()
t=re.sub(r'^\*\*(Q\d：.*?)\*\*$',r'\1',t,flags=re.M)
t=re.sub(r'^☐ \*\*(.*?)\*\*',r'☐ \1',t,flags=re.M)
open(f,'w').write(t)
t=t.rstrip()+'\n\n'+open('posts/2026-12-30_TW_接續十一篇.md').read().split('---\n',0)[0].split('\n',3)[3].lstrip()
N=[0]
md=lambda s:markdown.markdown(s,extensions=['tables','sane_lists']).replace('<table>','<div class=scroll><table class=stack>').replace('</table>','</table></div>')
e=html.escape
def box(k,c,cls):return f'<div class="box {cls}"><div class=bar><b>{e(k)}</b><button>複製</button></div><pre>{e(c.strip())}</pre></div>'
def post(s):
    out=[];parts=re.split(r'^\*\*([^*\n]+)\*\*$',s,flags=re.M)
    out.append(md(parts[0]))
    for k,c in zip(parts[1::2],parts[2::2]):
        c=c.strip().removesuffix('---').strip()
        m=re.match(r'```\n(.*?)\n```(.*)',c,flags=re.S)
        if m:
            N[0]+=1;im=f'preview/{N[0]:02d}.jpg';out.append(f'<div class=pair><figure><a href="{im}" target=_blank><img src="{im}" loading=lazy alt="{e(k)}的構圖預覽"></a><figcaption>Claude 構圖預覽</figcaption></figure>'+box(k,m[1],'pr')+'</div>'+md(m[2]))
        elif k.endswith('文案') or k in('主文','自己回第一則留言'): out.append(box(k,c,'ca'))
        else: out.append(f'<h3>{e(k)}</h3>'+md(c))
    return ''.join(out)
PV=[1,3,4,6,8,10]+list(range(11,22))
secs=re.split(r'^## ',t,flags=re.M);body='';nav='';tiles='';rest='';PICK={1,3,4,5,8,11,12,13,14,15}
ids={'第二':None,'可借':'learn','這週':'search','圖片':'rules','發文':'table','發布':'check','資料':'sources'}

for s in secs[1:]:
    h,b=s.split('\n',1);b=re.sub(r'\n---\s*$','\n',b)
    if h[0].isdigit():
        n,rest=h.split('｜',1);d,title=re.match(r'(\d+/\d+（.）(?: ?晚上|中午|20:00)?) ?(.*)',rest).groups();i='post-'+n
        tile=f'<a href="#{i}" ><img src="preview/{PV[int(n)-1]:02d}.jpg" alt=""><small>第 {n} 篇　{d}</small><b>{e(title)}</b></a>'
        if int(n) in PICK: tiles+=tile
        else: rest+=tile
        body+=f'<section id={i}><h2>{e(title)}</h2><p class=d>第 {n} 篇，{d}</p>{post(b)}</section>'
    else:
        i=ids[h[:2]] or 'b2-'+str(len(body));nav+=f'<a href="#{i}">{e(h)}</a>';body+=f'<section id={i}><h2>{e(h)}</h2>{md(b)}</section>'
intro=md(secs[0].split('\n',1)[1])
page=f'''<!DOCTYPE html><html lang=zh-Hant><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>社群貼文 17 篇</title><meta name="claude:search" content="十七篇 FB、IG、Threads 貼文草稿，每篇附可複製的文案、英文生圖提示詞和構圖預覽圖，另有競品可借鑑清單與發文總表。社群內容行事曆。"><style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#17110f);--ink:light-dark(#1b1614,#f3ebe7);--soft:light-dark(#f5eeea,#261c19);--ac:light-dark(#7a1f35,#f0a0b2);--ln:light-dark(#ddd0ca,#44352f)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}html{{scroll-padding-top:16px}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.7 "Noto Sans TC",system-ui,sans-serif;overflow-x:clip}}
header,main{{max-width:1000px;margin:auto;padding:28px 16px}}h1{{font-size:36px;line-height:1.15;margin:0}}h2{{font-size:26px;line-height:1.3;margin:0}}h3{{margin:24px 0 6px;font-size:17px}}
.week{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin:20px 0}}.week a{{color:var(--ink);text-decoration:none;display:flex;flex-direction:column;gap:2px;margin-bottom:12px}}.week img{{width:100%;aspect-ratio:4/5;object-fit:cover;object-position:top;border-radius:6px}}.week b{{font-size:16px;line-height:1.35}}.pair{{display:grid;grid-template-columns:minmax(0,360px) minmax(0,1fr);gap:20px;align-items:start;margin:20px 0}}figure{{margin:0}}figure img{{width:100%;display:block;border-radius:8px}}figcaption{{font-size:14px;margin-top:6px}}.pair .box{{margin:0}}small{{font-size:14px}}
nav{{display:flex;flex-wrap:wrap;gap:6px 18px}}a{{color:var(--ac)}}section{{padding:32px 0;border-top:1px solid var(--ln)}}.d{{margin:4px 0;color:var(--ac);font-weight:700}}
.box{{background:var(--soft);border-radius:8px;margin:14px 0;padding:8px 16px 14px}}.bar{{display:flex;justify-content:space-between;align-items:center}}button{{font:inherit;min-height:44px;padding:0 16px;border:1px solid var(--ac);color:var(--ac);background:none;border-radius:6px;cursor:pointer}}button:focus-visible,a:focus-visible{{outline:3px solid var(--ac)}}
pre{{margin:8px 0 0;white-space:pre-wrap;overflow-wrap:anywhere;font:inherit}}.pr pre{{font-size:15px;line-height:1.6}}.scroll{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;font-size:15px}}th,td{{text-align:left;vertical-align:top;padding:8px;border-bottom:1px solid var(--ln);overflow-wrap:anywhere}}th,td:first-child{{white-space:nowrap}}
@media(max-width:700px){{.pair{{grid-template-columns:minmax(0,1fr)}}}}@media(max-width:600px){{.week{{grid-template-columns:repeat(2,minmax(0,1fr))}}h1{{font-size:32px}}.stack thead{{display:none}}.stack tr{{display:grid;padding-block:10px;border-bottom:1px solid var(--ln)}}.stack td{{display:flow-root;border:0;padding:3px 0 3px 5em}}.stack td::before{{content:attr(data-l);float:left;width:4.5em;margin-left:-5em;font-weight:700}}}}
</style></head><body><header><h1>社群貼文 17 篇</h1><p>2026/12/29 – 2027/1/17</p><p>草稿，未發布。日期避開已排好的 12/28、12/31、1/4、1/7。17 篇裡有 3 篇帶到商品。</p><p>預覽圖是 Claude 用程式畫的構圖示意，用來看層次、配色和文字位置。覺得可行，再複製旁邊的 Prompt 去 Gemini 或其他工具生成，正式圖的質感會不同。商品都用官網照片，沒有重畫。</p><h2>入選主題，先生成這 10 篇</h2><div class=week>{tiles}</div><h2>其他 7 篇</h2><div class=week>{rest}</div><nav>{nav}</nav></header><main>{body}</main><script>{{
for(const c of document.querySelectorAll('.stack td'))c.dataset.l=c.closest('table').rows[0].cells[c.cellIndex].textContent;
for(const b of document.querySelectorAll('.box button'))b.onclick=()=>navigator.clipboard.writeText(b.closest('.box').querySelector('pre').textContent).then(()=>{{b.textContent='已複製';setTimeout(()=>b.textContent='複製',1500)}},()=>b.textContent='請手動選取')
}}</script></body></html>'''
import os;os.makedirs('/home/user/repo/posts/web',exist_ok=True)
open('/home/user/repo/posts/web/2026-12-29.html','w').write(page)
