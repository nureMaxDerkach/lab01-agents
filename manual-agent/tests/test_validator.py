import pytest
from agent.errors import DecisionError
from agent.validator import validate_decision


def test_valid_lookup():
    validate_decision(
        {"action": "lookup_test_technique", "arguments": {"name": "pairwise-testing"}}
    )


@pytest.mark.parametrize(
    "decision",
    [
        {"action": "delete_files", "arguments": {}},
        {"action": "lookup_test_technique", "arguments": {}},
        {"action": "lookup_test_technique", "arguments": {"name": 42}},
        {"action": "finish"},
    ],
)
def test_invalid_decisions(decision):
    with pytest.raises(DecisionError):
        validate_decision(decision)
