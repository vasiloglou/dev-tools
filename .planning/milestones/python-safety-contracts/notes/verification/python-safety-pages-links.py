"""Check relative local links across the changed GitHub Pages source."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import sys

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = []
        self.ids = set()
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if data.get('id'):
            assert data['id'] not in self.ids, data['id']
            self.ids.add(data['id'])
        for attr in ('href', 'src'):
            if data.get(attr):
                self.links.append(data[attr])

root = Path('docs')
pages = {path.resolve(): Page(path) for path in root.glob('*.html')}
target = (root / 'python-safety-contracts.html').resolve()
assert target in pages
checks = 0
for name in sys.argv[1:]:
    path = Path(name).resolve()
    for link in pages[path].links:
        value = urlsplit(link)
        if value.scheme or value.netloc:
            continue
        relative = unquote(value.path)
        other = (path.parent / relative).resolve() if relative else path
        assert other.is_file() and other.is_relative_to(root.resolve()), (path, link)
        if value.fragment and other in pages:
            assert unquote(value.fragment) in pages[other].ids, (path, link)
        checks += 1
assert any((root / 'index.html').parent.resolve() / 'python-safety-contracts.html' == target
           and urlsplit(link).path == 'python-safety-contracts.html'
           for link in pages[(root / 'index.html').resolve()].links)
print(f'Verified {checks} relative link and asset references across {len(sys.argv) - 1} changed pages.')
