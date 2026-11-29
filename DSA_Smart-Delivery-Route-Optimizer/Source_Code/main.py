
from graph import Graph
from shortest_path import dijkstra
from graph_traversal import bfs, dfs
from delivery_scheduler import DeliveryScheduler
from performance import run_performance_test


# Creating delivery network
delivery_graph = Graph()

delivery_graph.add_road("Delhi", "Gurgaon", 20)
delivery_graph.add_road("Delhi", "Noida", 15)
delivery_graph.add_road("Gurgaon", "Noida", 25)
delivery_graph.add_road("Gurgaon", "Faridabad", 30)
delivery_graph.add_road("Noida", "Ghaziabad", 12)


# Display main menu
def display_menu():

    print("\n===================================")
    print("     SMART DELIVERY ROUTE OPTIMIZER")
    print("===================================")

    print("1. Display Delivery Network")
    print("2. Find Shortest Route")
    print("3. Explore Network using BFS")
    print("4. Explore Network using DFS")
    print("5. Manage Priority Deliveries")
    print("6. Greedy Delivery Scheduling")
    print("7. Performance Analysis")
    print("8. Exit")

    print("===================================")


# Display available locations
def show_locations():

    print("\nAvailable Locations:")

    for location in delivery_graph.locations:
        print("-", location)


# Find shortest route
def find_shortest_route():

    show_locations()

    start = input("\nEnter starting location: ").strip().title()
    destination = input("Enter destination: ").strip().title()

    if start not in delivery_graph.locations:
        print("Invalid starting location")
        return

    if destination not in delivery_graph.locations:
        print("Invalid destination")
        return

    route, distance = dijkstra(
        delivery_graph, start, destination
    )

    if len(route) == 0:
        print("No route available")
    else:
        print("\nShortest Route:")
        print(" -> ".join(route))
        print("Total Distance:", distance, "km")


# Perform BFS
def perform_bfs():

    show_locations()

    start = input("\nEnter starting location: ").strip().title()

    result = bfs(delivery_graph, start)

    if len(result) == 0:
        print("Invalid starting location")
    else:
        print("\nBFS Traversal:")
        print(" -> ".join(result))


# Perform DFS
def perform_dfs():

    show_locations()

    start = input("\nEnter starting location: ").strip().title()

    result = dfs(delivery_graph, start)

    if len(result) == 0:
        print("Invalid starting location")
    else:
        print("\nDFS Traversal:")
        print(" -> ".join(result))


# Manage priority deliveries
def manage_deliveries():

    scheduler = DeliveryScheduler()

    scheduler.add_delivery("Gurgaon Delivery", 3)
    scheduler.add_delivery("Delhi Express Delivery", 1)
    scheduler.add_delivery("Noida Delivery", 2)

    scheduler.display_deliveries()

    print("\nProcessing Deliveries:")

    while True:

        delivery = scheduler.process_delivery()

        if delivery is None:
            break

        priority, name = delivery

        print(name, "- Priority:", priority)


# Perform greedy scheduling
def perform_greedy_scheduling():

    scheduler = DeliveryScheduler()

    delivery_details = [
        ("Delhi Express", 1, 15),
        ("Noida Standard", 2, 12),
        ("Gurgaon Regular", 3, 20),
        ("Faridabad Express", 1, 10),
        ("Ghaziabad Standard", 2, 8)
    ]

    scheduled = scheduler.greedy_schedule(delivery_details)

    print("\nGreedy Delivery Schedule:")

    for delivery in scheduled:

        print(
            delivery[0],
            "- Priority:", delivery[1],
            "- Distance:", delivery[2], "km"
        )


# Main application loop
while True:

    display_menu()

    choice = input("Enter your choice (1-8): ").strip()

    if choice == "1":

        delivery_graph.display_graph()

    elif choice == "2":

        find_shortest_route()

    elif choice == "3":

        perform_bfs()

    elif choice == "4":

        perform_dfs()

    elif choice == "5":

        manage_deliveries()

    elif choice == "6":

        perform_greedy_scheduling()

    elif choice == "7":

        run_performance_test(delivery_graph)

    elif choice == "8":

        print("\nThank you for using Smart Delivery Route Optimizer!")
        break

    else:

        print("\nInvalid choice. Please select between 1 and 8.")
