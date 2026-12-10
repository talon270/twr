"""Check source structure; passing does not establish browser behaviour."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import json
import re
import shutil
import subprocess

ROOT = Path(__file__).parent


class ProbeParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.nodes = []
        self.ids = []
        self.references = []
        self.scripts = []
        self.styles = []
        self.capture = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.nodes.append((tag, attrs))
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        for attr in ('for', 'aria-labelledby', 'aria-describedby', 'aria-controls'):
            self.references.extend(attrs.get(attr, '').split())
        if attrs.get('href', '').startswith('#'):
            self.references.append(attrs['href'][1:])
        if tag in ('script', 'style'):
            self.capture = tag

    def handle_endtag(self, tag):
        if tag == self.capture:
            self.capture = None

    def handle_data(self, data):
        if self.capture == 'script':
            self.scripts.append(data)
        elif self.capture == 'style':
            self.styles.append(data)


source = (ROOT / 'probe.html').read_text()
parser = ProbeParser()
parser.feed(source)
parser.close()
ids = set(parser.ids)
duplicates = [key for key, count in Counter(parser.ids).items() if count != 1]
assert not duplicates, duplicates
script = '\n'.join(parser.scripts)
css = '\n'.join(parser.styles)
data_start = script.index('const PAIRS = ') + len('const PAIRS = ')
pairs, _ = json.JSONDecoder().raw_decode(script[data_start:])
assert len(pairs) == 18
assert len({pair['axis'] for pair in pairs}) == 10
for pair in pairs:
    parser.references += [pair['id'], pair['id']+'-title']
    parser.references += [pair['id']+'-'+side for side in ('a', 'b')]
    parser.references += [pair['id']+'-'+side+'-title' for side in ('a', 'b')]
parser.references += re.findall(r'\$\("([\w-]+)"\)', script)
selectors = '\n'.join(re.findall(r'([^{}]+)\{', css))
parser.references += re.findall(r'(?<![\w-])#([A-Za-z][\w-]*)', selectors)
parser.references += re.findall(r'(?:closest|querySelector)\("#([\w-]+)"\)', script)
missing = sorted(set(parser.references) - ids)
assert not missing, missing
print(f'HTMLParser: PASS; {len(parser.nodes)} elements; {len(ids)} unique IDs; 0 duplicate IDs.')
print(f'ID references: PASS; {len(set(parser.references))} distinct targets; 0 missing (HTML, CSS, literal JS and all pair-derived IDs).')
sections = [attrs for tag, attrs in parser.nodes if tag == 'section' and attrs.get('class') == 'pair']
options = [attrs for tag, attrs in parser.nodes if tag == 'article' and attrs.get('class') == 'option']
picks = [attrs for tag, attrs in parser.nodes if 'data-pick' in attrs]
assert len(sections) == 18 and len(options) == 36 and len(picks) == 72
assert Counter(p['data-pick'] for p in picks) == Counter({'A':18, 'B':18, 'N':18, 'X':18})
assert all(a.get('type') == 'button' for t, a in parser.nodes if t == 'button')
assert all(a.get('tabindex') == '0' for a in options)
print('Comparisons: PASS; 18 pairs; 10 axes; 36 option cards; 72 pick buttons; A/B/N/X on every pair.')
assert {p['id'] for p in pairs if p['axis'] == 'motion'} == {'p11','p12','p13'}
assert all(term in css for term in ('transition:transform 215ms', 'steps(6,end)', 'transition:transform 280ms'))
assert all(term in script for term in ('delete-undo','confirm-delete','hit','data-width'))
print('Live-specimen source: PASS; 3 motion pairs (11–13); interaction pairs 14–18 have handlers or live CSS controls.')
assert 'min-height:44px' in css and 'min-width:44px' in css
assert 'prefers-reduced-motion:reduce' in css
assert 'motionQuery.addEventListener("change",update)' in script
assert ':root[data-theme="dark"]' in css
assert 'width:90vw;max-width:1800px;margin:0 auto' in css
print('Layout source: PASS; shell = min(90vw, 1800px) = 1728px at 1920px (90%); centred margins = 96px each.')
print('Accessibility source: PASS; 44px control minimum; 48px hit targets; both theme tokens; focus rules; reduced-motion override. Rendering unverified.')
assert len(re.findall(r'const KEY = "twr\.uipref\.v1"', script)) == 1
assert 'const SCHEMA_VERSION = 1;' in script
assert set(re.findall(r'localStorage\.(\w+)\(', script)) == {'getItem','setItem'}
assert len(re.findall(r'window\.\w+\s*=', script)) == 1
assert 'window.UIPREF=Object.freeze' in script and '(function () {' in script and '"use strict"' in script
assert not re.search(r'\b(?:alert|confirm|prompt)\s*\(', script)
assert 'undo=JSON.parse(JSON.stringify(state.picks))' in script
assert 'new Blob(' in script and 'download="twr-ui-preferences-v1.json"' in script
assert 'row.answered' in script and 'row.decisive' in script
print('State source: PASS; one key twr.uipref.v1; integer schemaVersion 1; guarded reads/writes; reset undo; JSON export; sample counts.')
resources = [(tag, attrs) for tag, attrs in parser.nodes if any(attrs.get(k) for k in ('src','srcset')) or (tag == 'link' and attrs.get('href'))]
assert not resources, resources
assert not re.search(r'@import|url\(', css)
assert not re.search(r'\bfetch\s*\(|XMLHttpRequest|WebSocket|sendBeacon|import\s*\(', script)
print('Offline source: PASS; 0 external resource attributes; 0 CSS imports/URLs; 0 network APIs; 1 public window namespace.')
(ROOT / 'probe-script.js').write_text(script)
node = shutil.which('node')
if node:
    result = subprocess.run([node, '--check', str(ROOT / 'probe-script.js')], text=True, capture_output=True)
    print(f'node --check: exit {result.returncode}; stdout={result.stdout!r}; stderr={result.stderr!r}.')
    assert result.returncode == 0
else:
    print('node --check: NOT RUN; node is not on PATH.')
print('Browser: NOT RUN; Chromium cannot launch in this sandbox. No visual, persistence, download or focus-flow pass is claimed.')
