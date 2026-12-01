from django import VERSION as DJANGO_VERSION
from django import get_version

try:
    # if in py2
    from urllib import quote as urllib_quote

    PY2_VERSION = True
except ImportError:
    # else (aka in py3)
    from urllib.parse import quote as urllib_quote  # noqa: F401

    PY2_VERSION = False


django_version = get_version()


DJANGO_ONE_SIX = (1, 5, 12) < DJANGO_VERSION[:3] < (1, 7, 0)
