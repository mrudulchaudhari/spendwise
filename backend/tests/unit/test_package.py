import re

import spendwise


def test_version_is_semantic() -> None:
    assert re.fullmatch(r"\d+\.\d+\.\d+", spendwise.__version__)
