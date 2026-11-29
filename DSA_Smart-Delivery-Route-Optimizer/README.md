# Smart Delivery Route Optimizer

## Project Overview

Smart Delivery Route Optimizer is a Python-based Data Structures and Algorithms project that simulates a delivery network and provides route optimization, graph traversal, priority-based delivery management and scheduling functionalities.

The project demonstrates how fundamental data structures and algorithms can be applied to solve a simulated delivery route management problem.

## Objectives

- Represent delivery locations and roads using a Graph.
- Calculate shortest routes using Dijkstra's Algorithm.
- Explore delivery networks using BFS and DFS.
- Manage delivery requests using a Priority Queue.
- Schedule deliveries using a Greedy Algorithm.
- Analyze algorithm execution time and performance.
- Evaluate scalability using larger simulated networks.

## Technologies Used

- Python
- Visual Studio Code
- heapq Module
- collections.deque
- time Module
- random Module

## Data Structures and Algorithms

| Component | Implementation |
|---|---|
| Graph | Adjacency List |
| Shortest Path | Optimized Dijkstra using Min-Heap |
| Graph Traversal | BFS and DFS |
| Priority Management | Min-Heap / Priority Queue |
| Delivery Scheduling | Greedy Algorithm |
| Performance Analysis | Runtime Measurement |
| Scalability Testing | Networks of 10, 100 and 500 locations |

## Project Features

1. Display Delivery Network
2. Find Shortest Route
3. Explore Network using BFS
4. Explore Network using DFS
5. Manage Priority Deliveries
6. Greedy Delivery Scheduling
7. Performance Analysis
8. Exit Application

## Project Structure

```text
DSA_Smart-Delivery-Route-Optimizer/
│
├── Documentation/
│   └── SMART DELIVERY ROUTE OPTIMIZER.docx
│
├── Source_Code/
│   ├── graph.py
│   ├── shortest_path.py
│   ├── graph_traversal.py
│   ├── delivery_scheduler.py
│   ├── performance.py
│   ├── scalability_test.py
│   └── main.py
│
├── README.md
└── .gitignore
```

## Simulated Delivery Network

The project currently uses five delivery locations:

- Delhi
- Gurgaon
- Noida
- Faridabad
- Ghaziabad

Road distances are predefined to simulate connections between these locations.

## Installation and Execution

### Prerequisites

- Python 3 installed on your system.
- Visual Studio Code or any Python-compatible editor.

### Steps to Run

1. Download or clone the project repository.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Execute the following command:

```bash
python .\Source_Code\main.py
```

5. Select the required option from the interactive menu.

## Performance and Scalability Testing

The project includes performance analysis to measure the average execution time of implemented algorithms.

Before-and-after comparisons were performed for:

- Dijkstra's Algorithm
- Breadth-First Search
- Depth-First Search

Scalability testing was performed using simulated networks containing:

- 10 locations
- 100 locations
- 500 locations

## Testing and Validation

A total of 12 test cases were designed and executed to validate the major functionalities of the application.

All 12 planned test cases passed successfully.

Testing included graph functionality, shortest route calculation, BFS, DFS, Priority Queue, Greedy Scheduling, invalid input handling and application termination.

## Limitations

- Uses a simulated delivery network instead of real geographical maps.
- Road distances are predefined.
- Live traffic conditions are not considered.
- Does not manage multiple delivery vehicles.
- Does not use a database for permanent delivery storage.

## Future Scope

- Integration with real-world map APIs.
- Live traffic-based route optimization.
- Database integration.
- Multiple vehicle route planning.
- Delivery deadline and vehicle capacity management.
- Graphical user interface.

## Project Documentation

The detailed project report is available in the `Documentation` folder.

It includes project design, implementation, complexity analysis, performance optimization, scalability testing, test cases and final results.

## Conclusion

Smart Delivery Route Optimizer demonstrates the practical application of data structures and algorithms in a simulated delivery management system using Python.