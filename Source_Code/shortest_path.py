
import heapq


def dijkstra(graph, start, destination):

    distances = {}
    previous = {}

    # Initialize distances
    for location in graph.locations:
        distances[location] = float('inf')
        previous[location] = None

    distances[start] = 0

    # Create Min-Heap
    priority_queue = []

    heapq.heappush(priority_queue, (0, start))

    # Find shortest distances
    while len(priority_queue) > 0:

        current_distance, current = heapq.heappop(priority_queue)

        # Skip outdated entries
        if current_distance > distances[current]:
            continue

        # Stop if destination is reached
        if current == destination:
            break

        # Explore neighboring locations
        for neighbor in graph.locations[current]:

            distance = graph.locations[current][neighbor]

            new_distance = current_distance + distance

            if new_distance < distances[neighbor]:

                distances[neighbor] = new_distance
                previous[neighbor] = current

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbor)
                )

    # Reconstruct shortest path
    path = []
    current = destination

    while current is not None:

        path.append(current)
        current = previous[current]

    path.reverse()

    if distances[destination] == float('inf'):
        return [], float('inf')

    return path, distances[destination]
