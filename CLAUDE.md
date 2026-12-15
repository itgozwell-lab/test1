# bakerydemo — 레거시 현대화 챌린지

Wagtail 공식 예제 빵집 사이트의 2022-04-11 원본(태그 `legacy-start`)을 현행 판으로 올린다.

| 목표 | 지킬 것 | 풀 문제 |
|---|---|---|
| Wagtail 8.1 · Django 6 · Python 3.12 | `notes/request.md`(유지할 기능) · 자세히는 `notes/keep.md` | `notes/problems.md` |

- 범위는 유저 화면과 외부 연동 API(`/api/v2/pages/`)다. 관리 화면(`/admin/`)은 넣지 않는다.

## 폴더

| 폴더 | 역할 | Claude 권한 |
|---|---|---|
| `notes/` | 기록: 요청 · 지킬 기능 · 차이 분석 · 문제 · 판단(`decisions.md`) | 묻지 않고 쓴다 |
| `tests/expected/` | 원본이 실제로 낸 출력(기대값) | 고치지 않는다 |
| `tests/` | 기능 중심 테스트 | 테스트를 만들 때만 쓴다 |
| `requirements/` | 의존성 | 물은 뒤 고친다 |
| `.claude/` | 권한 · 스킬 | 물은 뒤 고친다 |
| `bakerydemo/` | 앱 코드 | 고칠 때마다 묻는다 |
| `docs/` | 교안(git 무시) | 고치지 않는다 |

## 실행 환경

가상환경을 활성화하지 않고 앱 Python을 경로로 부른다. 명령은 저장소 맨 위(`modernize\bakerydemo`)에서 PowerShell 표기로 친다.

- 앱 Python: `.\.venv\Scripts\python.exe`
- 서버: `.\.venv\Scripts\python.exe manage.py runserver 8040` → http://127.0.0.1:8040/
- 테스트: `.\.venv\Scripts\python.exe manage.py test`
- 점검: `.\.venv\Scripts\python.exe manage.py check`
- 답과 보고는 한국어로 쓴다.

## 보고 형식

1. 결론 한 줄
2. 근거가 있는 표: 항목 | 결과 | 근거(파일:줄 또는 명령 출력)
3. 내가 판단할 것

- 직접 확인하지 못한 것은 「추측」이라고 쓴다.

## 공통 규칙

- 목표 판으로 한 번에 올린다.
- 테스트가 실패하면 테스트와 기대값은 그대로 두고 멈춘 뒤 보고한다.
- 커밋과 태그는 참여자가 한다. 요청받지 않으면 `git commit` · `git tag`를 하지 않는다.
- 모호하거나 지시가 서로 어긋나면 진행하지 말고 묻는다.
