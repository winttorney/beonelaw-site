# 비원 법률사무소 홈페이지 (beonelaw.com)

- `site/` — 실제로 게시되는 파일. 문구는 HTML에서 직접 고친다.
- `<!--AUTO:...-->` ~ `<!--/AUTO-->` 사이는 칼럼 목록 자동 구간이다. 손으로 고치지 않는다.
- `data/posts.json` — 티스토리 칼럼 목록. `data/areas.json` — 업무분야 순서와 칼럼 분류 규칙(메뉴 순서와 같게 유지).
- `scripts/update_posts.py` — 티스토리 RSS에서 새 글을 가져온다.
- `scripts/refresh_columns.py` — 자동 구간과 sitemap.xml만 다시 쓴다.
- `data/columns.json` — 홈페이지에 직접 싣는 칼럼 본문. `scripts/build_columns.py`가 `site/column/<번호>.html`을 만든다(refresh_columns.py가 먼저 부른다). 칼럼 목록에서 이 번호의 글은 티스토리 대신 홈페이지 칼럼으로 연결된다. 본문은 이 JSON에서만 고친다.
- `.github/workflows/deploy.yml` — push할 때와 매일 06:17(KST)에 위 두 스크립트를 돌리고 GitHub Pages로 게시한다.
