"""Check source fidelity, completeness, local navigation and authored assets."""
from pathlib import Path
from bs4 import BeautifulSoup as B
import json,hashlib,re,xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1];dist=ROOT/'dist'
docs=json.loads((ROOT/'confessions.json').read_text(encoding='utf-8'))['documents']
def text(el):return ''.join(el.stripped_strings)
pages={p.name:B(p.read_text(encoding='utf-8'),'html.parser') for p in dist.glob('*.html')}
assert len(pages)==5
ids={n:{e['id'] for e in s.select('[id]')} for n,s in pages.items()}
for name,soup in pages.items():
 allids=[e['id'] for e in soup.select('[id]')];assert len(allids)==len(set(allids)),name
 assert len(soup.select('main'))==1 and soup.select_one('html')['lang']=='zh-CN'
 assert soup.select_one('meta[name=viewport]') and '{{' not in str(soup)
 for a in soup.select('a[href]'):
  href=a['href']
  if '://' in href or href.startswith('mailto:'):continue
  dest,_,anchor=href.partition('#');dest=dest or name
  assert (dist/dest).exists(),(name,href)
  if anchor and dest.endswith('.html'):assert anchor in ids[dest],(name,href)
 for e in soup.select('[src],link[href]'):
  asset=e.get('src') or e.get('href');assert '://' not in asset and (dist/asset).exists(),(name,asset)
 for img in soup.select('img'):assert img.has_attr('alt'),name
for p in (dist/'assets').glob('*.svg'):
 el=ET.parse(p).getroot();assert el.tag.endswith('svg')
 assert not any(x.tag.endswith('script') for x in el.iter()),p
originals=[s for d in docs for s in d['sections']];lib=pages['library.html'].select('.library-entry .original')
assert len(lib)==len(originals)==232
for el,s in zip(lib,originals):
 assert text(el)==text(B(s['html'],'html.parser')),s['title']
 assert hashlib.sha256(s['text'].encode()).hexdigest()==s['sha256'],s['title']
for key in ['apostles','nicene','athanasian']:
 d=next(x for x in docs if x['key']==key)
 assert text(pages[f'reader-{key}.html'].select_one('#creed-text'))==text(B(d['sections'][0]['html'],'html.parser'))
heid=next(d for d in docs if d['key']=='heidelberg');belgic=next(d for d in docs if d['key']=='belgic');dort=next(d for d in docs if d['key']=='dort')
selected=[s for s in heid['sections'] if s.get('lord_day')==34]+[belgic['sections'][25]]+[next(s for s in dort['sections'] if s['source'].endswith(tail)) for tail in ['/section3-4/11','/section5/7']]
quotes=pages['index.html'].select('#primary .source-quote .original');assert len(quotes)==len(selected)==7
for el,s in zip(quotes,selected):assert text(el)==text(B(s['html'],'html.parser')),s['title']
main=pages['index.html'];assert len(main.select('section[data-title]'))==14
assert len(main.select('.sermon-body h3[id]'))==3 and len(main.select('details.answer[open]'))==24
scripture=json.loads((ROOT/'scripture.json').read_text(encoding='utf-8'))
assert [v['number'] for v in scripture['verses']]==list(range(1,36))
verse_nodes=main.select('.scripture p');assert len(verse_nodes)==35
for el,v in zip(verse_nodes,scripture['verses']):
 el.find('sup').decompose();assert text(el)==v['text']
learning=json.loads((ROOT/'learning.json').read_text(encoding='utf-8'))
assert len(learning['story'])==6 and len(learning['quiz'])==8 and len(learning['discussions'])==24
for q in learning['quiz']:assert len(q['o'])==3 and q['a'] in range(3) and len(q['e'])>20
sources=json.loads((dist/'source-verification.json').read_text(encoding='utf-8'))
assert sources['checked']=='2026-12-05' and sources['all_match'] and len(sources['checks'])==232 and sources['pages_fetched']==155
css=(dist/'style.css').read_text(encoding='utf-8')+(dist/'lesson.css').read_text(encoding='utf-8')
assert '@media(max-width:640px)' in css and '@media(max-width:700px)' in css and 'prefers-reduced-motion' in css
public='\n'.join(p.read_text(encoding='utf-8') for p in dist.rglob('*') if p.is_file())
assert not any(s in public for s in ['gtser30-','林前11:17–34','2026.11.07'])
assert not re.search(r'(?i)(surge_token\s*[:=]|gh[pousr]_[A-Za-z0-9]{25,}|password\s*[:=])',public)
report={'checked':'2026-12-05','checks':{'five_complete_html_pages':True,'unique_ids_internal_links_and_local_assets':True,'all_232_original_entries_match_snapshot_and_sha256':True,'all_232_entries_rechecked_against_live_CCI':True,'three_clean_creed_readers_exact':True,'all_seven_inline_confession_blocks_exact':True,'complete_35_scripture_verses_match_saved_reading':True,'three_sermon_points_and_24_expanded_answers':True,'eight_quiz_questions_and_six_story_nodes':True,'responsive_breakpoints_and_reduced_motion':True,'no_old_project_metadata_or_credentials_in_public_files':True},'browser_report':'qa/browser-report.json'}
(ROOT/'qa/static-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print('PASS: 5 pages, 232 exact originals, 35 verses, 24 answers, 8 quiz questions, all links/assets.')
