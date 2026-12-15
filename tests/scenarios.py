"""지킬 기능(notes/keep.md) 한 줄 = 시나리오 하나.

시나리오는 유저가 하는 일을 테스트 클라이언트로 하고, 유저가 보는 결과(글 · 순서 · 링크)를 돌려준다.
같은 시나리오를 원본에서 돌려 기대값을 만들고(capture_expected.py), 테스트에서 돌려 기대값과 견준다.
「BUG」 표시는 원본의 버그다. 고치지 않고 지금 동작을 그대로 지킨다.
"""
from datetime import datetime, timezone
from urllib.parse import quote

from django.core import mail

from .snapshot import frozen_location_time, page_at, page_model, read_page, region

# 매장 영업 상태를 볼 고정 시각(2024-01-01은 월요일, 2024-01-02는 화요일)
MONDAY_OPEN = (2024, 1, 1, 10, 0)
MONDAY_CLOSED = (2024, 1, 1, 20, 0)
TUESDAY_OPEN = (2024, 1, 2, 10, 0)


def _get(client, path, **kwargs):
    return read_page(client.get(path, **kwargs))


def k01_home_title_hero(client):
    page = _get(client, "/")
    main = region(page, "main")
    return {"status": page["status"], "first_lines": main["lines"][:3], "first_link": main["links"][:1]}


def k02_home_promo_sections(client):
    page = _get(client, "/")
    main = region(page, "main")
    return {"lines": main["lines"][3:], "links": main["links"][1:], "images": main["images"]}


def k03_top_menu(client):
    menu = region(_get(client, "/"), "nav")["links"]
    visits = []
    for text, href in menu:
        page = _get(client, href, follow=True)
        visits.append({"menu": text, "href": href, "status": page["status"], "title": region(page, "main")["lines"][:1]})
    return {"menu": menu, "visits": visits}


def k04_submenu(client):
    # 예제 데이터에는 하위 메뉴가 없다 → 이 시나리오 안에서만 빵 둘을 「메뉴에 표시」로 바꾼다
    page_model("wagtailcore", "Page").objects.filter(
        url_path__in=["/home/breads/anpan/", "/home/breads/bagel/"]
    ).update(show_in_menus=True)
    return {"menu": region(_get(client, "/"), "nav")}


def k05_mobile_menu_toggle(client):
    # 열고 닫는 동작은 JS(jQuery · bootstrap.js)라 서버 테스트 밖이다 — 단추와 단추가 여는 메뉴가 있는지만 본다
    page = _get(client, "/")
    return {"banner_lines": region(page, "banner")["lines"], "toggles": page["toggles"]}


def k06_breadcrumbs(client):
    result = {}
    with frozen_location_time(*MONDAY_OPEN):
        for path in ["/breads/anpan/", "/blog/wild-yeast/", "/locations/new-york/"]:
            result[path] = region(_get(client, path), "breadcrumb")
    return result


def k07_footer(client):
    return {path: region(_get(client, path), "footer") for path in ["/", "/blog/"]}


def k08_404(client):
    page = _get(client, "/nope-x/")
    return {"status": page["status"], "main": region(page, "main"), "other": region(page, "other")["lines"]}


def k09_blog_list(client):
    page = _get(client, "/blog/")
    return {"status": page["status"], "main": region(page, "main")}


def k10_blog_tag_filter(client):
    # BUG(원본): 태그 화면(get_posts)에 정렬이 없다(blog/models.py:206-210). 지금 순서를 그대로 지킨다(keep.md D3)
    index_links = region(_get(client, "/blog/"), "main")["links"]
    href = next(h for t, h in index_links if t == "yeast")
    page = _get(client, href, follow=True)
    return {"tag_href": href, "status": page["status"], "final_path": page["final_path"], "main": region(page, "main")}


def k11_unknown_tag(client):
    page = _get(client, quote("/blog/tags/없는태그/"), follow=True)
    return {
        "status": page["status"],
        "final_path": page["final_path"],
        "alert": region(page, "alert")["lines"],
        "title": region(page, "main")["lines"][:1],
    }


def k12_blog_post(client):
    page = _get(client, "/blog/wild-yeast/")
    return {"status": page["status"], "main": region(page, "main")}


def k13_bread_list(client):
    page = _get(client, "/breads/")
    return {"status": page["status"], "main": region(page, "main")}


def _add_breads(count, start):
    # 예제 빵은 11개라 12개씩 나누는 쪽 넘김이 생기지 않는다 → 이 시나리오 안에서만 빵을 더한다(가장 오래된 발행일)
    BreadPage = page_model("breads", "BreadPage")
    parent = page_at("/home/breads/")
    for n in range(start, start + count):
        parent.add_child(instance=BreadPage(
            title=f"Test Bread {n}", slug=f"test-bread-{n}", live=True,
            first_published_at=datetime(2018, 1, n, tzinfo=timezone.utc),
        ))


def k14_bread_pagination(client):
    # BUG(원본): 쪽 넘김 표시 조건이 「빵이 2개 이상」이다(breads_index_page.html의 paginator.count > 1)
    result = {}
    _add_breads(1, 12)  # 12개: 한 쪽에 모두
    result["12 breads"] = region(_get(client, "/breads/"), "main")
    _add_breads(1, 13)  # 13개: 두 쪽
    for query in ["?page=1", "?page=2", "?page=99", "?page=abc"]:
        result["13 breads " + query] = region(_get(client, "/breads/" + query), "main")
    return result


def k15_bread_detail(client):
    result = {"as example data": region(_get(client, "/breads/anpan/"), "main")}
    # 예제 빵에는 재료가 없다 → 이 시나리오 안에서만 재료 둘(Yeast · Flour)을 넣고 다시 본다
    bread = page_at("/home/breads/anpan/")
    Ingredient = page_model("breads", "BreadIngredient")
    bread.ingredients.set(Ingredient.objects.filter(name__in=["Yeast", "Flour"]))
    bread.save()
    page = _get(client, "/breads/anpan/")
    result["with 2 ingredients"] = region(page, "main")
    result["status"] = page["status"]
    return result


def k16_location_list(client):
    page = _get(client, "/locations/")
    return {"status": page["status"], "main": region(page, "main")}


def k17_opening_hours(client):
    with frozen_location_time(*MONDAY_OPEN):
        page = _get(client, "/locations/new-york/")
    return {"status": page["status"], "main": region(page, "main")["lines"]}


CLOSED_TEXT = "Sorry, this location is currently closed"


def k18_open_status(client):
    # BUG(원본): 오늘 요일을 strftime('%a')로 만들어(TUE · THU) 저장값(TUES · THUR)과 견준다
    #            → 화 · 목은 영업시간 안에도 늘 「closed」로 보인다(locations/models.py:185-197)
    result = {}
    for name, when in [("mon 10:00", MONDAY_OPEN), ("mon 20:00", MONDAY_CLOSED), ("tue 10:00", TUESDAY_OPEN)]:
        with frozen_location_time(*when):
            lines = region(_get(client, "/locations/new-york/"), "main")["lines"]
        result[name] = CLOSED_TEXT in lines
    return result


def k19_address_map(client):
    with frozen_location_time(*MONDAY_OPEN):
        page = _get(client, "/locations/new-york/")
    lines = region(page, "main")["lines"]
    address = lines[lines.index("Address"):] if "Address" in lines else []
    return {"address": address, "map_points": page["map_points"]}


def k20_search(client):
    # 결과 순서는 원본도 정렬이 없다(search/views.py:24-34) — 지금 순서를 그대로 지킨다
    page = _get(client, "/search/?q=bread")
    return {"status": page["status"], "main": region(page, "main")}


def k21_search_no_results(client):
    page = _get(client, "/search/?q=xyzzy")
    return {"status": page["status"], "main": region(page, "main")["lines"]}


def _submissions():
    return page_model("wagtailforms", "FormSubmission").objects.count()


def k22_contact_required(client):
    before = _submissions()
    page = read_page(client.post("/contact-us/", {}))
    return {"status": page["status"], "main": region(page, "main")["lines"], "saved": _submissions() - before}


CONTACT_INPUT = {
    "subject": "Test subject",
    "your_name": "Kim",
    "your_email": "kim@example.com",
    "purpose": "Question",
    "body": "Hello bakery",
}


def k23_contact_thanks(client):
    before = _submissions()
    mail.outbox = []
    page = read_page(client.post("/contact-us/", CONTACT_INPUT))
    last = page_model("wagtailforms", "FormSubmission").objects.order_by("-pk").first()
    data = last.get_data() if hasattr(last, "get_data") else {}
    return {
        "status": page["status"],
        "main": region(page, "main")["lines"],
        "saved": _submissions() - before,
        "saved_values": {k: data.get(k) for k in CONTACT_INPUT},
        "mails": [{"subject": m.subject, "to": m.to} for m in mail.outbox],
    }


def k24_gallery(client):
    page = _get(client, "/gallery/")
    return {"status": page["status"], "main": region(page, "main")}


def k25_api_pages(client):
    result = {}
    for path in ["/api/v2/pages/", "/api/v2/pages/?type=blog.BlogPage&fields=*", "/api/v2/pages/62/"]:
        response = client.get(path)
        result[path] = {"status": response.status_code, "json": response.json()}
    return result


def k26_data_counts(client):
    return {
        "pages": page_model("wagtailcore", "Page").objects.count(),
        "images": page_model("wagtailimages", "Image").objects.count(),
    }


SCENARIOS = {
    "K01": k01_home_title_hero,
    "K02": k02_home_promo_sections,
    "K03": k03_top_menu,
    "K04": k04_submenu,
    "K05": k05_mobile_menu_toggle,
    "K06": k06_breadcrumbs,
    "K07": k07_footer,
    "K08": k08_404,
    "K09": k09_blog_list,
    "K10": k10_blog_tag_filter,
    "K11": k11_unknown_tag,
    "K12": k12_blog_post,
    "K13": k13_bread_list,
    "K14": k14_bread_pagination,
    "K15": k15_bread_detail,
    "K16": k16_location_list,
    "K17": k17_opening_hours,
    "K18": k18_open_status,
    "K19": k19_address_map,
    "K20": k20_search,
    "K21": k21_search_no_results,
    "K22": k22_contact_required,
    "K23": k23_contact_thanks,
    "K24": k24_gallery,
    "K25": k25_api_pages,
    "K26": k26_data_counts,
}
