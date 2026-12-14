from agent.environment import NOT_FOUND, lookup_test_technique


def test_existing_technique():
    assert lookup_test_technique("decision-table").startswith("decision-table:")


def test_name_is_normalized():
    assert lookup_test_technique(" Boundary_Value Analysis ").startswith(
        "boundary-value-analysis:"
    )


def test_unknown_technique():
    assert lookup_test_technique("exploratory-testing").startswith(NOT_FOUND)
