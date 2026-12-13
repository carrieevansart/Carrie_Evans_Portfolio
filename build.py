import json, html, pathlib, re
p=pathlib.Path(__file__).parent
d=json.loads((p/'content.json').read_text()); t=(p/'template.html').read_text()
e=lambda x:html.escape(str(x or ''),quote=True)
def paras(x): return ''.join('<p>'+e(v).replace('\n','<br>')+'</p>' for v in (x or '').split('\n\n') if v)
def img(x):
 u=x.get('image',''); return '<img style="width:100%;max-height:440px;object-fit:contain" src="'+e(u)+'" alt="'+e(x.get('alt') or x['title'])+'" loading="lazy">' if u.startswith('/uploads/') else ''
for k in ['about','cv','contact']:
 x=d[k]; t=re.sub(r'<h2 data-heading="'+k+r'">.*?</h2>',lambda m:'<h2>'+e(x['heading'])+'</h2>',t,flags=re.S); body=paras(x['text'])
 if k=='cv' and x.get('resume','').startswith('/uploads/'): body+='<a class="btn" href="'+e(x['resume'])+'">Download résumé</a>'
 if k=='contact' and x.get('email'): body+='<a href="mailto:'+e(x['email'])+'">'+e(x['email'])+'</a>'
 t=t.replace('<div data-text="'+k+'"></div>',body)
for k,items in [('art',d['artwork']),('research',d['research'])]:
 cards=''
 if k=='art':
  items=items+[dict(x,category='Fine art / Watercolor studies') for x in items if x.get('category')=='Botanical illustration' and 'Watercolor' in x.get('description','')]
  items=sorted(items,key=lambda x: (0 if x.get('category','').startswith('Fine art') else 1,x.get('category','')))
 last=None
 for x in items:
  if k=='art':
   group=x.get('category','').replace('Fine art / ','')
   if group!=last:
    cards+='<h3 class="gallery-heading">'+e(group)+'</h3>';last=group
  cards+='<article class="item">'+img(x)+'<div class="tag">'+e(x.get('category',''))+'</div><h3>'+e(x['title'])+'</h3>'+paras(x.get('description') or x.get('summary',''))
  if k=='research': cards+='<details><summary>Research overview</summary>'+paras(x.get('details'))+paras(x.get('sources'))+''.join('<figure>'+img(y)+'<figcaption>'+e(y['title'])+'</figcaption></figure>' for y in x.get('gallery',[]))+'</details>'
  if k=='research' and x.get('url','').startswith('https://'): cards+='<p><a class="btn" href="'+e(x['url'])+'">View published research</a></p>'
  cards+='</article>'
 t=re.sub(r'(<section[^>]*id="'+k+r'"[^>]*>.*?)<div class="cards"></div>',lambda m:m.group(1)+'<div class="cards">'+cards+'</div>',t,count=1,flags=re.S)
(p/'index.html').write_text(t)
