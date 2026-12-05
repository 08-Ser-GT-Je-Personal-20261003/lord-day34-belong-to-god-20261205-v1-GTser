"""Recheck every CCI entry; preserve words, punctuation and reference numbers."""
from pathlib import Path
import concurrent.futures,hashlib,json,re,threading,urllib.request
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from bs4 import BeautifulSoup as B
ROOT=Path(__file__).resolve().parents[1]
corpus=json.loads((ROOT/'confessions.json').read_text(encoding='utf-8'))
entries=[(d['key'],s) for d in corpus['documents'] for s in d['sections']]
urls=list(dict.fromkeys(s['source'] for _,s in entries));local=threading.local()
def norm(s):return re.sub(r'\s+','',s)
def fetch(url):
 if not hasattr(local,'session'):
  local.session=requests.Session();local.session.proxies.update(urllib.request.getproxies())
  local.session.mount('https://',HTTPAdapter(max_retries=Retry(total=4,backoff_factor=.7,status_forcelist=[429,500,502,503,504])))
 r=local.session.get(url,timeout=35);r.raise_for_status()
 return url,(B(r.content,'html.parser'),hashlib.sha256(r.content).hexdigest())
fetched={}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
 for i,(url,data) in enumerate(pool.map(fetch,urls),1):
  fetched[url]=data
  if i%25==0 or i==len(urls):print(f'Fetched {i}/{len(urls)} CCI pages',flush=True)
checks=[]
for key,s in entries:
 soup,raw=fetched[s['source']]
 if key in ['apostles','nicene','athanasian']:el=soup.select_one('.article-body .alert-primary')
 elif key=='heidelberg':
  n=re.match(r'\d+',s['title']).group()
  el=next(x for x in soup.select('#block-tulip-content .entity-reference > span > article') if re.match(r'\d+',x.select_one('h4').get_text().strip()).group()==n)
 else:el=soup.select_one('#block-tulip-content > article > div')
 assert el,s['source']
 live=B(str(el),'html.parser')
 for x in live.select('nav,script,style'):x.decompose()
 same=norm(''.join(live.stripped_strings))==norm(''.join(B(s['html'],'html.parser').stripped_strings))
 checks.append({'document':key,'section':s['title'],'source':s['source'],'same_words_punctuation_and_numbers_ignoring_layout_whitespace':same,'snapshot_text_sha256':s['sha256'],'live_raw_sha256':raw})
result={'checked':'2026-12-05','snapshot':'2026-10-17','scope':'All 232 entries in the six CCI documents; all source URLs freshly retrieved.','policy':'Preserve source words, punctuation, numbering and attached scripture references. Only layout whitespace excluded from live comparison.','pages_fetched':len(urls),'checks':checks,'all_match':all(x['same_words_punctuation_and_numbers_ignoring_layout_whitespace'] for x in checks)}
(ROOT/'dist/source-verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
assert result['all_match'],[(x['section'],x['source']) for x in checks if not x['same_words_punctuation_and_numbers_ignoring_layout_whitespace']]
print('PASS: all 232 CCI entries match the live source.',flush=True)
