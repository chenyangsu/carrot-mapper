from types import SimpleNamespace

import pytest
from libs.utils import validate_params_auto_mapping


def _validate(trigger_reuse_concepts):
    conf = {
        "scan_report_id": 1,
        "table_id": 2,
        "person_id_field": 3,
        "date_event_field": 4,
        "parent_dataset_id": 5,
        "trigger_reuse_concepts": trigger_reuse_concepts,
    }
    return validate_params_auto_mapping(dag_run=SimpleNamespace(conf=conf))


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("true", True),
        ("True", True),
        ("false", False),
        ("FALSE", False),
        (True, True),
        (False, False),
    ],
)
def test_trigger_reuse_concepts_is_parsed_as_a_boolean(value, expected):
    assert _validate(value)["trigger_reuse_concepts"] is expected


def test_trigger_reuse_concepts_rejects_other_strings():
    with pytest.raises(ValueError, match="Must be a boolean"):
        _validate("no")
