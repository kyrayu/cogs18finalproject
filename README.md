# California RoadTrip Planner

A COGS 18 project for building a customizable multi-stop California itinerary and estimating trip expenses.

## Sample coastal route

1. Crescent City
2. Redwood National and State Parks
3. Glass Beach (Fort Bragg)
4. Mendocino
5. San Francisco
6. Monterey
7. Big Sur
8. San Luis Obispo
9. Solvang
10. Santa Barbara
11. Los Angeles
12. Orange County
13. San Diego

## Features

- Add and remove customizable stops.
- Enter estimated miles for each consecutive route leg.
- Estimate fuel, lodging, food, and other expenses.
- Calculate total cost and cost per traveler.
- Compare the estimated total with a user-entered budget.
- Save and load trip data as JSON.
- Display a readable trip summary.

## Files

- `road_trip_functions.py`: reusable functions and calculations.
- `RoadTripNotebook.ipynb`: project description and interactive demonstration.
- `tests/test_road_trip.py`: pytest tests.
- `requirements.txt`: test dependency.

## Run

Open `RoadTripNotebook.ipynb` in Jupyter and run the cells from top to bottom. Enter your own estimates when prompted. The project does not fetch live directions, traffic, gas prices, or lodging prices.

To run tests from the project folder:

```bash
python -m pytest -q
```

## Assumptions

- Distances are entered in miles.
- Gas price is dollars per gallon.
- MPG is the vehicle's estimated fuel efficiency.
- Lodging rate is per room per night.
- Food is estimated per traveler per day.
- Shared expenses are split evenly.
- All results depend on user-entered estimates.

## Reflection

Before submitting, write a short reflection about the project's design, one challenge you encountered, how you tested the functions, and what you learned.
