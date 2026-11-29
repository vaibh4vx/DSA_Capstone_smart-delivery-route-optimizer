
import time
import random

from graph import Graph
from shortest_path import dijkstra
from graph_traversal import bfs, dfs


# Generate a connected delivery network
def create_test_network(number_of_locations):

    graph = Graph()

    locations = []

    # Create locations
    for i in range(number_of_locations):

        location = "Location_" + str(i)

        locations.append(location)

        graph.add_location(location)

    # Connect every location to the previous location
    # This ensures that the network is connected
    for i in range(1, number_of_locations):

        distance = random.randint(5, 50)

        graph.add_road(
            locations[i - 1],
            locations[i],
            distance
        )

    # Add additional roads between locations
    for i in range(0, number_of_locations - 2):

        distance = random.randint(5, 50)

        graph.add_road(
            locations[i],
            locations[i + 2],
            distance
        )

    return graph


# Measure average execution time
def measure_execution_time(function, repetitions):

    start_time = time.perf_counter()

    for i in range(repetitions):

        function()

    end_time = time.perf_counter()

    average_time = (
        (end_time - start_time) / repetitions
    ) * 1000

    return average_time


# Run scalability testing
def run_scalability_test():

    network_sizes = [10, 100, 500]

    repetitions = 100

    print("\n===================================")
    print("       SCALABILITY TESTING")
    print("===================================")

    print("Repetitions:", repetitions)

    # Test different network sizes
    for size in network_sizes:

        graph = create_test_network(size)

        start = "Location_0"

        destination = "Location_" + str(size - 1)

        # Measure Dijkstra execution time
        dijkstra_time = measure_execution_time(
            lambda: dijkstra(graph, start, destination),
            repetitions
        )

        # Measure BFS execution time
        bfs_time = measure_execution_time(
            lambda: bfs(graph, start),
            repetitions
        )

        # Measure DFS execution time
        dfs_time = measure_execution_time(
            lambda: dfs(graph, start),
            repetitions
        )

        print("\nNetwork Size:", size, "Locations")

        print(
            "Dijkstra:",
            round(dijkstra_time, 6),
            "milliseconds"
        )

        print(
            "BFS:",
            round(bfs_time, 6),
            "milliseconds"
        )

        print(
            "DFS:",
            round(dfs_time, 6),
            "milliseconds"
        )

    print("\nScalability testing completed successfully.")


# Main execution
if __name__ == "__main__":

    run_scalability_test()
