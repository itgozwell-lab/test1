"""원본에서 기대값을 꺼낸다 — 사람이 4부 기능 고정 때 한 번만 돌린다.

    .\\.venv\\Scripts\\python.exe -m tests.capture_expected <출력 폴더>

- 원본 가상환경(.venv)과 태그 legacy-start의 코드로 돌린다. 판이 다르면 멈춘다.
- 실제 DB(bakerydemodb)는 건드리지 않는다: 별도 테스트 DB를 만들어 쓰고 지운다.
- 출력 폴더는 꼭 적어야 한다(기본값 없음). 기대값 폴더는 tests/expected 다.
"""
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent


def main():
    if len(sys.argv) != 2:
        sys.exit("사용법: python -m tests.capture_expected <출력 폴더>")
    out_dir = Path(sys.argv[1]).resolve()

    sys.path.insert(0, str(REPO_DIR))
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bakerydemo.settings.dev")
    import django

    django.setup()
    import wagtail
    from django.conf import settings
    from django.db import connection, transaction
    from django.test import Client
    from django.test.utils import setup_test_environment, teardown_test_environment

    if not wagtail.__version__.startswith("2.16"):
        sys.exit(f"원본(Wagtail 2.16)에서만 돌린다. 지금 Wagtail {wagtail.__version__}")

    from tests import scenarios
    from tests.snapshot import copy_fixture_media, load_example_data, normalize

    media_root = tempfile.mkdtemp(prefix="bakerydemo-capture-media-")
    settings.MEDIA_ROOT = media_root
    setup_test_environment(debug=False)  # manage.py test와 같게 DEBUG=False
    old_name = connection.creation.create_test_db(verbosity=0, autoclobber=True)
    try:
        copy_fixture_media(media_root)
        load_example_data()
        out_dir.mkdir(parents=True, exist_ok=True)
        for key, scenario in scenarios.SCENARIOS.items():
            with transaction.atomic():
                seen = normalize(scenario(Client()))
                transaction.set_rollback(True)
            with open(out_dir / f"{key}.json", "w", encoding="utf-8") as f:
                json.dump(seen, f, ensure_ascii=False, indent=2, sort_keys=True)
                f.write("\n")
            print(f"{key} 기록")
    finally:
        connection.creation.destroy_test_db(old_name, verbosity=0)
        teardown_test_environment()
        shutil.rmtree(media_root, ignore_errors=True)
    print(f"끝: {len(scenarios.SCENARIOS)}개 → {out_dir}")


if __name__ == "__main__":
    main()
