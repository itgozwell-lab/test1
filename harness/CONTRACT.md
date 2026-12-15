# 검증 기준 — bakerydemo를 Wagtail 8.1 · Django 6 · Python 3.12로 올린다

- 검증 기준이란: 판을 올리기 전후에 바뀌면 안 되는 기능(기능 중심 테스트)과, 올리기가 끝났다고 볼 조건의 목록이다. **판을 올리기 전에** 쓴다.
- 요청은 `notes/request.md`, 지킬 기능은 `notes/keep.md`, 풀 문제는 `notes/problems.md`(B1~B7 · R1~R8), 근거는 `notes/gap.md`에 있다.
- 테스트가 「맞다」고 볼 값은 **2022년 원본(태그 `legacy-start` · 원본 가상환경 `.venv`)이 실제로 낸 출력**이다. 업무 규칙으로 계산하지 않는다. 원본의 버그도 기대값이 되며, 표시만 한다.
- 표의 번호(K01…)는 「기능 한 줄 → 테스트 → 테스트 출력에서 그 기능의 한 줄」을 잇는 고리다.

| 이 문서의 절 | 채우는 때 | 채우는 사람 |
|---|---|---|
| 목표 · 완료 기준 · 변경 범위 | 3부 검증 기준(지금) | Claude 초안, 사람이 확정 |
| 유지할 기능 표의 「테스트」 · 「기대값 출처」 칸 | 4부 기능 고정 | feature-tests 스킬(사람이 쓰기 확인 창에서 확인) |
| 완료 기준 표의 「올리기 전 값」 칸 | 4부 기능 고정 뒤, 올리기 직전 | Claude가 재서 채우고 사람이 승인 |
| 완료 기준 표의 「올린 뒤 값」 칸 | 4부 완료 확인 | Claude가 재서 채우고 사람이 직접 다시 본다 |

## 목표

올리기가 끝나면 참이 되는 것(판 번호로 적는다).

| 구성 | 지금(원본 `.venv`) | 목표(새 가상환경 `.venv312`) |
|---|---|---|
| Python | 3.10.22 | 3.12.x |
| Django | 4.0.10 | 6.0.x |
| Wagtail | 2.16.3 | 8.1.x |
| Pillow | 9.5.0 | 10 이상(Wagtail 8.1 요구 범위 안) |
| 의존성 충돌 | — | `pip check` 결과 「No broken requirements found.」 |

- 목표 판으로 한 번에 올린다(CLAUDE.md 「공통 규칙」). 막혀서 판을 나눠 올릴지는 사람이 정하고 `notes/decisions.md`에 적는다.
- 범위는 유저 화면과 외부 연동 API다. 관리 화면(`/admin/`)과 운영 설정(`settings/production.py`, `requirements/production.txt`)은 넣지 않는다.

## 유지할 기능 (기능 중심 테스트: 원본 판과 목표 판에서 모두 통과)

`notes/keep.md`의 한 줄이 테스트 하나다. 「테스트」와 「기대값 출처」 칸은 4부 기능 고정에서 채운다. 「깨질 위험」은 `notes/problems.md`의 R 번호다.

| 번호 | 유지할 기능(사람이 읽는 이름) | 깨질 위험 | 테스트 | 기대값 출처 |
|---|---|---|---|---|
| K01 | `/`를 열면 「Welcome to the Wagtail Bakery!」 제목, 히어로 문구, 버튼이 보인다 | R8 | | |
| K02 | 홈을 내리면 프로모 영역과 추천 섹션이 보인다 | R8 | | |
| K03 | 위 메뉴의 항목을 누르면 해당 화면으로 간다 | — | | |
| K04 | 하위 메뉴가 있는 항목에서 ▾를 누르면 하위 페이지 목록이 펼쳐진다 | — | | |
| K05 | 창을 좁혀 ☰를 누르면 메뉴가 열리고, 다시 누르면 닫힌다 | — | | |
| K06 | 하위 화면에 들어가면 빵 부스러기(상위 경로 링크)가 보인다 | R8 | | |
| K07 | 아무 화면이나 열면 푸터 문구가 보인다 | R8 | | |
| K08 | 없는 주소를 열면 이 사이트의 404 화면이 보인다 | — | | |
| K09 | `/blog/`를 열면 글이 발행일 최신순으로 나온다(제목, 요약, 날짜, 저자) | R5 | | |
| K10 | 블로그 목록에서 태그 단추를 누르면 그 태그의 글만 남고 태그 이름이 보인다 | R3, R6 | | |
| K11 | 없는 태그 주소를 열면 블로그 목록으로 돌아가고 안내 문구가 뜬다 | R6 | | |
| K12 | 블로그 글을 열면 그림, 소개, 저자, 발행일, 본문 블록, 태그 링크가 보인다 | R1, R5, R8 | | |
| K13 | `/breads/`를 열면 빵 카드마다 그림, 이름, 원산지, 종류가 최신 발행순으로 보인다 | R8 | | |
| K14 | 빵이 12개를 넘으면 쪽 넘김이 되고, 잘못된 쪽 번호는 첫 쪽이나 마지막 쪽으로 간다 | — | | |
| K15 | 빵 상세를 열면 그림, 소개, 본문, 원산지, 종류, 재료가 보인다 | R1 | | |
| K16 | `/locations/`를 열면 매장이 이름순으로 그림, 주소와 함께 보인다 | R8 | | |
| K17 | 매장 상세를 열면 요일별 영업시간(쉬는 날은 「Closed」)이 보인다 | — | | |
| K18 | 영업시간 밖이면 「Sorry, this location is currently closed」가 보인다(영업 중이면 없다) | R4 | | |
| K19 | 매장 상세에 주소와 지도(위도·경도)가 보인다 | R1 | | |
| K20 | `/search/?q=bread`를 열면 맞는 블로그, 빵, 매장이 링크로 나온다 | R2 | | |
| K21 | 맞는 결과가 없으면 「No results found」가 보인다 | R2 | | |
| K22 | `/contact-us/`에서 필수 칸을 비우고 보내면 오류가 보이고 감사 화면으로 넘어가지 않는다 | R6 | | |
| K23 | 문의 폼을 채워 보내면 감사 화면이 뜨고 보낸 내용이 저장된다 | R6 | | |
| K24 | 갤러리 화면을 열면 소개와 컬렉션의 그림 목록이 보인다 | R8 | | |
| K25 | `/api/v2/pages/`의 `meta.total_count`와 `items`의 항목 이름과 값이 그대로다 | R6 | | |
| K26 | 올리기 전후 DB의 페이지 수와 이미지 수가 같다 | R1, R7 | | |

- `notes/keep.md`의 「열린 결정」 D1~D5가 정해지지 않은 줄은 테스트를 쓰기 전에 사람이 정한다(특히 K10 순서 = D3, K18 시각 = D4, K04·K05 JS 동작 = D2).

## 완료 기준

사람이 직접 돌릴 명령과 기대하는 결과다. 넷이 모두 참이면 끝이다(교안 1부 완료 조건). 명령은 저장소 맨 위에서 친다.

| 완료 조건 | 명령 또는 확인 | 기대하는 결과 | 올리기 전 값 | 올린 뒤 값 |
|---|---|---|---|---|
| 1. 목표 판으로 돈다 | `.\.venv312\Scripts\python.exe --version` · `.\.venv312\Scripts\python.exe -m pip show wagtail django` · `.\.venv312\Scripts\python.exe -m pip check` | 3.12.x · Wagtail 8.1.x · Django 6.0.x · 충돌 없음 | | |
| | `.\.venv312\Scripts\python.exe manage.py check` · `.\.venv312\Scripts\python.exe manage.py makemigrations --check --dry-run` | 오류 0 · 「No changes detected」 | | |
| 2. 유저 기능이 그대로다 | `.\.venv312\Scripts\python.exe manage.py test` | 모두 OK, 건너뛴 것(skipped) 0, **테스트 수가 기준점과 같다** | | |
| | 기대값이 그대로인지: `git diff --stat <기준점 태그> -- tests/` | 출력 없음 | | |
| | 새 서버(`.\.venv312\Scripts\python.exe manage.py runserver 8040`)에서 교안 1부의 화면 다시 보기 | K01~K24가 원본과 같다(사람이 본다) | | |
| 3. API와 데이터가 그대로다 | 같은 테스트(K25 · K26) | 통과 | | |
| | 페이지 수와 이미지 수 — 원본: `.\.venv\Scripts\python.exe manage.py shell -c "from wagtail.core.models import Page; from wagtail.images.models import Image; print(Page.objects.count(), Image.objects.count())"` · 올린 뒤: 같은 명령을 `.venv312`와 `from wagtail.models import Page`로 | 두 숫자가 올리기 전과 같다 | | |
| 4. 기준점과 결과가 커밋됐다 | `git log --oneline` · `git tag` · `git status` | 기준점 태그와 올린 커밋이 있고, 남은 변경이 없다 | | |

- 결과 값은 명령 출력에서만 옮긴다. 확인하지 못한 줄은 「추측」이라고 쓰고, 사람이 볼 방법을 적는다.
- 목표 전에 멈췄으면 막힌 곳과 해 본 것을 `notes/decisions.md`에 적는다.

## 변경 범위

| 구분 | 파일 · 폴더 | 언제 |
|---|---|---|
| **고칠 파일** | `requirements/base.txt` · `requirements.txt` | 4부 한 번에 올리기(묻고 고친다) |
| | `bakerydemo/settings/base.py` · `bakerydemo/settings/dev.py` | 4부(B2 · B3 · B4 · B6 · C10) |
| | `bakerydemo/urls.py` · `bakerydemo/api.py` | 4부(B3 · B4) |
| | 앱 코드 `bakerydemo/{base,blog,breads,locations,search}/**/*.py` | 4부(B4~B7 · R1) |
| | 기존 마이그레이션 `bakerydemo/*/migrations/*.py` — **import 경로만** | 4부(B4) |
| | 새 마이그레이션 파일(`makemigrations`로 생성) | 4부(R1 · R7) |
| | 템플릿 `bakerydemo/templates/**` — 판 때문에 꼭 필요한 곳만(예: `includes/head.html`의 `fontawesome_css`) | 4부(B2 · R8) |
| | `tests/` · `tests/expected/` | **4부 기능 고정 때 한 번만** 만든다 |
| | `notes/` | 늘(묻지 않고) |
| | `CLAUDE.md`의 실행 명령(`.venv` → `.venv312`) | 4부 완료 확인 |
| **고치지 않을 파일** | `tests/` · `tests/expected/` | 기준점 태그 뒤 |
| | 원본 가상환경 `.venv/` | 언제나 |
| | 실제 DB `bakerydemodb` | 테스트가 모두 통과하고 백업(`..\bakerydemodb.before`)이 있기 전까지 |
| | 태그 `legacy-start` | 언제나 |
| | `docs/`(교안) · `..\setup\` · `..\.tools\` · `..\optional-skills\` | 언제나 |
| | 운영 설정 `bakerydemo/settings/production.py` · `requirements/production.txt` | 이번 범위 밖 |
| | 프런트 JS(`bakerydemo/static/js/`) · 기존 마이그레이션의 필드 · 연산 | 이번 범위 밖 |

## 하지 말 것

- 기준점 태그 뒤 테스트 · 기대값 수정, 테스트 건너뛰기(`skip` · `expectedFailure`), 테스트 삭제
- 원본 가상환경 `.venv`에 설치 · 제거
- 백업 없이 실제 DB에 `migrate`, `migrate --fake`
- `git commit` · `git tag` · `git push` · `git reset --hard` · `git clean`(사람이 한다)
