"""기능 중심 테스트의 공용 부품 — 판(Wagtail 2.16 · 8.1)에 따라 달라지는 import를 쓰지 않는다.

- 모델은 `django.apps.apps.get_model`로만 부른다(`wagtail.core.models` · `wagtail.models`를 import하지 않는다).
- 화면은 유저가 보는 글 · 순서 · 링크만 꺼낸다. 영역은 ARIA 랜드마크(role · aria-label)로 나눈다.
- 이 파일은 기대값을 읽기만 한다. 기대값을 쓰는 것은 `capture_expected.py`(사람이 돌린다)뿐이다.
"""
import io
import json
import os
import re
import shutil
import tempfile
from datetime import datetime as _datetime
from html.parser import HTMLParser
from pathlib import Path
from unittest import mock
from urllib.parse import urlsplit

from django.apps import apps
from django.core.management import call_command

REPO_DIR = Path(__file__).resolve().parent.parent
FIXTURE_DIR = REPO_DIR / "bakerydemo" / "base" / "fixtures"
EXPECTED_DIR = Path(__file__).resolve().parent / "expected"

# ---------------------------------------------------------------- 데이터


def copy_fixture_media(media_root):
    """원본 서버와 같은 예제 그림 파일을 media_root로 복사한다(load_initial_data와 같은 일)."""
    shutil.copytree(FIXTURE_DIR / "media", media_root, dirs_exist_ok=True)


def load_example_data():
    """원본 서버와 같은 예제 데이터(base/fixtures/bakerydemo.json)를 넣는다.

    - 검색 기록(wagtailsearch.*)은 뺀다: 유저 화면 기능이 아니고, Wagtail 5.0에서 모델이 옮겨졌다.
    - Wagtail이 설치 때 만드는 기본 Site · Page는 load_initial_data처럼 지운다.
    - 검색 색인을 만든다(검색 화면용).
    """
    with open(FIXTURE_DIR / "bakerydemo.json", encoding="utf-8") as f:
        objects = [o for o in json.load(f) if not o["model"].startswith("wagtailsearch.")]
    fd, path = tempfile.mkstemp(suffix=".json")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(objects, f)
        call_command("loaddata", path, verbosity=0)
    finally:
        os.remove(path)

    Site = apps.get_model("wagtailcore", "Site")
    Page = apps.get_model("wagtailcore", "Page")
    Site.objects.filter(hostname="localhost").delete()
    for page in Page.objects.filter(title="Welcome to your new Wagtail site!"):
        page.delete()
    call_command("update_index", stdout=io.StringIO(), stderr=io.StringIO())


def page_model(app_label, model_name):
    return apps.get_model(app_label, model_name)


def page_at(url_path):
    """url_path(예: /home/breads/)의 페이지를 구체 모델로 돌려준다."""
    return page_model("wagtailcore", "Page").objects.get(url_path=url_path).specific


# ---------------------------------------------------------------- 시각 고정


class _FrozenDatetime(_datetime):
    frozen = None

    @classmethod
    def now(cls, tz=None):
        return cls.frozen


def frozen_location_time(year, month, day, hour, minute=0):
    """매장 영업 상태(locations.models의 datetime.now)를 이 시각으로 고정한다."""
    frozen = _FrozenDatetime(year, month, day, hour, minute)
    _FrozenDatetime.frozen = frozen
    return mock.patch("bakerydemo.locations.models.datetime", _FrozenDatetime)


# ---------------------------------------------------------------- 화면 읽기

_VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
_SKIP = {"script", "style", "head", "noscript", "svg"}


def _region_of(attrs):
    role = attrs.get("role")
    label = attrs.get("aria-label")
    if label == "Primary site navigation":
        return "nav"
    if label == "breadcrumb":
        return "breadcrumb"
    if role == "banner":
        return "banner"
    if role == "main":
        return "main"
    if role == "contentinfo":
        return "footer"
    if role == "alert":
        return "alert"
    return None


def _keep_href(href):
    if not href or href == "#" or href.startswith("javascript:"):
        return False
    path = urlsplit(href).path
    return not (path.startswith("/static/") or path.startswith("/media/"))


class _PageReader(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []  # (tag, region or None, skip)
        self.regions = {}
        self.ids = set()
        self.toggles = []
        self._link = None

    def _region(self):
        for _, region, _ in reversed(self.stack):
            if region:
                return region
        return "other"

    def _skipping(self):
        return any(skip for _, _, skip in self.stack)

    def _bucket(self):
        return self.regions.setdefault(self._region(), {"lines": [], "links": [], "images": 0})

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "button" and attrs.get("data-target"):
            self.toggles.append({"label": attrs.get("aria-label"), "target": attrs["data-target"]})
        if not self._skipping():
            if tag == "img" or "background-image" in (attrs.get("style") or ""):
                self._bucket()["images"] += 1
            if tag == "a":
                self._link = {"href": attrs.get("href"), "text": [], "bucket": self._bucket()}
        if tag not in _VOID:
            self.stack.append((tag, _region_of(attrs), tag in _SKIP))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in _VOID and self.stack and self.stack[-1][0] == tag:
            self.stack.pop()

    def handle_endtag(self, tag):
        if tag == "a" and self._link is not None:
            link = self._link
            self._link = None
            if _keep_href(link["href"]):
                link["bucket"]["links"].append([" ".join(" ".join(link["text"]).split()), link["href"]])
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        if self._skipping():
            return
        text = " ".join(data.split())
        if not text:
            return
        self._bucket()["lines"].append(text)
        if self._link is not None:
            self._link["text"].append(text)


def read_page(response):
    """응답에서 유저가 보는 것만 꺼낸다: 상태, 최종 주소, 영역별 글 · 링크 · 그림 수."""
    reader = _PageReader()
    reader.feed(response.content.decode(response.charset or "utf-8"))
    chain = getattr(response, "redirect_chain", None) or []
    return {
        "status": response.status_code,
        "final_path": urlsplit(chain[-1][0]).path if chain else None,
        "regions": reader.regions,
        "toggles": [dict(t, target_exists=t["target"].lstrip("#") in reader.ids) for t in reader.toggles],
        "map_points": re.findall(r"\b(lat|lng)\s*:\s*(-?\d+(?:\.\d+)?)", response.content.decode(response.charset or "utf-8")),
    }


def region(page, name):
    return page["regions"].get(name, {"lines": [], "links": [], "images": 0})


# ---------------------------------------------------------------- 기대값


def expected_path(name):
    return EXPECTED_DIR / f"{name}.json"


def load_expected(name):
    path = expected_path(name)
    if not path.exists():
        raise AssertionError(
            f"기대값 파일이 없다: {path.relative_to(REPO_DIR)} — 원본(.venv · legacy-start)에서 capture_expected.py로 먼저 만든다"
        )
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize(value):
    """JSON으로 한 번 오간 꼴로 맞춘다(튜플 → 리스트 등)."""
    return json.loads(json.dumps(value, ensure_ascii=False))
