import pytest
from calculator import calc_delivery, calculate, format_result


@pytest.mark.parametrize(
    "payload, expected",
    [
        ({"distance": 5, "weight": 0.5, "type": "standard"}, 300.00),
        ({"distance": 25, "weight": 3, "type": "express"}, 675.00),
        (
            {
                "distance": 150,
                "weight": 25,
                "type": "same_day",
                "fragile": True,
                "value": 10000,
            },
            2850.00,
        ),
        ({"distance": 10, "weight": 1, "type": "standard"}, 300.00),
        ({"distance": 50, "weight": 5, "type": "standard"}, 450.00),
        ({"distance": 100, "weight": 20, "type": "standard"}, 800.00),
        ({"distance": 0, "weight": 0, "type": "standard"}, 300.00),
    ],
)
def test_reference_table_examples(payload, expected):
    assert calc_delivery(payload) == expected


def test_insurance_cap():
    data = {"distance": 10, "weight": 1, "value": 100000}
    assert calc_delivery(data) == 700.00


def test_unknown_delivery_type_fallbacks_to_standard():
    data = {"distance": 50, "weight": 5, "type": "unknown_tariff"}
    assert calc_delivery(data) == 450.00


@pytest.mark.parametrize(
    "invalid_input",
    [
        None,
        "invalid_string",
        [],
        {"distance": 10},
        {"weight": 5},
        {"distance": -1, "weight": 5},
        {"distance": 10, "weight": -0.5},
        {"distance": "10", "weight": 5},
        {"distance": True, "weight": 5},
    ],
)
def test_validation_returns_none(invalid_input):
    assert calc_delivery(invalid_input) is None


def test_backward_compatibility_helpers():
    data = {"distance": 50, "weight": 5}
    assert calculate(data) == 450.00
    assert format_result(450.0) == "450.0 rub"
    assert format_result(None) == "error: invalid input"