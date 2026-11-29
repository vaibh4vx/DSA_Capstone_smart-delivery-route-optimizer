
from collections import deque


# Breadth First Search
def bfs(graph, start):

    if start not in graph.locations:
        return []

    visited = set()
    queue = deque()

    queue.append(start)
    visited.add(start)

    result = []

    while len(queue) > 0:

        current = queue.popleft()

        result.append(current)

        for neighbor in graph.locations[current]:

            if neighbor not in visited:

                visited.add(neighbor)
                queue.append(neighbor)

    return result


# Depth First Search
def dfs(graph, start):

    if start not in graph.locations:
        return []

    visited = set()
    result = []

    def explore(location):

        visited.add(location)
        result.append(location)

        for neighbor in graph.locations[location]:

            if neighbor not in visited:

                explore(neighbor)

    explore(start)

    return result
