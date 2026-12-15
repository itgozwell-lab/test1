# 차이 분석 — Wagtail 2.16.3 · Django 4.0.10 · Python 3.10.22 → Wagtail 8.1 · Django 6.0 · Python 3.12

- 작성: 2026-12-15 · 아무것도 고치거나 설치하지 않고 조사만 했다
- 기준: `notes/request.md` · `notes/keep.md`(K01~K26)
- 출처 표기:
  - **[코드]** 이 저장소의 파일:줄
  - **[메타]** 설치된 패키지의 `.venv\Lib\site-packages\*.dist-info\METADATA`나 패키지 코드
  - **[문서]** 공식 문서
  - **추측** 직접 확인하지 못한 것
- 설치된 판은 `py -3.12 ..\setup\kituv.py pip list -p .venv`로 봤다
- 막음/깨짐: **막음**은 설치나 실행이 실패하는 것, **깨짐**은 돌지만 기능이 달라질 수 있는 것이다

## 판 지원 표(공식)
출처: https://docs.wagtail.org/en/stable/releases/upgrading.html

| Wagtail | Django | Python | LTS |
|---|---|---|---|
| 2.16(현재) | 3.2, 4.0 | 3.7–3.10 | |
| 4.1 | 3.2, 4.0, 4.1 | 3.7–3.11 | LTS |
| 5.2 | 3.2, 4.1, 4.2, 5.0 | 3.8–3.12 | LTS |
| 6.3 | 4.2, 5.0, 5.1, 5.2 | 3.9–3.13 | LTS |
| 7.0 | 4.2, 5.1, 5.2 | 3.9–3.13 | LTS |
| 7.4 | 5.2, 6.0 | 3.10–3.14 | LTS |
| **8.1(목표)** | **5.2, 6.0, 6.1** | **3.11–3.15** | |

- Django 6.0을 지원하는 Wagtail: 7.2 이상
- Python 3.12를 지원하는 Wagtail: 5.2 이상
- Django 6.0이 지원하는 Python: 3.12, 3.13, 3.14

## 차이 분석 표
| 구분 | # | 내용 | 막음/깨짐 | 영향 기능 | 근거 |
|---|---|---|---|---|---|
| 패키지 | P1 | Wagtail 2.16.3 → 8.1. 2.16은 `Django>=3.2,<4.1`과 Python 3.10 이하만 지원한다. 8.1은 Django 5.2·6.0·6.1과 Python 3.11~3.15를 지원한다 | 막음 | 전체 | [코드] `requirements/base.txt:3` · [메타] `wagtail-2.16.3 METADATA` · [문서] upgrading.html 지원 표 |
| 패키지 | P2 | Django 4.0.10 → 6.0. Django 6.0은 Python 3.12~3.14만 지원한다. Django 6을 지원하는 Wagtail은 7.2 이상이다 | 막음 | 전체 | [코드] `requirements/base.txt:1` · [문서] Django 6.0 릴리스 노트, Wagtail 지원 표 |
| 패키지 | P3 | Wagtail 2.16이 Pillow를 `>=4.0.0,<10.0.0`으로 묶는다. 8.1은 `Pillow>=9.1.0`을 요구한다. 설치된 Pillow 9.5.0에는 알려진 취약점이 있다(교안 기준 100건 이상의 절반). 교안은 Pillow 9.5에 Python 3.12용 설치 파일이 없다고 하지만, PyPI 파일 목록에는 Windows용 cp312 wheel이 보인다. 교안과 다른 점이다 | 막음(2.16 쪽) | 모든 그림 | [메타] `wagtail-2.16.3 METADATA` · [문서] Wagtail main `pyproject.toml`, PyPI Pillow 9.5.0 파일 목록 · 교안 1부 |
| 패키지 | P4 | 딸린 패키지들의 판이 묶여 있다. 2.16은 `modelcluster<6`, `taggit<3`, `treebeard<5`, `filter<22`, `Willow<1.5`, `djangorestframework<4`를 요구한다. 8.1은 `modelcluster>=6.5,<7`, `taggit>=6,<8`, `treebeard>=4.8,<6`, `djangorestframework>=3.18,<4`, `Willow>=1.11,<2`, `django-filter>=23.3`를 요구한다 | 막음(Wagtail과 함께 올라감) | K10 태그, K25 API, 메뉴 트리 | [메타] `wagtail-2.16.3 METADATA` · [문서] GitHub main `pyproject.toml`. 8.1 태그와 다를 수 있다(**추측**) |
| 패키지 | P5 | `wagtailfontawesome` 1.1.4(요구 범위 `<1.2`)의 `wagtail_hooks.py`가 `from wagtail.core import hooks`를 쓴다. 이 경로가 없으면 `wagtail.wagtailcore`로 재시도하는데 그것도 없어서 ImportError가 난다. `pkg_resources`에도 기댄다 | 막음 | 앱 로딩 → 전체 · K06 🏠, K07 푸터 아이콘 | [코드] `requirements/base.txt:4`, `settings/base.py:65` · [메타] `wagtailfontawesome/wagtail_hooks.py:1-14` · 1.2 이상 판이 있는지는 **추측**(PyPI 조회 실패) |
| 패키지 | P6 | `django-debug-toolbar>=3.2,<4`(설치 3.8.1). 최신 9.0.0은 Django 5.2·6.0·6.1을 지원한다. Django 6을 지원하는 첫 판은 확인하지 못했다 | 막음(dev) | 없음(개발 도구) | [코드] `requirements/base.txt:5`, `urls.py:5,24`, `settings/base.py:66,78` · [문서] PyPI 9.0.0 · 첫 지원 판은 **추측** |
| 패키지 | P7 | `django-dotenv==1.4.1`이 Python 3.12와 Django 6에서 도는지 확인하지 않았다 | 깨짐 가능 | 시작 | [코드] `requirements/base.txt:2`, `manage.py:4,9` · **추측** |
| 패키지 | P8 | 운영 의존성: `elasticsearch==5.5.3`(Wagtail 6.0에서 ES5·ES6 백엔드 제거), `whitenoise<5.1`, `psycopg2<3`, `boto3==1.9.189`, `django-storages<1.9` | 막음(운영만) | 운영 배포 | [코드] `requirements/production.txt:2-16`, `settings/production.py:54` · [문서] Wagtail 6.0 · 나머지 범위는 **추측** |
| 코드 | C1 | `wagtail.core` 경로(3.0에서 `wagtail`로 옮겨지고 **5.0에서 제거**) | 막음 | 전체 | [코드] `urls.py:9`, `base/models.py:16-17`, `blog/models.py:14-15`, `breads/models.py:10-11`, `locations/models.py:9,11`, `base/blocks.py:3`, `search/views.py:5`, `base/templatetags/navigation_tags.py:3`, `base/management/commands/load_initial_data.py:8`, `*/migrations/*` 13개 파일 · [문서] 3.0, 5.0 |
| 코드 | C2 | INSTALLED_APPS에 `'wagtail.core'`가 있다 | 막음 | 전체 | [코드] `settings/base.py:60` · [문서] 3.0 |
| 코드 | C3 | `wagtail.admin.edit_handlers`(3.0에서 `panels`로 바뀌고 **5.0에서 제거**). `StreamFieldPanel`, `ImageChooserPanel`, `SnippetChooserPanel`도 **5.0에서 제거**됐다 | 막음 | 모델 import 실패 → 전체 | [코드] `base/models.py:8-19`, `blog/models.py:13,16,18,38`, `breads/models.py:7-14`, `locations/models.py:10,13` · [문서] 3.0, 5.0 |
| 코드 | C4 | `wagtail.contrib.modeladmin`이 **6.0에서 제거**됐다. 외부 패키지 `wagtail-modeladmin`이나 Snippet ViewSet으로 바꿔야 한다 | 막음 | 앱 로딩 → 전체 | [코드] `base/wagtail_hooks.py:1-2`, `settings/base.py:57` · [문서] 5.0, 6.0 |
| 코드 | C5 | `wagtail.search.models.Query`가 5.0에서 `wagtail.contrib.search_promotions.models`로 옮겨졌다(6.0에서 이전 경로 제거). `search_promotions` 앱은 이미 등록돼 있다 | 막음 | K20·K21 검색 | [코드] `search/views.py:6,36-39`, `settings/base.py:44` · [문서] 5.0, 6.0 |
| 코드 | C6 | StreamField 7곳에 `use_json_field`가 없다. 5.0에서는 필수였고(5.0 이전 마이그레이션은 예외), 6.0부터는 효과가 없다. 저장 형식이 텍스트에서 JSON으로 바뀌는 마이그레이션이 필요하다 | 깨짐 | K12 블로그 본문, K15 빵 본문, K19 매장 본문, K26 | [코드] `base/models.py:124,174,306,350`, `blog/models.py:70`, `breads/models.py:101`, `locations/models.py:142` · [문서] 3.0, 5.0, 6.0 |
| 코드 | C7 | DB 검색 결과를 `id__in`으로 합쳐 결과 순서가 정해져 있지 않다. 새 검색 백엔드와 색인에서 결과 집합이나 순서가 바뀔 수 있다 | 깨짐 | K20 | [코드] `search/views.py:24-34`, `settings/base.py:179-181` · 바뀌는 범위는 **추측** |
| 코드 | C8 | 태그 화면(`get_posts`)에 정렬이 없다(원본 버그) | 깨짐 | K10 순서 | [코드] `blog/models.py:206-210` |
| 코드 | C9 | `is_open()`이 시간대를 무시한 `datetime.now()`를 쓴다. 판과 상관없이 결과가 시각에 따라 바뀐다 | 테스트 위험 | K18 | [코드] `locations/models.py:185-197` |
| 코드 | C10 | 설정 세 가지가 바뀌었다. `USE_L10N`은 Django 5.0에서 제거됐다. `BASE_URL`은 Wagtail 5.0부터 인식되지 않는다(`WAGTAILADMIN_BASE_URL`로 대체). `STATICFILES_STORAGE`는 Django 5.1에서 제거됐다 | 날짜 표기 깨짐 가능 · 운영 막음 | K09 발행일 표기 | [코드] `settings/base.py:152`, `dev.py:8`, `production.py:34,92` · [문서] Django 5.0·5.1, Wagtail 3.0·5.0 · 날짜 표기 변화는 **추측** |
| 코드 | C11 | `FormPage(AbstractEmailForm)`의 제출과 저장, `RoutablePageMixin`의 `@route` | 깨짐(낮음) | K22·K23, K10·K11 | [코드] `base/models.py:330-365`, `blog/models.py:181-182` · **추측** |
| 코드 | C12 | API router에 pages, images, documents 세 엔드포인트가 있다. 8.1에서는 돌지만 v2 API는 8.2부터 경고, 9.0에서 제거될 예정이다. 응답의 `meta` 항목이 바뀌었는지는 확인하지 않았다 | 깨짐 가능 | K25 | [코드] `api.py:1-16`, `urls.py:22` · [문서] 8.1 · `meta` 변화는 **추측** |
| 코드 | C13 | `GOOGLE_MAP_API_KEY`가 하드코딩돼 있다(보안 문제, 판과는 무관) | — | K19 지도 | [코드] `settings/base.py:176` |
| 템플릿 | T1 | `{% load wagtailfontawesome %}{% fontawesome_css %}`. P5 패키지를 빼면 이 태그 때문에 모든 화면이 실패한다 | 막음 | 모든 화면 | [코드] `templates/includes/head.html:30-31` |
| 템플릿 | T2 | `{% image %}` 렌디션 URL과 파일 이름이 새 판에서 바뀔 수 있다 | 깨짐(출력) | K01·K02·K12·K13·K15·K16·K24 그림 | [코드] `home_page.html:8`, `blog_index_page.html:31`, `breads_index_page.html`, `tags/gallery.html:7` · **추측** |
| 템플릿 | T3 | `wagtailcore_tags`, `wagtailimages_tags`, `pageurl`, `routablepageurl`, `richtext`는 이름이 그대로다 | 낮음 | 전체 | [코드] `templates/**` `{% load %}` · **추측** |
| 템플릿 | T4 | 8.1에서 `WAGTAIL_I18N_ENABLED=True`이면 사이트맵에 모든 언어의 페이지가 들어간다. 이 설정 값은 확인하지 않았다 | 깨짐 가능 | (`keep.md` D5 사이트맵) | [문서] 8.1 · 설정 값은 **추측** |
| 프런트 | F1 | jQuery 1.12.4와 bootstrap.js 3.3.7의 `data-toggle`에 기댄다. 판을 올려도 그대로 돈다. 지원이 끝난 JS라는 문제는 별개로 남는다(교안 문제 3) | 막지 않음 | K04 ▾, K05 ☰ | [코드] `templates/base.html:42-43`, `includes/header.html:8,23`, `tags/top_menu.html:7` |
| 프런트 | F2 | IE8용 `html5shiv`와 `respond.js` | 막지 않음 | 없음 | [코드] `includes/head.html:43-47` |
| 프런트 | F3 | Font Awesome 아이콘(`fa-*`)을 P5 패키지가 공급한다. 패키지를 바꾸면 아이콘 이름과 판이 달라질 수 있다 | 깨짐 | K06 🏠, K07 푸터 아이콘 | [코드] `includes/footer.html:9-27`, `tags/breadcrumbs.html:11` · **추측** |
| 데이터 | D1 | 2.16에서 8.1로 Wagtail과 Django 마이그레이션을 한 번에 적용한다. 공식 문서는 LTS를 차례로 거쳐 가는 방식(4.1 → 5.2 → 6.3 → 7.0 → 7.4)을 권한다 | 깨짐 | K26 | [문서] upgrading.html · 한 번에 될지는 **추측** |
| 데이터 | D2 | StreamField 텍스트를 JSON으로 바꾸는 마이그레이션(C6)에서 본문 데이터가 손실되거나 바뀔 위험이 있다 | 깨짐 | K12·K15·K26 | C6과 같음 |
| 데이터 | D3 | 검색어 기록(`Query`) 데이터가 `search_promotions`로 옮겨진다. 검색 색인은 `update_index`로 다시 만들어야 한다 | 깨짐 | K20·K21 | [문서] 5.0 · [코드] `settings/base.py:44,53` |
| 데이터 | D4 | 예제 데이터(픽스처)가 2.16 스키마로 덤프돼 있다. 새 판에서 `load_initial_data`나 테스트 DB 적재가 실패할 수 있다 | 깨짐(4부 테스트) | 테스트 전체 | [코드] `base/fixtures/`, `base/management/commands/load_initial_data.py` · **추측** |
| 데이터 | D5 | 이미지 렌디션은 새 판에서 다시 만들어진다. 원본 그림 파일 수는 그대로여야 한다 | 깨짐(출력) | K24, K26 | **추측** |

## `keep.md` 기능별 위험
| 기능 | 위험 | 관련 줄 |
|---|---|---|
| K01 홈 제목·히어로 · K02 프로모·섹션 | 중 | C1~C4, P5, T2 |
| K03 위 메뉴 이동 | 중 | C1, P4 |
| K04 ▾ · K05 ☰ | 낮음 | F1 |
| K06 빵 부스러기 · K07 푸터 | 중 | P5, T1, F3 |
| K08 404 | 낮음 | C1 |
| K09 블로그 목록 순서·날짜 | 낮음~중 | C10 |
| K10 태그 필터 · K11 없는 태그 | 중 | C8, C11, P4 |
| K12 블로그 글 | 중 | C6, D2, T2 |
| K13 빵 목록 · K14 쪽 넘김 · K15 빵 상세 | 중 | C6, T2 |
| K16 매장 목록 · K17 영업시간 · K18 영업 상태 · K19 지도 | 낮음~중 | C9, C13 |
| K20 검색 · K21 결과 없음 | **높음** | C5, C7, D3 |
| K22 필수 칸 오류 · K23 문의 감사 화면 | 낮음 | C11 |
| K24 갤러리 | 중 | T2, D5 |
| K25 API | **중~높음** | C12, P4 |
| K26 데이터 수 | **높음** | D1, D2, D4 |

## 출처
- 공식 문서
  - Wagtail: https://docs.wagtail.org/en/stable/releases/upgrading.html · 릴리스 노트 3.0 · 4.0 · 5.0 · 5.2 · 6.0 · 7.0 · 8.0 · 8.1(같은 경로의 `<판>.html`)
  - Wagtail 의존성: https://github.com/wagtail/wagtail/blob/main/pyproject.toml (main 브랜치)
  - Django 릴리스 노트: https://docs.djangoproject.com/en/6.0/releases/6.0/ · /en/5.0/releases/5.0/ · /en/5.1/releases/5.1/
  - PyPI: https://pypi.org/project/Pillow/9.5.0/#files · https://pypi.org/project/django-debug-toolbar/
- 조회 실패(직접 확인 필요): https://pypi.org/project/wagtailfontawesome/ · django-debug-toolbar 6.1.0 페이지
