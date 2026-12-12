"""Weighted city graph and Dijkstra shortest-path implementation."""

from __future__ import annotations

import heapq
from dataclasses import dataclass
from typing import Dict, List, Optional


@dataclass(frozen=True)
class Road:
    destination: str
    distance: float
    travel_time: float


class CityGraph:
    """Adjacency-list graph. Roads are undirected unless directed=True."""

    def __init__(self) -> None:
        self.adjacency: Dict[str, List[Road]] = {}

    def add_location(self, name: str) -> None:
        name = name.strip()
        if not name:
            raise ValueError("Location name cannot be empty.")
        self.adjacency.setdefault(name, [])

    def add_road(
        self,
        start: str,
        end: str,
        distance: float,
        travel_time: float,
        directed: bool = False,
    ) -> None:
        if distance < 0 or travel_time < 0:
            raise ValueError("Distance and travel time must be non-negative.")
        if not start.strip() or not end.strip():
            raise ValueError("Road endpoints cannot be empty.")
        self.add_location(start)
        self.add_location(end)
        self.adjacency[start].append(Road(end, float(distance), float(travel_time)))
        if not directed:
            self.adjacency[end].append(Road(start, float(distance), float(travel_time)))

    def locations(self) -> List[str]:
        return sorted(self.adjacency.keys(), key=str.casefold)

    def shortest_path(self, start: str, end: str, metric: str = "distance") -> Optional[dict]:
        """Return route details using distance or travel_time as the edge weight."""
        if start not in self.adjacency or end not in self.adjacency:
            raise KeyError("Start or destination location does not exist.")
        if metric not in {"distance", "travel_time"}:
            raise ValueError("Metric must be 'distance' or 'travel_time'.")

        distances = {node: float("inf") for node in self.adjacency}
        previous = {}
        distances[start] = 0.0
        queue = [(0.0, start)]

        while queue:
            current_cost, current = heapq.heappop(queue)
            if current_cost > distances[current]:
                continue
            if current == end:
                break
            for road in self.adjacency[current]:
                weight = road.distance if metric == "distance" else road.travel_time
                candidate = current_cost + weight
                if candidate < distances[road.destination]:
                    distances[road.destination] = candidate
                    previous[road.destination] = current
                    heapq.heappush(queue, (candidate, road.destination))

        if distances[end] == float("inf"):
            return None

        route = [end]
        while route[-1] != start:
            route.append(previous[route[-1]])
        route.reverse()

        total_distance = 0.0
        total_time = 0.0
        for left, right in zip(route, route[1:]):
            matching = [r for r in self.adjacency[left] if r.destination == right]
            # The selected edge is the one minimizing the chosen metric.
            edge = min(
                matching,
                key=lambda r: r.distance if metric == "distance" else r.travel_time,
            )
            total_distance += edge.distance
            total_time += edge.travel_time

        return {
            "route": route,
            "distance": total_distance,
            "travel_time": total_time,
            "stops": max(0, len(route) - 2),
            "optimized_for": metric,
        }

    def all_roads(self) -> List[dict]:
        """Return each undirected road once (directed edges are also listed)."""
        result = []
        seen = set()
        for start, roads in self.adjacency.items():
            for road in roads:
                key = tuple(sorted((start, road.destination))) + (
                    road.distance, road.travel_time
                )
                if key not in seen:
                    seen.add(key)
                    result.append({
                        "start": start,
                        "end": road.destination,
                        "distance": road.distance,
                        "travel_time": road.travel_time,
                    })
        return result
