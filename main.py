"""Interactive command-line application for the City Navigation System."""

import json
import time
from pathlib import Path

from city_navigation import (
    CityGraph, brute_force_search, rabin_karp_search, merge_sort, quick_sort
)

ROOT = Path(__file__).resolve().parent
SAMPLE_FILE = ROOT / "data" / "sample_city.json"


def load_sample_city(graph):
    data = json.loads(SAMPLE_FILE.read_text(encoding="utf-8"))
    graph.adjacency.clear()
    for location in data["locations"]:
        graph.add_location(location)
    for road in data["roads"]:
        graph.add_road(**road)
    print("Sample city loaded successfully.")


def show_locations(graph):
    if not graph.adjacency:
        print("No locations have been added yet.")
        return
    print("\\nLocations:")
    for location in graph.locations():
        print(f" - {location}")
    print("\\nRoads:")
    for road in graph.all_roads():
        print(
            f" - {road['start']} <-> {road['end']}: "
            f"{road['distance']:.2f} km, {road['travel_time']:.1f} min"
        )


def shortest_route_menu(graph):
    if len(graph.adjacency) < 2:
        print("Add at least two locations first.")
        return
    show_locations(graph)
    start = input("\\nStart location: ").strip()
    end = input("Destination: ").strip()
    metric = input("Optimize for (distance/time) [distance]: ").strip().lower()
    metric = "travel_time" if metric in {"time", "travel_time"} else "distance"
    try:
        result = graph.shortest_path(start, end, metric)
    except (KeyError, ValueError) as error:
        print(f"Error: {error}")
        return
    if result is None:
        print("No route exists between those locations.")
        return
    print("\\nShortest route:")
    print("  " + " -> ".join(result["route"]))
    print(f"Total distance: {result['distance']:.2f} km")
    print(f"Estimated travel time: {result['travel_time']:.1f} minutes")
    print(f"Intermediate stops: {result['stops']}")


def build_route_candidates(graph):
    """Create route records from each reachable location pair."""
    candidates = []
    locations = graph.locations()
    for i, start in enumerate(locations):
        for end in locations[i + 1:]:
            result = graph.shortest_path(start, end, "distance")
            if result:
                candidates.append({
                    "start": start,
                    "end": end,
                    "distance": result["distance"],
                    "travel_time": result["travel_time"],
                    "stops": result["stops"],
                    "route": result["route"],
                })
    return candidates


def sort_routes_menu(graph):
    routes = build_route_candidates(graph)
    if not routes:
        print("There are no routes to rank. Load a sample city or add roads.")
        return
    metric = input("Sort by (distance/time/stops) [distance]: ").strip().lower()
    key = {"time": "travel_time", "travel_time": "travel_time",
           "stops": "stops"}.get(metric, "distance")
    algorithm = input("Algorithm (merge/quick) [merge]: ").strip().lower()

    sorter = quick_sort if algorithm in {"quick", "quicksort"} else merge_sort
    start_time = time.perf_counter()
    ranked = sorter(routes, key=key)
    elapsed = time.perf_counter() - start_time

    print(f"\\nRoutes ranked by {key} using {sorter.__name__}:")
    for index, route in enumerate(ranked[:20], 1):
        value = route[key]
        unit = "min" if key == "travel_time" else ("stops" if key == "stops" else "km")
        print(
            f"{index:>2}. {route['start']} -> {route['end']} | "
            f"{value:.2f} {unit} | {' -> '.join(route['route'])}"
        )
    print(f"Sorted {len(routes)} route records in {elapsed:.6f} seconds.")


def search_menu(graph):
    if not graph.adjacency:
        print("Add locations or load the sample city first.")
        return
    pattern = input("Enter part of a destination name: ").strip()
    algorithm = input("Search algorithm (brute/rabin) [brute]: ").strip().lower()
    searcher = rabin_karp_search if algorithm in {"rabin", "rabin-karp", "rk"} else brute_force_search

    start_time = time.perf_counter()
    matches = searcher(graph.locations(), pattern)
    elapsed = time.perf_counter() - start_time

    print("\\nMatching destinations:")
    if matches:
        for match in matches:
            print(f" - {match}")
    else:
        print("No matching destinations found.")
    print(f"{searcher.__name__} runtime: {elapsed:.8f} seconds.")


def main():
    graph = CityGraph()
    actions = {
        "1": lambda: load_sample_city(graph),
        "2": lambda: add_location_menu(graph),
        "3": lambda: add_road_menu(graph),
        "4": lambda: shortest_route_menu(graph),
        "5": lambda: sort_routes_menu(graph),
        "6": lambda: search_menu(graph),
        "7": lambda: show_locations(graph),
    }

    while True:
        print("\\n" + "=" * 48)
        print("       CITY NAVIGATION SYSTEM")
        print("=" * 48)
        print("1. Load sample city")
        print("2. Add location")
        print("3. Add road")
        print("4. Find shortest route (Dijkstra)")
        print("5. Rank routes (Merge Sort / Quick Sort)")
        print("6. Search destinations (Brute Force / Rabin-Karp)")
        print("7. Show locations and roads")
        print("0. Exit")
        choice = input("\\nChoose an option: ").strip()

        if choice == "0":
            print("Thank you for using City Navigation System.")
            break
        action = actions.get(choice)
        if action:
            try:
                action()
            except ValueError as error:
                print(f"Invalid input: {error}")
        else:
            print("Please choose a valid menu option.")


def add_location_menu(graph):
    name = input("New location name: ").strip()
    graph.add_location(name)
    print(f"Location '{name}' added.")


def add_road_menu(graph):
    print("Enter the exact names of the two locations.")
    start = input("Start location: ").strip()
    end = input("End location: ").strip()
    distance = float(input("Distance in km: "))
    travel_time = float(input("Estimated travel time in minutes: "))
    direction = input("One-way road? (y/N): ").strip().lower()
    graph.add_road(start, end, distance, travel_time, directed=(direction == "y"))
    print("Road added successfully.")


if __name__ == "__main__":
    main()
