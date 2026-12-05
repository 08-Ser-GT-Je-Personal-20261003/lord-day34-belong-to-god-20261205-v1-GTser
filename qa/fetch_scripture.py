"""Save the complete public-domain CUVS reading, removing layout spaces only."""
from pathlib import Path
import requests,urllib.request,json,re
from bs4 import BeautifulSoup as B
ROOT=Path(__file__).resolve().parents[1]
url='https://www.biblegateway.com/passage/?search=Exodus%2032&version=CUVS'
s=requests.Session();s.proxies.update(urllib.request.getproxies())
r=s.get(url,timeout=40);r.raise_for_status();soup=B(r.content,'html.parser');verses=[]
for n in range(1,36):
 spans=[x for x in soup.select('.passage-text span.text') if f'Exod-32-{n}' in x.get('class',[])];assert spans,n
 text=[]
 for span in spans:
  for x in span.select('sup,.chapternum,.crossreference,.footnote'):x.decompose()
  text.append(re.sub(r'\s+','',span.get_text()))
 verses.append({'number':n,'text':''.join(text)})
(ROOT/'scripture.json').write_text(json.dumps({'title':'出埃及记32:1–35','source':url,'version':'CUVS','fetched':'2026-12-05','verses':verses},ensure_ascii=False,indent=2),encoding='utf-8')
print('Saved all 35 verses of Exodus 32.')
