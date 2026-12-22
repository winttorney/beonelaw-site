"""Build the homepage column pages site/column/<id>.html from data/columns.json.

Each page reuses the header, footer and scripts of site/criminal.html, so menu or
footer edits there carry over the next time this runs. refresh_columns.py calls
build() first, so the deploy workflow keeps these pages in step.

Column text lives only in data/columns.json. Edit it there, not in the built HTML.
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
OUT = os.path.join(SITE, "column")
BASE = "https://beonelaw.com"
TISTORY = "https://beone1.tistory.com"


def load():
    cols = json.load(open(os.path.join(ROOT, "data", "columns.json"), encoding="utf-8"))
    areas = {a["slug"]: a["name"] for a in json.load(open(os.path.join(ROOT, "data", "areas.json"), encoding="utf-8"))}
    return cols, areas


def template():
    t = open(os.path.join(SITE, "criminal.html"), encoding="utf-8").read()
    head_top = t[: t.index("<title>")]
    head_top = head_top.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<base href="../">', 1)
    css = re.search(r'<link rel="stylesheet" href="style\.css[^"]*">', t).group(0)
    header = t[t.index("<body>"): t.index("<main>")]
    header = header.replace('<a href="practice.html" class="on">', '<a href="practice.html">', 1)
    header = header.replace('<a href="cases.html">', '<a href="cases.html" class="on">', 1)
    footer = t[t.index("</main>"):]
    return head_top, css, header, footer


def page(c, cols, areas, parts):
    head_top, css, header, footer = parts
    url = f"{BASE}/column/{c['id']}"
    title = f"{c['title']} | 비원 법률사무소 이혜승 변호사"
    area = areas[c["area"]]
    e = html.escape
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Article", "headline": c["title"], "description": c["desc"], "url": url,
             "datePublished": c["date"], "inLanguage": "ko",
             "author": {"@type": "Person", "name": "이혜승", "jobTitle": "대표변호사"},
             "publisher": {"@type": "LegalService", "name": "비원 법률사무소", "url": BASE + "/"},
             "image": BASE + "/images/og.jpg"},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "홈", "item": BASE + "/"},
                {"@type": "ListItem", "position": 2, "name": "사례·칼럼", "item": BASE + "/cases"},
                {"@type": "ListItem", "position": 3, "name": c["title"], "item": url}]},
        ],
    }
    related = [x for x in cols if x["area"] == c["area"] and x["id"] != c["id"]]
    rel_html = "".join(f'<li><a href="column/{x["id"]}.html">{e(x["title"])}</a></li>' for x in related)
    more = f'<p class="note"><a href="cases.html#{c["area"]}" style="color:var(--link)">{e(area)} 칼럼 전체 보기 →</a></p>'
    rel_block = (f'<h3 style="margin:0 0 10px">{e(area)} 칼럼 더 보기</h3><ul class="posts">{rel_html}</ul>' if related else
                 f'<h3 style="margin:0 0 10px">{e(area)} 칼럼 더 보기</h3>') + more
    return f"""{head_top}<title>{e(title)}</title>
<meta name="description" content="{e(c['desc'])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="비원 법률사무소">
<meta property="og:title" content="{e(c['title'])}">
<meta property="og:description" content="{e(c['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="ko_KR">
<meta property="og:image" content="{BASE}/images/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
{css}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
{header}<main>
<section class="hero sub"><div class="wrap">
  <div class="eyebrow">Column · {e(area)}</div><h1>{e(c['title'])}</h1><p class="lead">{e(c['lead'])}</p>
  <p class="note" style="margin-top:14px">글 이혜승 대표변호사 · {'. '.join(str(int(x)) for x in c['date'].split('-'))}.</p>
</div></section>
<section class="blk"><div class="wrap content">
  <article class="prose">
    {c['body']}
    <p class="note" style="margin-top:36px">이 글은 일반적인 법률 정보이며, 개별 사건의 결론은 사실관계와 증거에 따라 달라집니다. 사례는 의뢰인을 알아볼 수 없도록 바꾸어 적었습니다.</p>
    <p class="note"><a href="{TISTORY}/{c['id']}" target="_blank" rel="noopener" style="color:var(--link)">티스토리 칼럼에서 원문 보기 →</a></p>
  </article>
  <aside class="aside">
  <h4>비슷한 일을 겪고 계신가요?</h4><p>자료를 먼저 보내 주시면 검토한 뒤 대표변호사가 직접 상담합니다.</p>
  <a class="btn dark" href="contact.html">상담 예약하기</a>
  <a class="btn" style="border:1px solid var(--line)" href="tel:050713818874">전화 0507-1381-8874</a>
  <a class="btn" style="border:1px solid var(--line)" href="{c['area']}.html">{e(area)} 업무 안내</a>
</aside>
</div></section>
<section class="blk soft"><div class="wrap">
  {rel_block}
  <div class="actions"><a class="btn" style="border:1px solid var(--line)" href="cases.html">사례·칼럼 전체 보기</a><a class="btn dark" href="contact.html">내 사건 상담 예약하기</a></div>
</div></section>
{footer}"""


def build():
    cols, areas = load()
    parts = template()
    os.makedirs(OUT, exist_ok=True)
    keep = set()
    for c in cols:
        name = f"{c['id']}.html"
        keep.add(name)
        path = os.path.join(OUT, name)
        new = page(c, cols, areas, parts)
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        # keep the current style.css version stamp so the page doesn't churn
        if old:
            m = re.search(r'href="style\.css\?v=[0-9a-f]+"', old)
            if m:
                new = re.sub(r'href="style\.css(\?v=[0-9a-f]+)?"', m.group(0), new)
        if new != old:
            open(path, "w", encoding="utf-8").write(new)
            print("built column", name)
    return [c["id"] for c in cols]


if __name__ == "__main__":
    build()
