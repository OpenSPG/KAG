import importlib.util
from pathlib import Path

import pytest

_MODULE_PATH = (
    Path(__file__).resolve().parents[4] / "kag/builder/prompt/default/util.py"
)
_spec = importlib.util.spec_from_file_location("kag_keyunit_util", _MODULE_PATH)
assert _spec is not None and _spec.loader is not None
util = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(util)


def test_load_knowIE_data_preserves_raw_control_characters() -> None:
    respond = '{"Content": "第一行\n第二行", "Knowledge Type": "entity"}'

    parsed = util.load_knowIE_data(respond)

    assert parsed["Content"] == "第一行\n第二行"
    assert parsed["Knowledge Type"] == "entity"


def test_load_knowIE_data_still_rejects_invalid_json() -> None:
    with pytest.raises(ValueError):
        util.load_knowIE_data('{"Content": "bad",}')
