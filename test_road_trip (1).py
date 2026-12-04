import pytest

from road_trip_functions import (
    add_stop,
    calculate_food_budget,
    calculate_fuel_cost,
    calculate_route_distance,
    compare_budget,
    create_sample_itinerary,
    load_trip,
    remove_stop,
    save_trip,
    split_expenses,
    calculate_lodging_cost,
    calculate_trip_total,
    format_trip_summary,
)


def test_sample_route_includes_big_sur_in_correct_order():
    route = create_sample_itinerary()
    assert route.index("Monterey") < route.index("Big Sur")
    assert route.index("Big Sur") < route.index("San Luis Obispo")


def test_add_and_remove_stop_without_changing_original():
    original = ["Monterey", "Big Sur", "San Luis Obispo"]
    updated = add_stop(original, "Santa Cruz", position=1)
    assert updated == ["Monterey", "Santa Cruz", "Big Sur", "San Luis Obispo"]
    assert original == ["Monterey", "Big Sur", "San Luis Obispo"]
    assert remove_stop(updated, "Santa Cruz") == original


def test_route_distance_and_fuel_cost():
    distances = {"A -> B": 100, "B -> C": 150}
    assert calculate_route_distance(distances) == 250
    assert calculate_fuel_cost(250, 25, 5) == pytest.approx(50)


def test_food_budget_and_split():
    assert calculate_food_budget(40, 3, 5) == 600
    assert split_expenses(600, 3) == 200


def test_budget_comparison():
    result = compare_budget(850, 1000)
    assert result["within_budget"] is True
    assert result["remaining"] == 150


def test_invalid_values_raise_errors():
    with pytest.raises(ValueError):
        calculate_fuel_cost(100, 0, 5)
    with pytest.raises(ValueError):
        add_stop(["Big Sur"], "Big Sur")


def test_save_and_load_trip(tmp_path):
    trip = {"itinerary": ["Monterey", "Big Sur"], "total": 250.0}
    filename = tmp_path / "trip.json"
    save_trip(trip, filename)
    assert load_trip(filename) == trip


def test_lodging_cost():
    assert calculate_lodging_cost(150, 2, 1) == 300


def test_calculate_trip_total():
    expenses = {
        "fuel": 100,
        "lodging": 300,
        "food": 200
    }
    assert calculate_trip_total(expenses) == 600


def test_format_trip_summary():
    itinerary = ["Monterey", "Big Sur", "San Diego"]
    expenses = {"fuel": 100, "food": 200}

    summary = format_trip_summary(itinerary, expenses, 2)

    assert "Monterey" in summary
    assert "Big Sur" in summary
    assert "San Diego" in summary
    assert "Total: $300.00" in summary
    assert "Per traveler: $150.00" in summary
