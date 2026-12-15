"""기능 중심 테스트 — notes/keep.md 한 줄 = 테스트 하나.

기대값은 2022년 원본(태그 legacy-start · .venv)이 실제로 낸 출력이다(tests/expected/K??.json).
이 파일은 기대값을 읽기만 한다. 테스트와 기대값은 기준점 태그 뒤 고치지 않는다.
"""
import shutil
import tempfile

from django.test import TestCase, override_settings

from . import scenarios
from .snapshot import copy_fixture_media, load_example_data, load_expected, normalize

MEDIA_ROOT = tempfile.mkdtemp(prefix="bakerydemo-test-media-")


@override_settings(MEDIA_ROOT=MEDIA_ROOT)
class FeatureTests(TestCase):
    maxDiff = None

    @classmethod
    def setUpTestData(cls):
        copy_fixture_media(MEDIA_ROOT)
        load_example_data()

    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(MEDIA_ROOT, ignore_errors=True)

    def check(self, key):
        seen = normalize(scenarios.SCENARIOS[key](self.client))
        self.assertEqual(seen, load_expected(key), f"{key}: 원본 출력과 다르다")

    # 기능: 홈 제목 · 히어로 문구 · 버튼 (K01)
    def test_k01_home_title_hero(self):
        self.check("K01")

    # 기능: 홈의 프로모 영역과 추천 섹션 (K02)
    def test_k02_home_promo_sections(self):
        self.check("K02")

    # 기능: 위 메뉴로 모든 1단계 화면에 간다 (K03)
    def test_k03_top_menu(self):
        self.check("K03")

    # 기능: 하위 메뉴가 있는 항목의 하위 페이지 목록 (K04)
    def test_k04_submenu(self):
        self.check("K04")

    # 기능: 좁은 화면의 ☰ 단추와 단추가 여는 메뉴 (K05) — 열고 닫는 JS 동작은 서버 테스트 밖(keep.md D2)
    def test_k05_mobile_menu_toggle(self):
        self.check("K05")

    # 기능: 빵 부스러기 (K06)
    def test_k06_breadcrumbs(self):
        self.check("K06")

    # 기능: 푸터 문구 (K07)
    def test_k07_footer(self):
        self.check("K07")

    # 기능: 없는 주소의 404 화면 (K08)
    def test_k08_404(self):
        self.check("K08")

    # 기능: 블로그 목록이 발행일 최신순이다 (K09)
    def test_k09_blog_list(self):
        self.check("K09")

    # 기능: 태그를 누르면 그 태그의 글만 남는다 (K10) — BUG(원본): 태그 화면에 정렬이 없다, 지금 순서를 지킨다
    def test_k10_blog_tag_filter(self):
        self.check("K10")

    # 기능: 없는 태그 주소는 블로그 목록으로 돌아가고 안내가 뜬다 (K11)
    def test_k11_unknown_tag(self):
        self.check("K11")

    # 기능: 블로그 글 화면 (K12)
    def test_k12_blog_post(self):
        self.check("K12")

    # 기능: 빵 목록의 원산지와 종류 (K13)
    def test_k13_bread_list(self):
        self.check("K13")

    # 기능: 빵 쪽 넘김(12개 · 13개, 잘못된 쪽 번호) (K14) — BUG(원본): 쪽 넘김이 빵 2개 이상이면 보인다
    def test_k14_bread_pagination(self):
        self.check("K14")

    # 기능: 빵 상세 (K15)
    def test_k15_bread_detail(self):
        self.check("K15")

    # 기능: 매장 목록 이름순 (K16)
    def test_k16_location_list(self):
        self.check("K16")

    # 기능: 매장의 요일별 영업시간 (K17) — 시각 고정
    def test_k17_opening_hours(self):
        self.check("K17")

    # 기능: 영업 상태 문구 (K18) — 시각 고정 · BUG(원본): 화 · 목은 늘 「closed」
    def test_k18_open_status(self):
        self.check("K18")

    # 기능: 매장 주소와 지도 위치 (K19)
    def test_k19_address_map(self):
        self.check("K19")

    # 기능: 검색하면 맞는 글 · 빵 · 매장이 나온다 (K20)
    def test_k20_search(self):
        self.check("K20")

    # 기능: 결과가 없으면 「No results found」 (K21)
    def test_k21_search_no_results(self):
        self.check("K21")

    # 기능: 문의 필수 칸을 비우면 오류가 보인다 (K22)
    def test_k22_contact_required(self):
        self.check("K22")

    # 기능: 문의를 보내면 감사 화면이 뜨고 저장된다 (K23)
    def test_k23_contact_thanks(self):
        self.check("K23")

    # 기능: 갤러리 (K24)
    def test_k24_gallery(self):
        self.check("K24")

    # 기능: 외부 연동 API /api/v2/pages/ (K25)
    def test_k25_api_pages(self):
        self.check("K25")

    # 기능: 페이지와 이미지 수 (K26) — 실제 DB의 전후 비교는 harness/CONTRACT.md 완료 기준 3
    def test_k26_data_counts(self):
        self.check("K26")
