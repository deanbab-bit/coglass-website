#!/usr/bin/env python3
"""SEO snapshot of the built site — proves a visual change didn't touch anything search engines read.

    python3 _src/seo_snapshot.py [site-root] > snap.json        # write a snapshot (default root: this repo)
    python3 _src/seo_snapshot.py --compare before.json after.json

For every generated .html page (and sitemap.xml / robots.txt) it records: the file path, <title>, meta
description, robots meta, canonical, hreflang alternates, every Open Graph / Twitter meta, JSON-LD, the h1–h6
headings in order, all visible body text (scripts/styles/templates dropped, whitespace collapsed), every link
(href + anchor text) and every image (src + alt). --compare prints any difference and exits 1, or
"SEO snapshot: identical (N pages)". Standard library only.
"""
import json, os, re, sys
from html.parser import HTMLParser

SKIP_DIRS = {'.git', '_src', 'node_modules', 'assets'}
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'}
WS = re.compile(r'\s+')


def norm(s):
    return WS.sub(' ', s).strip()


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = None
        self.meta = {}           # name/property -> [content, ...]
        self.links_rel = []      # canonical / alternate
        self.jsonld = []
        self.headings = []
        self.text = []
        self.links = []
        self.images = []
        self.stack = []          # open tags
        self.skip = 0            # inside script/style/template/title
        self.cur_script = None
        self.cur_heading = None
        self.cur_link = None
        self.in_title = False
        self.in_body = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'body':
            self.in_body = True
        if tag == 'title':
            self.in_title = True
            self.title = ''
        elif tag == 'meta':
            k = a.get('name') or a.get('property') or a.get('http-equiv')
            if k:
                self.meta.setdefault(k, []).append(a.get('content'))
        elif tag == 'link' and a.get('rel') in ('canonical', 'alternate'):
            self.links_rel.append({'rel': a.get('rel'), 'hreflang': a.get('hreflang'), 'href': a.get('href')})
        elif tag == 'script':
            self.skip += 1
            if a.get('type') == 'application/ld+json':
                self.cur_script = ''
        elif tag in ('style', 'template', 'noscript'):
            self.skip += 1
        elif re.fullmatch(r'h[1-6]', tag):
            self.cur_heading = [tag, '']
        elif tag == 'a':
            self.cur_link = [a.get('href'), '']
        elif tag == 'img':
            self.images.append({'src': a.get('src'), 'alt': a.get('alt')})
            if self.cur_link is not None and a.get('alt'):
                self.cur_link[1] += ' [img:' + a['alt'] + '] '
        if tag not in VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID and self.stack and self.stack[-1] == tag:
            self.stack.pop()

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False
        elif tag == 'script':
            self.skip -= 1
            if self.cur_script is not None:
                try:
                    self.jsonld.append(json.loads(self.cur_script))
                except ValueError:
                    self.jsonld.append(self.cur_script)
                self.cur_script = None
        elif tag in ('style', 'template', 'noscript'):
            self.skip -= 1
        elif re.fullmatch(r'h[1-6]', tag) and self.cur_heading:
            self.headings.append(self.cur_heading[0] + ': ' + norm(self.cur_heading[1]))
            self.cur_heading = None
        elif tag == 'a' and self.cur_link is not None:
            self.links.append({'href': self.cur_link[0], 'text': norm(self.cur_link[1])})
            self.cur_link = None
        if tag in self.stack:
            while self.stack and self.stack.pop() != tag:
                pass

    def handle_data(self, data):
        if self.in_title:
            self.title += data
            return
        if self.cur_script is not None:
            self.cur_script += data
            return
        if self.skip:
            return
        if self.in_body:
            self.text.append(data)
        if self.cur_heading is not None:
            self.cur_heading[1] += data
        if self.cur_link is not None:
            self.cur_link[1] += data


def page_snapshot(path):
    p = Page()
    with open(path, encoding='utf-8') as fh:
        p.feed(fh.read())
    social = {k: v for k, v in p.meta.items() if k.startswith(('og:', 'twitter:'))}
    return {
        'title': norm(p.title or ''),
        'description': p.meta.get('description'),
        'robots': p.meta.get('robots'),
        'content-language': p.meta.get('content-language'),
        'link_rel': p.links_rel,
        'social': social,
        'jsonld': p.jsonld,
        'headings': p.headings,
        'text': norm(''.join(p.text)),
        'links': p.links,
        'images': p.images,
    }


def snapshot(root):
    out = {}
    for d, dirs, files in os.walk(root):
        dirs[:] = sorted(x for x in dirs if x not in SKIP_DIRS and not x.startswith('.'))
        for f in sorted(files):
            rel = os.path.relpath(os.path.join(d, f), root)
            if f.endswith('.html'):
                out[rel] = page_snapshot(os.path.join(d, f))
            elif rel in ('sitemap.xml', 'robots.txt'):
                with open(os.path.join(d, f), encoding='utf-8') as fh:
                    out[rel] = {'raw': fh.read()}
    return out


def compare(a_path, b_path):
    a, b = json.load(open(a_path)), json.load(open(b_path))
    diffs = []
    for k in sorted(set(a) | set(b)):
        if k not in a:
            diffs.append(f'ADDED page {k}')
        elif k not in b:
            diffs.append(f'REMOVED page {k}')
        else:
            for field in sorted(set(a[k]) | set(b[k])):
                if a[k].get(field) != b[k].get(field):
                    x, y = json.dumps(a[k].get(field), ensure_ascii=False), json.dumps(b[k].get(field), ensure_ascii=False)
                    i = 0
                    while i < min(len(x), len(y)) and x[i] == y[i]:
                        i += 1
                    diffs.append(f'{k} · {field} differs at char {i}:\n  before …{x[max(0, i - 80):i + 120]}\n  after  …{y[max(0, i - 80):i + 120]}')
    pages = sum(1 for k in b if k.endswith('.html'))
    if diffs:
        print('\n'.join(diffs))
        print(f'SEO snapshot: {len(diffs)} difference(s) across {pages} pages')
        return 1
    print(f'SEO snapshot: identical ({pages} pages + sitemap.xml + robots.txt)')
    return 0


if __name__ == '__main__':
    if len(sys.argv) == 4 and sys.argv[1] == '--compare':
        sys.exit(compare(sys.argv[2], sys.argv[3]))
    root = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    json.dump(snapshot(root), sys.stdout, ensure_ascii=False, indent=1, sort_keys=True)
