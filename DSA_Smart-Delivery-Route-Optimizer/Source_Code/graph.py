
class Graph:

    def __init__(self):
        self.locations = {}

    def add_location(self, location):
        if location not in self.locations:
            self.locations[location] = {}

    def add_road(self, location1, location2, distance):
        self.add_location(location1)
        self.add_location(location2)

        self.locations[location1][location2] = distance
        self.locations[location2][location1] = distance

    def display_graph(self):
        print("\nDelivery Network:")

        for location in self.locations:
            print(location, "->", self.locations[location])
