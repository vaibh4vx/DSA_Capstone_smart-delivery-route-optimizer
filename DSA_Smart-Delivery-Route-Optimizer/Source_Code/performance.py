
import time
import heapq
from collections import deque

from shortest_path import dijkstra
from graph_traversal import bfs, dfs
from delivery_scheduler import DeliveryScheduler


# Original Dijkstra using linear search
def original_dijkstra(graph, start, destination):

    distances = {}
    previous = {}
    unvisited = []

    for location in graph.locations:
        distances[location] = float('inf')
        previous[location] = None
        unvisited.append(location)

    distances[start] = 0

    while len(unvisited) > 0:

        current = None
        smallest_distance = float('inf')

        for location in unvisited:

            if distances[location] < smallest_distance:
                smallest_distance = distances[location]
                current = location

        if current is None:
            break

        if current == destination:
            break

        unvisited.remove(current)

        for neighbor in graph.locations[current]:

            if neighbor in unvisited:

                new_distance = (
                    distances[current]
                    + graph.locations[current][neighbor]
                )

                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance
                    previous[neighbor] = current

    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    if distances[destination] == float('inf'):
        return [], float('inf')

    return path, distances[destination]


# Original BFS using list
def original_bfs(graph, start):

    if start not in graph.locations:
        return []

    visited = []
    queue = []

    queue.append(start)
    visited.append(start)

    while len(queue) > 0:

        current = queue.pop(0)

        for neighbor in graph.locations[current]:

            if neighbor not in visited:
                visited.append(neighbor)
                queue.append(neighbor)

    return visited


# Original DFS using list
def original_dfs(graph, start):

    if start not in graph.locations:
        return []

    visited = []

    def explore(location):

        visited.append(location)

        for neighbor in graph.locations[location]:

            if neighbor not in visited:
                explore(neighbor)

    explore(start)

    return visited


# Measure average execution time
def measure_time(function, repetitions):

    start_time = time.perf_counter()

    for i in range(repetitions):
        function()

    end_time = time.perf_counter()

    average_time = (end_time - start_time) / repetitions

    return average_time * 1000


# Run before and after comparison
def run_performance_test(graph):

    repetitions = 1000

    print("\nOPTIMIZATION PERFORMANCE COMPARISON")
    print("Repetitions:", repetitions)

    # Dijkstra comparison
    old_dijkstra = measure_time(
        lambda: original_dijkstra(graph, "Delhi", "Ghaziabad"),
        repetitions
    )

    new_dijkstra = measure_time(
        lambda: dijkstra(graph, "Delhi", "Ghaziabad"),
        repetitions
    )

    # BFS comparison
    old_bfs = measure_time(
        lambda: original_bfs(graph, "Delhi"),
        repetitions
    )

    new_bfs = measure_time(
        lambda: bfs(graph, "Delhi"),
        repetitions
    )

    # DFS comparison
    old_dfs = measure_time(
        lambda: original_dfs(graph, "Delhi"),
        repetitions
    )

    new_dfs = measure_time(
        lambda: dfs(graph, "Delhi"),
        repetitions
    )

    print("\nAVERAGE EXECUTION TIME (milliseconds)")
    print("-------------------------------------")

    print("Dijkstra - Before:", old_dijkstra)
    print("Dijkstra - After :", new_dijkstra)

    print("\nBFS - Before:", old_bfs)
    print("BFS - After :", new_bfs)

    print("\nDFS - Before:", old_dfs)
    print("DFS - After :", new_dfs)

    print("\nPerformance comparison completed.")
