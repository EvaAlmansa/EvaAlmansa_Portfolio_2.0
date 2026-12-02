#!/usr/bin/env python3
"""Tiny static-site builder: content/*.md + templates/ + static/  ->  public/

    python build.py                  build the site into public/
    python build.py serve            build + preview at http://localhost:8000 (rebuilds on every reload)
    python build.py check            build, then report broken internal links / images
    python build.py --base-path /x   build for a site served under /x (used by the GitHub Action)
"""
import argparse, datetime, functools, http.server, re, shutil, socketserver
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

import markdown, yaml
from jinja2 import Environment, FileSystemLoader
from markupsafe import Markup

ROOT = Path(__file__).parent
OUT = ROOT / 'public'
MD = markdown.Markdown(extensions=['extra', 'toc', 'sane_lists'])


# ---------- reading content ----------
def read_md(path):
    """Return (front-matter dict, html body) for a Markdown file with a '---' YAML header."""
    text = path.read_text(encoding='utf8')
    _, head, body = text.split('---', 2)
    MD.reset()
    return yaml.safe_load(head) or {}, MD.convert(body)


def slugify(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def summary(body_html, words=70):
    text = re.sub(r'<[^>]+>', ' ', body_html)
    text = ' '.join(re.sub(r'\s+', ' ', text).split())
    w = text.split(' ')
    return ' '.join(w[:words]) + ('…' if len(w) > words else '')


def load_site():
    cfg = yaml.safe_load((ROOT / 'config.yml').read_text(encoding='utf8'))
    posts = []
    for f in sorted((ROOT / 'content/posts').glob('*.md')):
        if f.name.startswith('_'):
            continue
        fm, body = read_md(f)
        fm.setdefault('tags', [])
        posts.append(dict(fm, slug=f.stem, url=f'/post/{f.stem}/', body=body,
                          summary=summary(body), date=datetime.date.fromisoformat(str(fm['date']))))
    posts.sort(key=lambda p: p['date'], reverse=True)
    pages = []
    for f in sorted((ROOT / 'content').glob('*.md')):
        if f.name.startswith('_'):
            continue
        fm, body = read_md(f)
        pages.append(dict(fm, slug=f.stem, url=f'/{f.stem}/', body=body))
    home_fm, home_body = read_md(ROOT / 'content/_index.md')
    list_fm, list_body = read_md(ROOT / 'content/posts/_index.md')
    tags = {}
    for p in posts:
        for t in p['tags']:
            tags.setdefault(t, []).append(p)
    return cfg, posts, pages, dict(home_fm, body=home_body), dict(list_fm, body=list_body), tags


# ---------- writing output ----------
def prefix_urls(html_text, base_path):
    """Root-relative links ('/about/') -> '<base_path>/about/' so the site works under a sub-path."""
    if not base_path:
        return html_text
    html_text = re.sub(r'''((?:href|src)=["'])/(?!/)''', lambda m: f'{m.group(1)}{base_path}/', html_text)
    return re.sub(r"url\('/(?!/)", f"url('{base_path}/", html_text)


def build(base_path=''):
    base_path = base_path.rstrip('/')
    cfg, posts, pages, home, post_list, tags = load_site()
    site_url = cfg['site_url'].rstrip('/') + base_path
    icons = {p.stem: Markup(p.read_text(encoding='utf8')) for p in (ROOT / 'templates/icons').glob('*.svg')}
    env = Environment(loader=FileSystemLoader(ROOT / 'templates'), autoescape=True)
    env.filters['pretty_date'] = lambda d: d.strftime('%B %-d, %Y').replace(' 0', ' ')
    env.filters['tag_slug'] = slugify
    ctx = dict(site=cfg, icons=icons, site_url=site_url, year=datetime.date.today().year, all_posts=posts)

    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / 'static', OUT)
    (OUT / '.nojekyll').touch()

    def write(_url, template, **page):
        target = OUT / _url.strip('/') / 'index.html' if _url.endswith('/') else OUT / _url.lstrip('/')
        target.parent.mkdir(parents=True, exist_ok=True)
        out = env.get_template(template).render(page=dict(page, url=_url), **ctx)
        target.write_text(prefix_urls(out, base_path), encoding='utf8')

    write('/', 'home.html', **home, recent=posts[: cfg.get('recent_posts', 4)])
    for p in pages:
        write(p['url'], 'page.html', **p)
    write('/post/', 'post_list.html', **post_list)
    for p in posts:
        write(p['url'], 'post.html', **p, related=[q for q in posts if q is not p][:3])
    for t, tposts in tags.items():
        write(f'/tags/{slugify(t)}/', 'tag.html', title=t, posts=tposts, cover=post_list['cover'])
    write('/tags/', 'tags.html', title='Tags', cover=post_list['cover'], tags=sorted(tags))
    write('/404.html', 'page.html', title='Page not found', cover=home['cover'],
          body='<p>That page does not exist. <a href="/">Back to the home page</a>.</p>')

    # sitemap, RSS and robots
    urls = ['/'] + [p['url'] for p in pages] + ['/post/'] + [p['url'] for p in posts] + ['/tags/'] + \
           [f'/tags/{slugify(t)}/' for t in tags]
    (OUT / 'sitemap.xml').write_text(
        '<?xml version="1.0" encoding="utf-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        ''.join(f'  <url><loc>{xml_escape(site_url + u)}</loc></url>\n' for u in urls) + '</urlset>\n', encoding='utf8')
    items = ''.join(
        f'  <item><title>{xml_escape(p["title"])}</title><link>{xml_escape(site_url + p["url"])}</link>'
        f'<pubDate>{p["date"].strftime("%a, %d %b %Y 00:00:00 +0000")}</pubDate>'
        f'<description>{xml_escape(p["summary"])}</description></item>\n' for p in posts)
    (OUT / 'index.xml').write_text(
        '<?xml version="1.0" encoding="utf-8"?>\n<rss version="2.0"><channel>\n'
        f'  <title>{xml_escape(cfg["title"])}</title><link>{xml_escape(site_url)}/</link>'
        f'<description>{xml_escape(cfg["description"])}</description>\n{items}</channel></rss>\n', encoding='utf8')
    (OUT / 'robots.txt').write_text('User-agent: *\n' + ('Disallow: /\n' if cfg.get('noindex') else 'Disallow:\n'))
    print(f'built {len(urls)} pages into {OUT} (base path: "{base_path or "/"}")')


# ---------- link checker ----------
def check():
    build()
    bad = 0
    for f in OUT.rglob('*.html'):
        for url in re.findall(r'''(?:href|src)=["'](/[^"'#?]*)''', f.read_text(encoding='utf8')):
            t = OUT / url.lstrip('/')
            if not (t.is_file() or (t / 'index.html').is_file()):
                bad += 1
                print(f'BROKEN: {url}   (in {f.relative_to(OUT)})')
    print('all internal links OK' if not bad else f'{bad} broken link(s)')
    raise SystemExit(1 if bad else 0)


# ---------- local preview ----------
def sources_mtime():
    return max(p.stat().st_mtime for d in ('content', 'templates', 'static') for p in (ROOT / d).rglob('*')
               if p.is_file())


def serve(port=8000):
    state = {'built': 0.0}

    class Handler(http.server.SimpleHTTPRequestHandler):
        def do_GET(self):
            m = max(sources_mtime(), (ROOT / 'config.yml').stat().st_mtime)
            if m > state['built']:
                try:
                    build()
                except Exception as e:  # keep serving; show the error in the terminal
                    print('BUILD ERROR:', repr(e))
                state['built'] = m
            super().do_GET()

        def log_message(self, *a):
            pass

    handler = functools.partial(Handler, directory=str(OUT))
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(('127.0.0.1', port), handler) as httpd:
        print(f'Preview: http://localhost:{port}/   (Ctrl+C to stop; edit files and reload the page)')
        httpd.serve_forever()


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('command', nargs='?', choices=['build', 'serve', 'check'], default='build')
    ap.add_argument('--base-path', default='')
    args = ap.parse_args()
    if args.command == 'serve':
        serve()
    elif args.command == 'check':
        check()
    else:
        build(args.base_path)
