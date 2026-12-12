"""Uji asap: setiap halaman harus dirender tanpa pengecualian."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import pytest
from streamlit.testing.v1 import AppTest

PAGES = ["beranda", "data_protokol", "hasil", "bandingkan", "kebocoran", "ablasi", "lintas", "demo", "metodologi", "referensi"]


def _script(mod: str) -> str:
    return (f"import sys; sys.path.insert(0, r'{ROOT}')\n"
            "from core import ui\nui.setup()\n"
            f"from views import {mod}\n{mod}.render()\n")


@pytest.mark.parametrize("page", PAGES)
def test_page(page):
    at = AppTest.from_string(_script(page), default_timeout=120)
    at.run()
    assert not at.exception, [str(e.value) for e in at.exception]


def test_app_entry():
    at = AppTest.from_file(str(ROOT / "app.py"), default_timeout=120)
    at.run()
    assert not at.exception, [str(e.value) for e in at.exception]
