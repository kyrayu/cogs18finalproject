"""Reusable functions for the California RoadTrip Planner."""

import json


def create_sample_itinerary():
    """Return the sample California coastal route.

    Returns
    -------
    list of str
        Destinations in travel order.
    """
    return [
        "Crescent City",
        "Redwood National and State Parks",
        "Glass Beach (Fort Bragg)",
        "Mendocino",
        "San Francisco",
        "Monterey",
        "Big Sur",
        "San Luis Obispo",
        "Solvang",
        "Santa Barbara",
        "Los Angeles",
        "Orange County",
        "San Diego",
    ]


def add_stop(itinerary, stop, position=None):
    """Return a copy of an itinerary with a destination added.

    Parameters
    ----------
    itinerary : list of str
        Existing destinations in travel order.
    stop : str
        Destination to add.
    position : int or None, optional
        Zero-based insertion index. If None, add to the end.

    Returns
    -------
    list of str
        Updated itinerary.

    Raises
    ------
    ValueError
        If the stop is blank, already present, or position is invalid.
    """
    if not isinstance(stop, str) or not stop.strip():
        raise ValueError("Stop must be a non-empty string.")
    if stop in itinerary:
        raise ValueError("That stop is already in the itinerary.")

    updated = itinerary.copy()
    if position is None:
        updated.append(stop.strip())
    else:
        if not isinstance(position, int) or position < 0 or position > len(updated):
            raise ValueError("Position must be an integer within the itinerary.")
        updated.insert(position, stop.strip())
    return updated


def remove_stop(itinerary, stop):
    """Return a copy of an itinerary with the selected destination removed.

    Parameters
    ----------
    itinerary : list of str
        Existing destinations.
    stop : str
        Destination to remove.

    Returns
    -------
    list of str
        Updated itinerary.

    Raises
    ------
    ValueError
        If the destination is not in the itinerary.
    """
    if stop not in itinerary:
        raise ValueError("That stop is not in the itinerary.")
    updated = itinerary.copy()
    updated.remove(stop)
    return updated


def calculate_route_distance(distance_estimates):
    """Add user-entered distances for all route legs.

    Parameters
    ----------
    distance_estimates : dict
        Mapping of route-leg names to distances in miles.

    Returns
    -------
    float
        Total estimated distance in miles.

    Raises
    ------
    ValueError
        If a distance is negative.
    """
    total = 0.0
    for miles in distance_estimates.values():
        if miles < 0:
            raise ValueError("Distances cannot be negative.")
        total += float(miles)
    return total


def calculate_fuel_cost(total_miles, mpg, gas_price):
    """Estimate fuel cost from distance, fuel efficiency, and gas price.

    Parameters
    ----------
    total_miles : float
        Total estimated distance in miles.
    mpg : float
        Vehicle fuel efficiency in miles per gallon.
    gas_price : float
        Estimated price per gallon in dollars.

    Returns
    -------
    float
        Estimated fuel cost in dollars.

    Raises
    ------
    ValueError
        If miles or gas price are negative, or MPG is not positive.
    """
    if total_miles < 0 or gas_price < 0 or mpg <= 0:
        raise ValueError("Miles and gas price must be non-negative; MPG must be positive.")
    return (total_miles / mpg) * gas_price


def calculate_lodging_cost(nightly_rate, nights, rooms):
    """Estimate the total lodging expense.

    Parameters
    ----------
    nightly_rate : float
        Cost per room per night in dollars.
    nights : int
        Number of nights.
    rooms : int
        Number of rooms.

    Returns
    -------
    float
        Estimated lodging cost in dollars.
    """
    if nightly_rate < 0 or nights < 0 or rooms < 0:
        raise ValueError("Lodging inputs cannot be negative.")
    return nightly_rate * nights * rooms


def calculate_food_budget(daily_food, travelers, trip_days):
    """Estimate the total food budget for all travelers.

    Parameters
    ----------
    daily_food : float
        Food cost per traveler per day in dollars.
    travelers : int
        Number of travelers.
    trip_days : int
        Number of trip days.

    Returns
    -------
    float
        Estimated food budget in dollars.
    """
    if daily_food < 0 or travelers <= 0 or trip_days < 0:
        raise ValueError("Food cost and trip days must be non-negative; travelers must be positive.")
    return daily_food * travelers * trip_days


def calculate_trip_total(expenses):
    """Calculate the sum of expense categories.

    Parameters
    ----------
    expenses : dict
        Expense names mapped to dollar amounts.

    Returns
    -------
    float
        Total expenses in dollars.
    """
    if any(amount < 0 for amount in expenses.values()):
        raise ValueError("Expenses cannot be negative.")
    return sum(float(amount) for amount in expenses.values())


def split_expenses(total, travelers):
    """Calculate the equal per-person share of a trip total.

    Parameters
    ----------
    total : float
        Total shared expense in dollars.
    travelers : int
        Number of travelers.

    Returns
    -------
    float
        Cost per traveler in dollars.
    """
    if total < 0 or travelers <= 0:
        raise ValueError("Total must be non-negative and travelers must be positive.")
    return total / travelers


def compare_budget(total, budget):
    """Compare an estimated trip total with a user-entered budget.

    Parameters
    ----------
    total : float
        Estimated total trip cost.
    budget : float
        User's total trip budget.

    Returns
    -------
    dict
        Contains whether the trip is within budget and the remaining amount.
        A positive remaining value means under budget.
    """
    if total < 0 or budget < 0:
        raise ValueError("Total and budget cannot be negative.")
    return {
        "within_budget": total <= budget,
        "remaining": budget - total,
    }


def format_trip_summary(itinerary, expenses, travelers):
    """Create a readable summary of destinations and estimated expenses.

    Parameters
    ----------
    itinerary : list of str
        Destinations in travel order.
    expenses : dict
        Expense categories and dollar amounts.
    travelers : int
        Number of travelers.

    Returns
    -------
    str
        Formatted trip summary.
    """
    total = calculate_trip_total(expenses)
    lines = ["CALIFORNIA ROAD TRIP SUMMARY", "Itinerary:"]
    for number, stop in enumerate(itinerary, start=1):
        lines.append(f"{number}. {stop}")
    lines.append("")
    lines.append("Estimated expenses:")
    for category, amount in expenses.items():
        lines.append(f"- {category.title()}: ${amount:,.2f}")
    lines.append(f"Total: ${total:,.2f}")
    lines.append(f"Per traveler: ${split_expenses(total, travelers):,.2f}")
    lines.append("")
    lines.append("All distances and costs are user-entered estimates.")
    return "\n".join(lines)


def save_trip(trip_data, filename):
    """Save trip information to a JSON file.

    Parameters
    ----------
    trip_data : dict
        Serializable trip information.
    filename : str
        Destination filename.

    Returns
    -------
    str
        Filename used to save the data.
    """
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(trip_data, file, indent=4)
    return filename


def load_trip(filename):
    """Load trip information from a JSON file.

    Parameters
    ----------
    filename : str
        JSON filename.

    Returns
    -------
    dict
        Loaded trip information.
    """
    with open(filename, "r", encoding="utf-8") as file:
        return json.load(file)
