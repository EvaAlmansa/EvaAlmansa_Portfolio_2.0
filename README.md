# Eva Almansa – portfolio

Plain Markdown pages + a 150-line Python builder. No Hugo, no Node.

```
content/            ← YOU EDIT THIS (Markdown)
  _index.md           home page text
  about.md projects.md conferences.md multimedia.md contact.md partners.md
  posts/              one file per article
static/images/      ← put pictures here
config.yml          ← site title, menu, social links, noindex switch
templates/          ← page layout (HTML); rarely touched
build.py            ← the builder
```

## One-time setup
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Daily use
```bash
python build.py serve     # open http://localhost:8000 – edit a file, reload the browser
python build.py check     # looks for broken links/images (also runs on every deploy)
```

### Edit a page
Open the `.md` file, change the text, reload the preview. Top block between `---` lines is metadata
(`title`, `cover` = header picture). Links and images use paths like `/images/foo.png` and `/about/`.

### Add an article
1. Copy `content/posts/chapter-4.md` to `content/posts/my-new-article.md`.
2. Change `title`, `date` (YYYY-MM-DD), `cover`, `thumbnail`, `tags`, `subtitle`, and the text.
3. Put images in `static/images/`.

Home page, the Articles list, tag pages, sitemap and RSS update by themselves. The article's address
will be `/post/my-new-article/`.

### Add/remove a menu entry or social link
Edit `config.yml`. A new page = a new `content/<name>.md` + a menu line.

### Publish
```bash
git add -A && git commit -m "update" && git push
```
The GitHub Action in `.github/workflows/deploy.yml` builds and publishes. In the GitHub repo:
**Settings → Pages → Source: GitHub Actions** (once).

`noindex: true` in `config.yml` keeps the site out of search engines (same as the old site).
Set it to `false` if you want Google to find you.
