import pathlib
import re

REPO = pathlib.Path(__file__).parent.parent
LOGIN_JS = (REPO / 'static' / 'login.js').read_text(encoding='utf-8')


def test_login_probe_uses_mount_relative_health_url():
    assert "new URL('health', document.baseURI || window.location.href).href" in LOGIN_JS


def test_login_probe_keeps_same_origin_credentials():
    m = re.search(r"function probe\(\) \{.*?fetch\((.*?)\)\s*\.then", LOGIN_JS, re.DOTALL)
    assert m, 'probe() fetch call not found in static/login.js'
    call = m.group(0)
    assert "credentials: 'include'" in call
    assert "credentials: 'omit'" not in call
