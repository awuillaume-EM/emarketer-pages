"""Turn a page exported from Claude (an artifact's index.html) into the version hosted on GitHub Pages.

usage: python3 tools/prepare_page.py <exported index.html> <page folder, e.g. em30>

What it changes (the design itself is untouched):
- light mode only, to match emarketer.com (the artifact also follows a visitor's dark mode)
- search engines: index the page only where it's embedded (emarketer.com), not at the github.io address
- removes the Claude-only search note in the <head>
"""
import pathlib, re, sys

src, folder = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
html = src.read_text()
html = re.sub(r'\s*<meta name="claude:search"[^>]*>', '', html)
html = html.replace('color-scheme:light dark;', 'color-scheme:light;', 1)
if 'indexifembedded' not in html:
    html = html.replace('<meta name="viewport"', '<meta name="robots" content="noindex, indexifembedded">\n<meta name="viewport"', 1)
folder.mkdir(parents=True, exist_ok=True)
(folder / 'index.html').write_text(html)
print('wrote', folder / 'index.html', len(html.encode()) // 1024, 'KB')
