"""Build the independent Lord's Day 34 site from local, source-verified texts."""
from pathlib import Path
import json,re,html,subprocess,sys
from bs4 import BeautifulSoup as B
ROOT=Path(__file__).resolve().parent;DIST=ROOT/'dist';DIST.mkdir(exist_ok=True)
SLUG='lord-day34-belong-to-god-20261205-v1-GTser';ORG='08-Ser-GT-Je-Personal-20261003'
REPO=f'https://github.com/{ORG}/{SLUG}';PAGES=f'https://{ORG.lower()}.github.io/{SLUG}/';SURGE=f'https://{SLUG.lower()}.surge.sh/'
TITLE='救赎我们的神要我们单单属于祂'
if '--verify-live' in sys.argv:subprocess.run([sys.executable,str(ROOT/'qa/verify_sources.py')],check=True)
sources=json.loads((DIST/'source-verification.json').read_text(encoding='utf-8'))
assert sources['all_match'] and len(sources['checks'])==232,'Source verification must pass before building.'
docs={d['key']:d for d in json.loads((ROOT/'confessions.json').read_text(encoding='utf-8'))['documents']}
learning=json.loads((ROOT/'learning.json').read_text(encoding='utf-8'))
scripture=json.loads((ROOT/'scripture.json').read_text(encoding='utf-8'))
def esc(s):return html.escape(s,quote=True)
def quote(s):return f'<div class="source-quote"><a class="source-label" href="{s["source"]}" target="_blank" rel="noopener">CCI原文 ↗</a><div class="original">{s["html"]}</div></div>'
def dort(tail):return next(s for s in docs['dort']['sections'] if s['source'].endswith(tail))
def head(title):return f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light dark"><meta name="description" content="海德堡要理问答主日34：{TITLE}。出埃及记32章、第一诫、偶像与中保、完整讲章、24组讨论、CCI认信全文与互动背诵。"><title>{esc(title)} · GTser</title><link rel="icon" href="assets/mark.svg" type="image/svg+xml"><link rel="stylesheet" href="style.css"><link rel="stylesheet" href="lesson.css"><script src="study-data.js" defer></script><script src="app.js" defer></script></head><body><a class="skip" href="#main">跳到正文</a><div id="progress" aria-hidden="true"></div>'''
def toolbar(back=False):return f'''<header class="topbar"><a class="brand" href="index.html"><img src="assets/mark.svg" width="30" height="30" alt=""> GTser <span>· 主日34</span></a><div class="tools">{'<a href="index.html#creeds">← 返回讲章</a>' if back else '<button id="toc-toggle" aria-controls="toc" aria-expanded="false">☰ 目录</button>'}<button id="theme" aria-label="切换深浅主题">◐ <span>夜读</span></button><button id="font-size" aria-label="切换正文字号">A＋</button><button id="print">打印</button></div></header>'''
def footer():return f'''<footer><b>GTser · 主日34</b><p>2026.12.05 / v1.0.0 · 原创讲章与教学图示</p><a href="{REPO}">源码与版本</a> · <a href="index.html#sources">来源与核验</a><p>造：心造偶像。夺：偶像夺荣耀。归：中保领归回。</p></footer><a class="to-top" href="#main" aria-label="回到顶部">↑</a></body></html>'''
body=(ROOT/'content.html').read_text(encoding='utf-8')
replacements={
 'SCRIPTURE':'<article class="scripture"><h3>'+scripture['title']+'</h3>'+''.join(f'<p><sup>{v["number"]}</sup> {esc(v["text"])}</p>' for v in scripture['verses'])+'</article>',
 'SCRIPTURE_URL':scripture['source'],
 'HEIDELBERG34':''.join(quote(s) for s in docs['heidelberg']['sections'] if s.get('lord_day')==34),
 'BELGIC26':quote(docs['belgic']['sections'][25]),
 'DORTREGEN':quote(dort('/section3-4/11')),
 'DORTRETURN':quote(dort('/section5/7')),
 'DISCUSSIONS':''.join(f'<article class="question"><span>{esc(q["category"])}</span><h3>{esc(q["question"])}</h3><details class="answer" open><summary>答案与分析 · 可收起</summary><p>{esc(q["answer"])}</p><p class="note">{esc(q["analysis"])}</p></details></article>' for q in learning['discussions']),
 'PAGES':PAGES,'SURGE':SURGE,'REPO':REPO}
for key,value in replacements.items():body=body.replace('{{'+key+'}}',value)
assert '{{' not in body
soup=B(body,'html.parser');toc=''
for s in soup.select('section[data-title]'):
 toc+=f'<a href="#{s["id"]}">{esc(s["data-title"])}</a>'
 if s['id']=='sermon':toc+=''.join(f'<a class="toc-sub" href="#{h["id"]}">{esc(h.get_text())}</a>' for h in s.select('h3[id]'))
hero='''<div class="hero"><div class="hero-copy"><span class="eyebrow">海德堡要理问答 · 主日34</span><h1>救赎在先，<br>单单归祂。</h1><p>救赎我们的神<br>要我们单单属于祂</p><div class="hero-meta"><span>出埃及记32:1–35</span><span>问92–95</span><span>2026.12.05 · V1</span></div><a class="button" href="#sermon">阅读三点讲章 ↓</a><a class="text-button" href="#orientation">先看全篇脉络 →</a></div><figure class="hero-art"><img src="assets/mountain.svg" width="760" height="600" alt="原创旷野意象插图：山岭、旅程、营地与破碎的环，象征离开偶像、重新归属；不描绘神或基督形像"><figcaption>不安的心 · 被夺的荣耀 · 领归回的中保</figcaption></figure></div>'''
(DIST/'index.html').write_text(head(TITLE)+toolbar()+f'<aside id="toc" aria-label="章节目录"><div class="toc-head"><b>阅读目录</b><button id="toc-close" aria-label="关闭目录">×</button></div>{toc}<a href="library.html">▤ 六份认信原典库</a><a href="#main">↑ 返回顶部</a><small>14章 · 三点讲章 · 24组讨论 · 目录可隐藏</small></aside><main id="main">'+hero+body+'</main>'+footer(),encoding='utf-8')
for key in ['apostles','nicene','athanasian']:
 d=docs[key];s=d['sections'][0]
 page=head(d['title']+' · 干净阅读版')+toolbar(True)+f'''<main id="main" class="reader"><div class="reader-heading"><span class="eyebrow">CCI中文原文 · 干净阅读与背诵</span><h1>{d['title']}</h1><p>先读全文，再遮盖回忆；点击或按回车揭示原段。下列全文保持CCI措辞。</p><div class="reader-tools"><button id="mask-toggle" aria-pressed="false">开启背诵遮盖</button><button id="speak">▷ 朗读</button><button id="speak-stop">停止</button><a href="{s['source']}" target="_blank" rel="noopener">CCI来源 ↗</a></div><p id="speech-status" class="note" aria-live="polite"></p></div><article class="creed-clean original" id="creed-text">{s['html']}</article><div class="reader-end"><p>遮盖只改变显示，不改动原文字词；打印时恢复全文。本机朗读受设备语音支持限制。</p><a href="index.html#creeds">三经对比与主日34 →</a><a href="library.html#{key}">完整原典库 →</a></div></main>'''+footer()
 (DIST/f'reader-{key}.html').write_text(page,encoding='utf-8')
def sid(key,s,i):
 if key in ['heidelberg','belgic']:return f'{key}-{i+1}'
 if key=='dort':
  m=re.search(r'/section([^/]+)/(\d+)$',s['source']);return 'dort-'+m.group(1)+'-'+m.group(2)
 return key
library=head('六份认信原典库')+toolbar(True)+'''<main id="main" class="library"><div class="section-head"><span>THE CONFESSIONAL LIBRARY</span><h1>六份认信原典库</h1><p>CCI网站中文原文 · 2026年12月5日全部条目在线重核</p></div><p>使用2026年10月17日保存的232个条目，并重新获取全部155个来源页面逐一核对，字词、标点、编号与附经一致；比较仅忽略版面空白。多特按CCI收录范围，不添加别版独立结语。<a href="source-verification.json">查看核验记录</a>。</p><nav class="library-nav" aria-label="原典目录">'''+''.join(f'<a href="#{key}">{d["title"]}</a>' for key,d in docs.items())+'</nav>'
for key,d in docs.items():
 library+=f'<section id="{key}"><h2>{d["title"]}</h2>'
 for i,s in enumerate(d['sections']):
  anchor=sid(key,s,i);attr=f' id="{anchor}"' if anchor!=key else ''
  library+=f'<article class="library-entry"{attr}><h3>{esc(s["title"])}</h3><a class="source-label" href="{s["source"]}" target="_blank" rel="noopener">CCI原文来源 ↗</a><div class="original">{s["html"]}</div></article>'
 library+='</section>'
(DIST/'library.html').write_text(library+'</main>'+footer(),encoding='utf-8')
(DIST/'study-data.js').write_text('window.STUDY='+json.dumps({k:learning[k] for k in ['story','views','quiz']},ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf-8')
(DIST/'.nojekyll').touch()
(ROOT/'package.json').write_text(json.dumps({'name':SLUG.lower(),'version':'1.0.0','private':True,'scripts':{'build':'python build.py','preview':'python -m http.server 4194 -d dist'}},indent=2),encoding='utf-8')
print(json.dumps({'pages':len(list(DIST.glob('*.html'))),'sections':len(soup.select('section[data-title]')),'discussions':len(learning['discussions']),'quiz_questions':len(learning['quiz']),'sermon_characters':len(soup.select_one('.sermon-body').get_text()),'total_study_characters':len(soup.get_text())},ensure_ascii=False))
