
import heapq


class DeliveryScheduler:

    def __init__(self):
        self.deliveries = []

    def add_delivery(self, delivery_name, priority):
        heapq.heappush(
            self.deliveries,
            (priority, delivery_name)
        )

    def process_delivery(self):

        if len(self.deliveries) == 0:
            return None

        priority, delivery_name = heapq.heappop(
            self.deliveries
        )

        return priority, delivery_name

    def display_deliveries(self):

        print("\nPending Deliveries:")

        for priority, delivery_name in sorted(self.deliveries):
            print(delivery_name, "- Priority:", priority)

    def greedy_schedule(self, delivery_details):

        scheduled_deliveries = []

        remaining = delivery_details.copy()

        while len(remaining) > 0:

            best_delivery = remaining[0]

            for delivery in remaining:

                if delivery[1] < best_delivery[1]:
                    best_delivery = delivery

                elif delivery[1] == best_delivery[1]:

                    if delivery[2] < best_delivery[2]:
                        best_delivery = delivery

            scheduled_deliveries.append(best_delivery)
            remaining.remove(best_delivery)

        return scheduled_deliveries
