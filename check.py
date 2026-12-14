from pathlib import Path
from html.parser import HTMLParser
root=Path('public')
home=(root/'index.html').read_text(encoding='utf8')
posts=list(Path('posts').glob('*.txt'))
assert posts
for f in posts:
    assert f'href="{f.stem}.html"' in home
class Links(HTMLParser):
    def handle_starttag(self,tag,attrs):
        for name,value in attrs:
            if name in ('href','src') and not value.startswith(('https://','#')):
                assert (root/value.split('#')[0]).is_file(),value
for f in root.glob('*.html'):Links().feed(f.read_text(encoding='utf8'))
print('Checked',len(posts),'posts')
