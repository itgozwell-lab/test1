# 지킬 기능 체크리스트

목표: Wagtail 8.1 · Django 6 · Python 3.12로 올린 뒤에도 아래가 그대로다.
범위: 유저 화면과 외부 연동 API. `/admin/`은 뺀다.
형식: 한 줄에 「유저 행동 → 보이는 결과」 하나. 이 목록의 한 줄이 4부에서 테스트 하나가 된다.
출처: `요청`은 notes/request.md의 줄, `추가`는 코드에서 찾은 줄이다.
확인: 브라우저에서 직접 해 보고 [ ]를 [x]로 바꾼다. 실제로 그렇게 되지 않는 줄은 지운다.

## 메뉴 · 공통
- [ ] K01 `/`를 연다 → 「Welcome to the Wagtail Bakery!」 제목, 히어로 문구, 버튼이 보인다 — 요청 · `templates/base/home_page.html`
- [ ] K02 홈을 내린다 → 프로모 영역과 추천 섹션(섹션마다 하위 페이지 최대 4개)이 보인다 — 추가 · `home_page.html`
- [ ] K03 위 메뉴의 항목을 누른다 → 해당 화면으로 간다(모든 1단계 페이지) — 요청 · `templates/tags/top_menu.html`
- [ ] K04 하위 메뉴가 있는 항목에서 ▾를 누른다 → 하위 페이지 목록이 펼쳐진다 — 추가 · `top_menu.html:7`
- [ ] K05 창을 좁힌 뒤 ☰를 누른다 → 메뉴가 열리고, 다시 누르면 닫힌다 — 요청 · `templates/includes/header.html:8,23`
- [ ] K06 하위 화면에 들어간다 → 빵 부스러기(상위 경로 링크)가 보인다 — 추가 · `templates/tags/breadcrumbs.html`
- [ ] K07 아무 화면이나 연다 → 푸터 문구가 보인다 — 추가 · `templates/includes/footer.html`
- [ ] K08 없는 주소를 연다 → 이 사이트의 404 화면이 보인다 — 추가 · `templates/404.html`

## 블로그
- [ ] K09 `/blog/`를 연다 → 글이 발행일 최신순으로 나온다(제목, 요약 15단어, 날짜, 저자) — 요청 · `blog/models.py:170-175`
- [ ] K10 블로그 목록에서 태그 단추를 누른다 → 그 태그의 글만 남고, 태그 이름이 보인다 — 요청 · `blog/models.py:181-198`
- [ ] K11 없는 태그 주소(`/blog/tags/없는태그/`)를 연다 → 블로그 목록으로 돌아가고 「There are no blog posts tagged with "…"」 안내가 뜬다 — 추가 · `blog/models.py:186-190`
- [ ] K12 블로그 글을 연다 → 히어로 그림, 소개, 저자(사진과 이름), 발행일, 본문 블록, 태그 링크가 보인다 — 추가 · `templates/blog/blog_page.html`

## 빵
- [ ] K13 `/breads/`를 연다 → 빵 카드마다 그림, 이름, 원산지, 종류가 보이고 최신 발행순이다 — 요청 · `breads/models.py:184`
- [ ] K14 빵이 12개를 넘을 때 다음 쪽을 누른다 → 다음 12개가 나오고, 잘못된 쪽 번호는 첫 쪽이나 마지막 쪽으로 간다 — 추가 · `breads/models.py:195-204`
- [ ] K15 빵 상세를 연다 → 그림, 소개, 본문, 원산지, 종류, 재료 목록이 보인다 — 요청 · `templates/breads/bread_page.html`

## 매장
- [ ] K16 `/locations/`를 연다 → 매장이 이름순으로 나오고 그림, 주소가 보인다 — 추가 · `locations/models.py:114-119`
- [ ] K17 매장 상세를 연다 → 요일별 영업시간(쉬는 날은 「Closed」)이 보인다 — 요청 · `templates/locations/location_page.html:43-49`
- [ ] K18 영업시간 밖에 매장 상세를 연다 → 「Sorry, this location is currently closed」가 보인다(영업 중이면 이 문구가 없다) — 요청 · `location_page.html:25`, `locations/models.py:185`
- [ ] K19 매장 상세를 내린다 → 주소와 지도(위도·경도)가 보인다 — 추가 · `locations/models.py:201-206`

## 검색
- [ ] K20 `/search/?q=bread`를 연다 → 맞는 블로그, 빵, 매장이 링크로 나온다(쪽당 10개) — 요청 · `search/views.py:13-60`
- [ ] K21 맞는 결과가 없는 검색어로 검색한다 → 「No results found」가 보인다 — 추가 · `templates/search/search_results.html:33-34`

## 문의 · 갤러리
- [ ] K22 `/contact-us/`에서 필수 칸을 비우고 보낸다 → 오류 문구가 보이고 감사 화면으로 넘어가지 않는다 — 추가 · `templates/base/form_page.html`
- [ ] K23 문의 폼을 채워 보낸다 → 감사 화면(감사 문구)이 뜨고, 보낸 내용이 저장된다 — 요청 · `base/models.py:342`, `form_page_landing.html`
- [ ] K24 갤러리 화면을 연다 → 소개와 지정된 컬렉션의 그림 목록이 보인다 — 추가 · `templates/base/gallery_page.html`

## 외부 연동 API · 데이터
- [ ] K25 `/api/v2/pages/`(그리고 `?type=`, `?fields=`, `/api/v2/pages/<id>/`)를 연다 → `meta.total_count`와 `items`의 항목 이름과 값이 그대로다 — 요청 · `bakerydemo/api.py:14`
- [ ] K26 업그레이드 전후 DB를 센다 → 페이지 수와 이미지 수가 같다 — 요청

## 열린 결정 (정하면 notes/decisions.md에 적는다)
- [ ] D1 API 범위: `pages`만 지킬지, `/api/v2/images/`·`/api/v2/documents/`도 지킬지(`api.py:15-16`)
- [ ] D2 K04·K05(▾ 드롭다운과 ☰ 메뉴, JS 동작): 브라우저 테스트로 지킬지, 수동으로 확인할지
- [ ] D3 원본 버그: 태그 화면(K10)의 글 순서에 정렬이 없다(`blog/models.py:206-210`). 지금 순서를 그대로 지킬지
- [ ] D4 K18은 서버 시각으로 정해진다(시간대 무시, `locations/models.py:185-197`). 테스트에서는 시각을 고정한다
- [ ] D5 `/sitemap.xml`을 지킬 기능에 넣을지
