# 문제 기록 — 초안

- 작성: 2026-12-15 · 초안이다. 무엇을 풀지는 사용자가 고른다(고르면 [ ]를 [x]로 바꾼다)
- 참고한 파일: `notes/request.md` · `notes/gap.md`(P·C·T·F·D 줄) · `notes/keep.md`(K01~K26)
- 문제로 올린 기준: gap.md에서 **올리기를 막는 줄**(B)과 **keep.md의 기능을 깨뜨릴 수 있는 줄**(R)만 올렸다. 나머지는 맨 아래 「올리지 않은 줄」에 이유와 함께 모았다
- 문제마다 적은 것: 문제(무엇이 막거나 깨지나), 근거(gap 줄과 파일:줄), 완료 상태(풀렸다고 볼 상태), 확인 방법(직접 열어 볼 화면이나 칠 명령)
- 명령은 명령 창의 `modernize\bakerydemo`에서 친다. `.venv312`는 4부에서 새로 만들 Python 3.12 가상환경이다

## 얽힌 문제 묶음
| 묶음 | 문제 | 왜 함께 푸나 |
|---|---|---|
| 가. 판 올리기와 코드 경로 | B1~B7 | 판을 올리면(B1) 옛 import(B2~B7)가 한꺼번에 실패한다. 하나만 풀면 앱이 뜨지 않는다. `manage.py check` 하나로 함께 확인한다 |
| 나. 실제 DB 올리기 | R1, R2, R7 | StreamField JSON 전환(R1), 검색 색인 재구성(R2), 마이그레이션(R7)이 모두 4부 「실제 DB 올리기」에서 일어난다. 백업과 데이터 수 비교를 같이 한다 |
| 다. 아이콘 | B2, R8 | `wagtailfontawesome`을 어떻게 바꾸느냐(B2)에 따라 🏠와 푸터 아이콘(R8)이 정해진다 |
| 라. 원본도 결과가 일정하지 않은 것 | R2, R3, R4 | 「그대로」의 기준을 먼저 정해야 테스트를 쓸 수 있다(`keep.md` D3·D4) |

## 올리기를 막는 문제(B) — 묶음 가

### [ ] B1 판 묶임: Wagtail 2.16의 범위가 목표 판을 막는다
- **문제:** Wagtail 2.16이 `Django>=3.2,<4.1`, `Pillow<10`, `django-taggit<3`, `django-modelcluster<6`, `django-treebeard<5`, `django-filter<22`, `Willow<1.5`를 요구하고 Python 3.10까지만 지원한다. 목표인 Wagtail 8.1은 Django 5.2~6.1과 Python 3.11 이상을 요구하고, Django 6.0은 Python 3.12 이상만 지원한다. 하나만 따로 올릴 수 없다
- **근거:** gap P1, P2, P3, P4 · `requirements/base.txt:1,3` · `wagtail-2.16.3` METADATA · Wagtail 지원 표
- **완료 상태:** Python 3.12 가상환경에 Wagtail 8.1.x, Django 6.0.x, Pillow 10 이상이 설치되고 의존성 충돌이 없다
- **확인 방법:**
  - `.\.venv312\Scripts\python.exe --version` → `3.12.x`
  - `.\.venv312\Scripts\python.exe -m pip show wagtail django pillow` → 8.1.x · 6.0.x · 10 이상
  - `.\.venv312\Scripts\python.exe -m pip check` → `No broken requirements found.`

### [ ] B2 `wagtailfontawesome` 1.1.4가 `wagtail.core`를 import한다
- **문제:** 이 패키지의 `wagtail_hooks.py`가 `wagtail.core`를 import하다 실패해서 앱이 뜨지 않는다. 패키지를 빼면 템플릿의 `{% fontawesome_css %}`가 실패한다
- **근거:** gap P5, T1 · `.venv\Lib\site-packages\wagtailfontawesome\wagtail_hooks.py:10-11` · `settings/base.py:65` · `templates/includes/head.html:30-31` · `requirements/base.txt:4`
- **완료 상태:** 패키지를 새 판으로 바꾸거나 빼고 Font Awesome CSS를 대체했다. 앱이 뜨고 아이콘이 보인다
- **확인 방법:**
  - `.\.venv312\Scripts\python.exe manage.py check` → `System check identified no issues`
  - 브라우저: 푸터의 GitHub·Twitter·링크 아이콘과 빵 부스러기 🏠가 보인다(R8과 함께)

### [ ] B3 `django-debug-toolbar` 3.x가 Django 6을 지원하지 않는다
- **문제:** 요구 범위 `>=3.2,<4`(설치된 3.8.1)는 Django 6을 지원하지 않는다. `urls.py`와 미들웨어가 이 패키지를 쓴다
- **근거:** gap P6 · `requirements/base.txt:5` · `urls.py:5,24` · `settings/base.py:66,78`
- **완료 상태:** Django 6을 지원하는 판(예: 9.0.0)으로 올렸거나 dev에서 뺐다
- **확인 방법:** `.\.venv312\Scripts\python.exe -m pip show django-debug-toolbar` · `manage.py check` 오류 0

### [ ] B4 `wagtail.core` 경로(5.0에서 제거)
- **문제:** 코드 9곳, 마이그레이션 13개 파일, INSTALLED_APPS가 제거된 경로를 쓴다
- **근거:** gap C1, C2 · `urls.py:9` · `settings/base.py:60` · `base/models.py:16-17` · `blog/models.py:14-15` · `breads/models.py:10-11` · `locations/models.py:9,11` · `base/blocks.py:3` · `search/views.py:5` · `base/templatetags/navigation_tags.py:3` · `base/management/commands/load_initial_data.py:8` · `*/migrations/*`
- **완료 상태:** 저장소 코드에 `wagtail.core`가 남아 있지 않다
- **확인 방법:** `git grep -n "wagtail.core" -- bakerydemo` → 0줄 · `manage.py check` 오류 0

### [ ] B5 옛 패널 클래스(5.0에서 제거)
- **문제:** `wagtail.admin.edit_handlers`, `StreamFieldPanel`, `ImageChooserPanel`, `SnippetChooserPanel`을 import하다 모델 로딩이 실패한다
- **근거:** gap C3 · `base/models.py:8-19` · `blog/models.py:13,16,18,38` · `breads/models.py:7-14` · `locations/models.py:10,13`
- **완료 상태:** 패널이 `wagtail.admin.panels`와 `FieldPanel`로 바뀌었다
- **확인 방법:** `git grep -nE "edit_handlers|StreamFieldPanel|ImageChooserPanel|SnippetChooserPanel" -- bakerydemo` → 0줄 · `manage.py check` 오류 0

### [ ] B6 `wagtail.contrib.modeladmin`(6.0에서 제거)
- **문제:** `wagtail_hooks.py`가 이 모듈을 import하다 앱 로딩이 실패한다. 관리 화면용 코드지만 유저 화면까지 함께 뜨지 않는다
- **근거:** gap C4 · `base/wagtail_hooks.py:1-2` · `settings/base.py:57`
- **완료 상태:** 외부 패키지 `wagtail-modeladmin`이나 Snippet ViewSet으로 바꿨다. 앱이 뜬다
- **확인 방법:** `git grep -n "wagtail.contrib.modeladmin" -- bakerydemo` → 0줄(외부 패키지를 쓰면 `wagtail_modeladmin`만 남는다) · `manage.py check` 오류 0

### [ ] B7 `Query`가 `search_promotions`로 옮겨졌다(6.0에서 이전 경로 제거)
- **문제:** 검색 view가 옛 경로에서 `Query`를 import하다 실패한다
- **근거:** gap C5 · `search/views.py:6,36-39` · `settings/base.py:44`
- **완료 상태:** import가 `wagtail.contrib.search_promotions.models`로 바뀌었고 검색 화면이 뜬다
- **확인 방법:** `git grep -n "wagtail.search.models" -- bakerydemo` → 0줄 · 브라우저 `http://127.0.0.1:8040/search/?q=bread` → 결과 화면

**묶음 가 함께 확인:** `.\.venv312\Scripts\python.exe manage.py check`와 `manage.py makemigrations --check --dry-run`이 오류 없이 끝나고, `runserver 8040`에서 홈에 「Welcome to the Wagtail Bakery!」가 보인다.

## `keep.md` 기능을 깨뜨릴 수 있는 문제(R)

### [ ] R1 StreamField 저장 형식이 JSON으로 바뀐다 — 묶음 나
- **문제:** StreamField 7곳에 `use_json_field`가 없다. 텍스트에서 JSON으로 바꾸는 마이그레이션에서 본문이 비거나 블록이 사라질 수 있다
- **깨질 기능:** K12 블로그 글, K15 빵 상세, K19 매장 상세 본문, K26 데이터
- **근거:** gap C6, D2 · `base/models.py:124,174,306,350` · `blog/models.py:70` · `breads/models.py:101` · `locations/models.py:142`
- **완료 상태:** 올린 뒤에도 글·빵·매장 본문 블록(제목, 문단, 그림, 인용, 임베드)이 원본과 같다
- **확인 방법:** 4부 K12·K15 테스트 PASS · 브라우저에서 같은 블로그 글과 빵 상세를 열어 원본(`.venv`로 띄운 서버) 화면과 비교

### [ ] R2 검색 결과의 집합과 순서가 바뀔 수 있다 — 묶음 나·라
- **문제:** DB 검색 결과를 `id__in`으로 합쳐 순서가 정해져 있지 않다. 새 검색 백엔드와 색인 재구성에서 결과가 바뀔 수 있다
- **깨질 기능:** K20 검색, K21 결과 없음
- **근거:** gap C7, D3 · `search/views.py:24-34` · `settings/base.py:179-181`
- **완료 상태:** 색인을 다시 만든 뒤 같은 검색어의 결과 항목이 원본과 같다. 순서를 지킬지는 먼저 정한다
- **확인 방법:** `.\.venv312\Scripts\python.exe manage.py update_index` · 브라우저 `/search/?q=bread`의 결과 목록을 원본 기대값(`tests/expected/`)과 비교 · K20·K21 테스트 PASS

### [ ] R3 태그 화면에 정렬이 없다(원본 버그) — 묶음 라
- **문제:** `get_posts()`에 `order_by`가 없어서, 판이나 DB가 바뀌면 글 순서가 달라질 수 있다
- **깨질 기능:** K10 태그 필터
- **근거:** gap C8 · `blog/models.py:206-210` · `keep.md` D3
- **완료 상태:** D3 결정대로 맞췄다(원본 순서를 유지하거나, 바꾸는 결정을 기록하거나)
- **확인 방법:** K10 테스트 PASS · `notes/decisions.md`에 D3 결정이 있다

### [ ] R4 영업 상태가 시간대를 무시한 현재 시각으로 정해진다 — 묶음 라
- **문제:** `is_open()`이 시간대 없는 `datetime.now()`를 쓴다. 테스트 결과가 실행 시각에 따라 달라진다
- **깨질 기능:** K18 영업 상태 문구
- **근거:** gap C9 · `locations/models.py:185-197` · `keep.md` D4
- **완료 상태:** 고정한 시각에서 영업 중일 때와 영업시간 밖일 때 문구가 원본과 같다
- **확인 방법:** K18 테스트를 영업 중과 영업 외 두 경우 모두 PASS(시각 고정)

### [ ] R5 날짜 표기가 바뀔 수 있다
- **문제:** `USE_L10N`이 Django 5.0에서 제거돼, 발행일 형식이 원본과 달라질 수 있다(추측)
- **깨질 기능:** K09 블로그 목록 날짜, K12 블로그 글 날짜
- **근거:** gap C10 · `settings/base.py:152` · Django 5.0 릴리스 노트
- **완료 상태:** `/blog/`와 블로그 글 화면의 날짜 문자열이 원본과 같다
- **확인 방법:** K09 테스트 PASS · 브라우저에서 원본 화면과 날짜 형식 비교

### [ ] R6 폼, 라우팅, API 동작이 바뀔 수 있다
- **문제:** `AbstractEmailForm`의 제출과 저장, `RoutablePageMixin`의 `@route`, DRF 판 변경, v2 API의 `meta` 항목이 바뀔 수 있다(추측). v2 API는 8.2부터 경고, 9.0에서 제거될 예정이다
- **깨질 기능:** K11 없는 태그, K22 필수 칸 오류, K23 문의 감사 화면, K25 API
- **근거:** gap C11, C12, P4 · `base/models.py:330-365` · `blog/models.py:181-182` · `api.py:1-16`
- **완료 상태:** 문의 제출과 감사 화면과 저장, 없는 태그 처리, API 항목 이름과 값이 원본과 같다
- **확인 방법:** K11·K22·K23·K25 테스트 PASS · 브라우저 `/api/v2/pages/` JSON을 원본 기대값(`tests/expected/`)과 비교

### [ ] R7 데이터 마이그레이션을 한 번에 적용하고, 픽스처가 옛 스키마다 — 묶음 나
- **문제:** 2.16에서 8.1로 마이그레이션을 한 번에 적용한다. 공식 문서는 LTS를 차례로 거쳐 가는 방식(4.1 → 5.2 → 6.3 → 7.0 → 7.4)을 권한다. 예제 데이터 픽스처가 2.16 스키마라서 테스트 DB 적재가 실패할 수 있다
- **깨질 기능:** K26 데이터, 4부 테스트 전체
- **근거:** gap D1, D4, D5 · `base/fixtures/` · `base/management/commands/load_initial_data.py`
- **완료 상태:** 실제 DB가 오류 없이 마이그레이션되고 페이지 수와 이미지 수가 전과 같다. 테스트 DB 적재가 된다
- **확인 방법:**
  - 올리기 전에 `Copy-Item bakerydemodb ..\bakerydemodb.before`로 백업한다
  - 원본 수 세기: `.\.venv\Scripts\python.exe manage.py shell -c "from wagtail.core.models import Page; from wagtail.images.models import Image; print(Page.objects.count(), Image.objects.count())"`
  - 올린 뒤 수 세기: `.\.venv312\Scripts\python.exe manage.py shell -c "from wagtail.models import Page; from wagtail.images.models import Image; print(Page.objects.count(), Image.objects.count())"` → 원본과 같은 두 숫자
  - `manage.py migrate` 오류 0 · `manage.py test`가 DB 적재 단계를 통과한다

### [ ] R8 그림과 아이콘 출력 — 묶음 다
- **문제:** 이미지 렌디션 URL이 새 판에서 바뀐다. Font Awesome 공급원을 바꾸면 아이콘 이름이나 판이 달라질 수 있다
- **깨질 기능:** K01·K02 홈 그림, K06 🏠, K07 푸터 아이콘, K13·K16 목록 그림, K24 갤러리
- **근거:** gap T2, F3, D5 · `templates/base/home_page.html:8` · `templates/tags/gallery.html:7` · `templates/includes/footer.html:9-27` · `templates/tags/breadcrumbs.html:11`
- **완료 상태:** 그림이 모두 뜨고(404 없음), 🏠와 푸터 아이콘이 보인다
- **확인 방법:** 브라우저 개발자 도구 Network 탭에서 이미지와 폰트 404가 0개 · 홈, 갤러리, 푸터를 원본 화면과 눈으로 비교 · 테스트는 URL 값이 아니라 「그림이 있다」 수준으로 확인

## 올리지 않은 줄
| gap 줄 | 이유 |
|---|---|
| P7 django-dotenv | 확인하지 않은 추측이고, 막는다면 B1의 `pip check`나 `manage.py check`에서 바로 드러난다 |
| P8 운영 의존성(ES5, whitenoise, psycopg2, boto3, storages) | 운영 배포 전용이다. 범위(유저 화면·API, dev 실행) 밖이다 |
| C10 일부: `BASE_URL`, `STATICFILES_STORAGE` | 관리 화면 알림 메일과 운영 정적 파일 설정이다. 유저 기능과 무관하다(`USE_L10N`은 R5로 올렸다) |
| C13 Google Maps API 키 하드코딩 | 보안 문제이고 판과 무관하다. 올리기와 별도로 다룬다 |
| T3 템플릿 태그 이름 | 이름이 그대로라 막지 않는다. 깨진다면 B·R 확인에서 드러난다 |
| T4 다국어 사이트맵 | `keep.md`에 사이트맵이 없다(D5 결정 전). 넣기로 하면 R로 올린다 |
| F1 jQuery·bootstrap.js | 판을 올려도 그대로 돌아 K04·K05를 깨지 않는다. 교안 문제 3(지원 끝난 JS)이지만 완료 조건 밖이다 |
| F2 html5shiv·respond.js | 유저 기능에 영향이 없다 |
