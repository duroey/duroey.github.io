from html.parser import HTMLParser
import json, pathlib, re, xml.etree.ElementTree as ET
from urllib.parse import urljoin, urlsplit
class H(HTMLParser):
 def __init__(self,raw):
  super().__init__();self.d=[]
  self.feed(raw)
 def handle_starttag(self,t,attrs): self.d.append((t,dict(attrs)))
P=pathlib.Path('docs')
urls=[i.text for i in ET.parse(P/'sitemap.xml').iter() if i.tag.endswith('}loc')]
base=urls[0]
assert len(urls)==len(set(urls))==8
assert base+'sitemap.xml' in (P/'robots.txt').read_text()
def file(url):
 p=urlsplit(url).path
 return P/(p[1:]+('index.html' if p.endswith('/') else ''))
external=set()
count=0
for url in urls:
 txt=file(url).read_text()
 tags=H(txt).d
 assert [a['href'] for t,a in tags if t=='link' and a.get('rel')=='canonical']==[url]
 assert [a['hreflang'] for t,a in tags if a.get('rel')=='alternate']==['en','zh-CN','x-default']
 assert 'noindex' not in txt
 assert sum(t=='h1' for t,a in tags)==1
 data=json.loads(re.search(r'<script type="application/ld\+json">(.+?)</script>',txt,re.S).group(1))
 assert data['url']==url
 assert (data.get('mainEntity') or data['author'])['sameAs']==['https://github.com/duroey']
 for t,a in tags:
  dest=a.get('href') or a.get('src')
  if not dest:continue
  link=urljoin(url,dest)
  if not link.startswith(base):
   external.add(link);continue
  assert file(link).is_file(), (url,link)
  fragment=urlsplit(link).fragment
  if fragment: assert f'id="{fragment}"' in file(link).read_text(),(url,link)
  count+=1
assert len(list(P.glob('?'*32+'.txt')))==1
print('Verified',len(urls),'canonical pages, each schema, alternate links and', count, 'internal targets')
print(*sorted(external),sep='\n')
