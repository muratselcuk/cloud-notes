from art import art
from pathlib import Path
from html import escape as E
from datetime import date
from math import ceil
import shutil,re
out=Path('public')
out.mkdir(exist_ok=True)
for old in out.glob('*.html'): old.unlink()
for f in ['style.css','filter.js']: shutil.copy(f,out)
def page(file,title,body):
    (out/file).write_text(f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title} · Murat Selçuk</title><link rel="canonical" href="https://devops.muratselcuk.com/{'' if file=='index.html' else file}"><link rel="stylesheet" href="style.css"><body><header><a class="brand" href="index.html"><b>&gt;_</b> Murat Selçuk</a><nav><a href="index.html#archive">Archive</a><a href="about.html">About</a></nav></header><main>{body}</main><footer>© Murat Selçuk <a href="#">Back to top ↑</a></footer></body></html>''',encoding='utf8')
posts=[]
for f in sorted(Path('posts').glob('*.txt')):
    assert re.fullmatch(r'[0-9]{2,}-[a-z0-9-]+',f.stem)
    t,tag,s,raw=f.read_text(encoding='utf8').strip().split('\n',3)
    day='2026-12-15'
    if raw.startswith('date='): day,raw=raw[5:].split('\n',1)
    d=date.fromisoformat(day).strftime('%d %b %Y')
    body=''
    for i,block in enumerate(raw.split('```')):
        if i%2:body+='<pre><code>'+E(block.strip('\n'))+'</code></pre>';continue
        for p in E(block).splitlines():
            if p.startswith('## '):body+='<h2>'+p[3:]+'</h2>'
            elif p.startswith('@ '):body+='<figure><small>Architecture</small><div class="flow">'+'<i>→</i>'.join('<b>'+x+'</b>' for x in p[2:].split('|'))+'</div></figure>'
            elif p.startswith('&gt; '):body+='<pre>'+p[5:]+'</pre>'
            elif p.startswith('https://'):body+=f'<a class="ref" href="{p}">Documentation · {p.split("/")[2]} ↗</a>'
            elif p:body+='<p>'+p+'</p>'
    posts.append((f.stem+'.html',E(t),E(tag),E(s),body,d,ceil(len(raw.split())/200),f.stem.split('-')[0],E(' '.join(raw.split()))))
posts.sort(key=lambda a:int(a[7]))
rows=''
for i,(url,t,tag,s,body,d,m,n,words) in enumerate(posts):
    links=''
    for k,label in [(i-1,'← Previous'),(i+1,'Next →')]:
        if 0<=k<len(posts):links+=f'<a href="{posts[k][0]}"><small>{label}</small><br>{posts[k][1]}</a>'
    page(url,t,f'<article><small>№ {n} / {tag} / {m} min read</small><h1>{t}</h1><em>Murat Selçuk · {d}</em>{body}<div class="pager">{links}</div><a href="index.html#archive">← All posts</a></article>')
    row=f'<a data-text="{words}" class="row" href="{url}"><time>{n}</time><strong>{t}</strong><small>{tag}</small><time>{m} min</time> ↗</a>'
    rows=rows+row if i<8 else row+rows
url,t,tag,s,body,d,m,n,_=posts[0 if len(posts)==8 else -1]
label='START HERE' if len(posts)==8 else 'LATEST POST'
options=''.join(f'<option>{tag}</option>' for tag in sorted({p[2] for p in posts}))
page('index.html','Cloud Notes',f'''<section><small>WEEKLY BLOG &nbsp; / &nbsp; CLOUD & DEVOPS</small><h1>Cloud Notes<span>.</span></h1><p>Practical notes on cloud infrastructure, from the first DNS lookup to a running cluster.</p></section>
<a class="feature" href="{url}"><div><small>{label} &nbsp; / &nbsp; {d} · {m} MIN</small><h2>{t}</h2><p>{s}</p><strong>Read article &nbsp; →</strong></div>{art}</a>
<h2 id="archive">Archive</h2><p>Cloud &amp; DevOps Fundamentals · Articles 01–08</p>
<div class="tools"><input type="search" placeholder="Search articles…" aria-label="Search articles"><select aria-label="Category"><option value="">All categories</option>{options}</select><button>Reset</button></div><output aria-live="polite"></output>{rows}<script src="filter.js"></script>''')
page('about.html','About','''<article><small>About the author</small><h1>Hi, I’m Murat.</h1><p>I teach IT in Istanbul and work with Linux, networks and cloud infrastructure. Cloud Notes is where I write down the lessons I want to remember.</p><p>Start with the eight articles in Cloud &amp; DevOps Fundamentals. Each follows a practical question about getting a website online. New notes follow weekly.</p><a href="index.html#archive">Browse the archive →</a></article>''')
