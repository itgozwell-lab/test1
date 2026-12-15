# 전후 비교 보고 — 완료 조건 확인

- 작성: 2026-12-15 · 고치지 않고 확인만 했다
- 참고: `notes/request.md` · `notes/keep.md` · `tests/expected/`(원본 기록) · `notes/decisions.md`(사람의 판단)

## 결론

**완료 조건에 오지 않았다. 판 올리기가 아직 시작되지 않았다.** 목표 가상환경 `.venv312`가 없다. 원본 기록 `tests/expected/`도 비어 있어서, 비교할 「지금」과 「원본 기록」이 둘 다 없다. 완료 조건 넷 가운데 참인 것은 없다.

| 완료 조건 | 판정 | 한 줄 이유 |
|---|---|---|
| 1. 목표 판으로 돈다 | **아님** | 지금도 원본 판(Wagtail 2.16.3 · Django 4.0.10 · Python 3.10.22)이다 |
| 2. 유저 기능이 그대로다 | **확인 불가** | 기대값 파일이 0개라 테스트 26개가 모두 「기대값 없음」으로 실패한다 |
| 3. API와 데이터가 그대로다 | **확인 불가** | 실제 DB는 원본 그대로다(올리지 않음). 올린 뒤 값이 없다 |
| 4. 기준점과 결과가 커밋됐다 | **아님** | 기준점 태그와 올린 커밋이 없다. 하네스와 테스트가 커밋되지 않았다 |

## 1. 판

| 항목 | 원본(`.venv`) | 지금(`.venv312`) | 달라짐 | 근거(실행한 명령 → 출력) |
|---|---|---|---|---|
| 목표 가상환경 | — | **없음** | — | `Test-Path .\.venv312` → `False` |
| Python | 3.10.22 | 없음 | — | `.\.venv\Scripts\python.exe --version` → `Python 3.10.22` |
| Wagtail · Django · Pillow | 2.16.3 · 4.0.10 · 9.5.0 | 없음 | — | `.\.venv\Scripts\python.exe -c "import wagtail, django, PIL; …"` → `wagtail 2.16.3 django 4.0.10 pillow 9.5.0` |

## 2. 기능 중심 테스트

| 항목 | 원본(고정할 때) | 지금 | 달라짐 | 근거 |
|---|---|---|---|---|
| 기대값 파일 | **0개**(고정이 끝나지 않음) | — | — | Glob `tests/expected/*.json` → 결과 없음 |
| 테스트 수 | 26(`tests/test_features.py`) | 26 | 줄지 않음 | `.\.venv\Scripts\python.exe manage.py test` → `Ran 26 tests in 45.324s` |
| 결과 | — | **26개 실패**(모두 「기대값 파일이 없다」) | — | 같은 명령 → `FAILED (failures=26)` |
| 건너뛴 것(skipped) | — | 0 | — | 같은 출력에 `skipped`가 없다 |
| 목표 판에서 실행 | — | **실행 못 함**(`.venv312` 없음) | — | 위 판 표 |

- 고정할 때보다 줄어든 테스트는 없다. 하지만 기준점 태그가 없어서 `git diff --stat <기준점 태그> -- tests/`로 테스트와 기대값이 그대로인지 확인할 수 없다.

## 3. 화면(keep.md 줄마다)

판을 올리지 않았으므로 「지금 화면」은 원본 화면과 같은 코드다. 올린 뒤 화면을 볼 서버(`.venv312`)가 없어서 줄마다 비교하지 못했다. 아래 표의 「확인 방법」은 올린 뒤 사람이 직접 보는 방법이다.

| 줄 | 원본에서 볼 것 | 지금 | 유저가 보는 결과가 달라졌나 | 확인 방법(올린 뒤) |
|---|---|---|---|---|
| K01 | 홈 제목 「Welcome to the Wagtail Bakery!」, 히어로 문구, 버튼 「Learn more about Wagtail」 → `/about/` | 확인 못 함 | — | `.\.venv312\Scripts\python.exe manage.py runserver 8040` → `http://127.0.0.1:8040/` |
| K02 | 프로모 「Our most excellent bread」, 섹션 Breads(4) · Locations(3) · Blog(6) | 확인 못 함 | — | 같은 화면을 내려 본다 |
| K03 | 메뉴 Breads · Locations · Blog · Gallery · Contact Us · About, 각 화면이 열린다 | 확인 못 함 | — | 메뉴를 하나씩 누른다 |
| K04 | ▾ 하위 메뉴(예제 데이터에는 없음) | 확인 못 함 | — | 관리 화면에서 빵 하나를 「메뉴에 표시」로 바꾼 뒤 ▾를 누른다(시험 DB에서) |
| K05 | 창을 좁히면 ☰, 누르면 메뉴가 열리고 닫힌다 | 확인 못 함 | — | 브라우저 창을 좁혀 ☰를 두 번 누른다 |
| K06 | 빵 부스러기 Home › Breads › Anpan 등 | 확인 못 함 | — | `/breads/anpan/` · `/blog/wild-yeast/` |
| K07 | 푸터 「Copyright The Wagtail Bakery, 2019 …」, 아이콘 셋 | 확인 못 함 | — | 아무 화면 아래쪽 |
| K08 | 404 「Page not found / Sorry, this page could not be found.」 | 확인 못 함 | — | `/nope-x/` |
| K09 | 블로그 6개 최신순, 날짜 형식 「March 21, 2019」 · 「Feb. 24, 2019」 | 확인 못 함 | — | `/blog/` |
| K10 | `yeast` 태그: Tracking Wild Yeast → Bread and Circuses → The Joy of (Baking) Soda(정렬 없음, 원본 버그) | 확인 못 함 | — | `/blog/`에서 yeast를 누른다 |
| K11 | `/blog/`로 돌아가고 「There are no blog posts tagged with "없는태그"」 | 확인 못 함 | — | `/blog/tags/없는태그/` |
| K12 | 글 제목 · 부제 · 저자 · 날짜 · 본문 블록 · 태그 링크 | 확인 못 함 | — | `/blog/wild-yeast/` |
| K13 | 빵 11개, 원산지와 종류, 최신 발행순 | 확인 못 함 | — | `/breads/` |
| K14 | 쪽 넘김(빵 12개 · 13개) | 확인 못 함 | — | 예제 데이터에 빵이 11개라 화면으로는 볼 수 없다 → 테스트 K14로 본다 |
| K15 | 빵 상세: 원산지 · 종류(재료는 예제 데이터에 없음) | 확인 못 함 | — | `/breads/anpan/` |
| K16 | 매장 6곳 이름순과 주소 | 확인 못 함 | — | `/locations/` |
| K17 | 요일별 영업시간 MON~SUN, SAT · SUN 「Closed」 | 확인 못 함 | — | `/locations/new-york/` |
| K18 | 영업 외 시각이면 「Sorry, this location is currently closed」(화 · 목은 늘 보임, 원본 버그) | 확인 못 함 | — | 같은 화면. 결과가 PC 시각에 따라 다르니 테스트 K18로 본다 |
| K19 | 주소와 지도 | 확인 못 함 | — | 같은 화면 아래쪽 |
| K20 | `bread` 검색 결과(빵 · 블로그) | 확인 못 함 | — | `/search/?q=bread`(실제 DB에 검색 기록이 쌓인다) |
| K21 | 「No results found」 | 확인 못 함 | — | `/search/?q=xyzzy` |
| K22 | 빈 폼을 보내면 오류, 감사 화면이 아님 | 확인 못 함 | — | `/contact-us/`(시험 DB에서. 실제 DB에 제출이 저장된다) |
| K23 | 「Thanks! We've received your message …」 | 확인 못 함 | — | 같은 화면에서 채워 보낸다 |
| K24 | 갤러리 소개와 그림 12장 | 확인 못 함 | — | `/gallery/` |
| K25 | `/api/v2/pages/`의 `total_count`와 항목 | 확인 못 함 | — | `/api/v2/pages/` · `?type=blog.BlogPage&fields=*` · `/api/v2/pages/62/` |

## 4. 데이터

| 항목 | 원본(올리기 전) | 지금(올린 뒤) | 달라짐 | 근거 |
|---|---|---|---|---|
| 실제 DB 페이지 수 | 31 | 올리지 않음 | — | `.\.venv\Scripts\python.exe manage.py shell -c "from wagtail.core.models import Page; …"` → `pages 31 images 37` |
| 실제 DB 이미지 수 | 37 | 올리지 않음 | — | 같은 출력 |
| DB 백업 `..\bakerydemodb.before` | 없음 | — | — | 직전 확인 `Test-Path ..\bakerydemodb.before` → `False` |

- 위의 31 · 37은 올리기 전 값으로 `harness/CONTRACT.md` 완료 기준 3에 옮겨 적을 수 있다.

## 5. 커밋

| 항목 | 기대 | 지금 | 근거 |
|---|---|---|---|
| 태그 | `legacy-start` + 기준점 태그 | `legacy-start`만 있다 | `git for-each-ref --format="%(refname:short)" refs/tags` → `legacy-start` |
| 커밋 | 기준점 커밋 + 올린 커밋 | 마지막이 `8bbd597`(2부 기록 · `.gitignore`)이다 | `git log --oneline -3` |
| 남은 변경 | 없음 | 하네스 7개 파일이 스테이징만 됐고, `tests/`는 추적되지 않는다 | `git status --short` |

## 사람의 판단

- `notes/decisions.md`가 없다(`Test-Path notes\decisions.md` → `False`). 열린 결정 D1~D5와 K10 · K14 · K18의 원본 버그를 지킬지 정한 기록도 없다.

## 다음에 할 일(완료 조건까지)

1. 기대값을 쓴다: `.\.venv\Scripts\python.exe -m tests.capture_expected tests\expected`. 원본에서 26개가 통과하는지 확인한다.
2. 하네스와 테스트를 커밋하고 기준점 태그를 단다.
3. `.venv312`를 만들어 판을 올리고(`modeladmin` 대체 방법은 사람이 정한다), 테스트 26개가 통과하는지 본다.
4. 서버를 끄고 DB를 백업한 뒤 실제 DB를 올린다. `migrate` → `update_index` → 수를 비교한다.
5. 이 보고를 다시 쓴다.
