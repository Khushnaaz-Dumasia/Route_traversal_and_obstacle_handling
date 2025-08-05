import time

# PitStop class representing each node
class PitStop:
    def __init__(self, name, distance, has_obstacle=False, obstacle_type=None):
        self.name = name
        self.distance = distance
        self.has_obstacle = has_obstacle
        self.obstacle_type = obstacle_type
        self.prev = None
        self.next = None


# Route class representing a full path using a doubly linked list
class Route:
    def __init__(self, start, end):
        self.start = start
        self.end = end
        self.head = None
        self.tail = None
        self.total_distance = 0

    def add_pit_stop(self, name, distance, has_obstacle=False, obstacle_type=None):
        new_stop = PitStop(name, distance, has_obstacle, obstacle_type)
        if self.head is None:
            self.head = new_stop
            self.tail = new_stop
        else:
            self.tail.next = new_stop
            new_stop.prev = self.tail
            self.tail = new_stop
        self.total_distance += distance

    def display_route(self):
        current = self.head
        path = []
        while current:
            desc = f"{current.name} ({current.distance} km)"
            if current.has_obstacle:
                desc += f" [Obstacle: {current.obstacle_type}]"
            path.append(desc)
            current = current.next
        print(" -> ".join(path) + " -> End")

    def traverse(self):
        current = self.head
        traveled_distance = 0

        while current:
            print(f"At: {current.name} ({current.distance} km)")
            if current.has_obstacle:
                print(f"Obstacle detected: {current.obstacle_type}")
                user_choice = input("Do you want to 'wait' or 'switch' route? ").strip().lower()

                if user_choice == "switch":
                    return "switch", traveled_distance
                elif user_choice == "wait":
                    if current.obstacle_type == "Traffic Jam":
                        print("Waiting for 3 seconds...")
                        time.sleep(3)
                    elif current.obstacle_type == "Road Block":
                        print("Waiting for 5 seconds...")
                        time.sleep(5)
                    else:
                        print("Unknown obstacle. Waiting for 2 seconds...")
                        time.sleep(2)
                else:
                    print("Invalid choice. Proceeding by default...")
                    time.sleep(2)
            else:
                print("No obstacle. Proceeding...")
                time.sleep(1)

            traveled_distance += current.distance
            current = current.next

        print(f"Journey Complete! Total Distance: {traveled_distance} km")
        return "done", traveled_distance


# Route Manager to hold and manage all route options
class RouteManager:
    def __init__(self):
        self.routes = {}  # key: (start, end), value: list of Route objects

    def add_route(self, route: Route):
        key = (route.start, route.end)
        if key not in self.routes:
            self.routes[key] = []
        self.routes[key].append(route)

    def display_all_routes(self):
        print("Available Routes:")
        for (start, end), route_list in self.routes.items():
            for idx, route in enumerate(route_list, 1):
                print("  ")
                print(f"Route {idx} from {start} to {end} (Distance: {route.total_distance} km):")
                route.display_route()

    def select_and_traverse(self, start, end):
        key = (start, end)
        if key not in self.routes:
            print("No routes available between selected points.")
            return

        # Sort routes based on total distance (shortest first)
        all_routes = sorted(self.routes[key], key=lambda r: r.total_distance)
        tried_routes = []

        while len(tried_routes) < len(all_routes):
            for index, route in enumerate(all_routes):
                if index in tried_routes:
                    continue
                print(f"\nTrying Route {index + 1} from {start} to {end}")
                status, distance = route.traverse()

                if status == "done":
                    return
                elif status == "switch":
                    tried_routes.append(index)
                    remaining = [i for i in range(len(all_routes)) if i not in tried_routes]
                    if remaining:
                        print("Available alternative routes:")
                        for i in remaining:
                            print(f"{i + 1}. Route with distance {all_routes[i].total_distance} km")
                        choice = int(input("Enter route number to switch to: ")) - 1
                        if choice in remaining:
                            tried_routes.append(choice - 1)
                            route = all_routes[choice]
                        else:
                            print("Invalid choice. Ending journey.")
                            return
                    else:
                        print("No other routes left to try.")
                        return
                break


# Sample route setup
def setup_routes(manager):
    # A to D
    r1 = Route("A", "D")
    r1.add_pit_stop("A", 0)
    r1.add_pit_stop("M1", 4)
    r1.add_pit_stop("M2", 6, has_obstacle=True, obstacle_type="Traffic Jam")
    r1.add_pit_stop("D", 5)
    manager.add_route(r1)

    r2 = Route("A", "D")
    r2.add_pit_stop("A", 0)
    r2.add_pit_stop("N1", 3, has_obstacle=True, obstacle_type="Road Block")
    r2.add_pit_stop("N2", 5)
    r2.add_pit_stop("D", 6)
    manager.add_route(r2)

    r3 = Route("A", "D")
    r3.add_pit_stop("A", 0)
    r3.add_pit_stop("P1", 6)
    r3.add_pit_stop("P2", 3)
    r3.add_pit_stop("D", 5)
    manager.add_route(r3)

    # B to E
    r4 = Route("B", "E")
    r4.add_pit_stop("B", 0)
    r4.add_pit_stop("Q1", 4)
    r4.add_pit_stop("Q2", 3, has_obstacle=True, obstacle_type="Traffic Jam")
    r4.add_pit_stop("E", 5)
    manager.add_route(r4)

    r5 = Route("B", "E")
    r5.add_pit_stop("B", 0)
    r5.add_pit_stop("R1", 2)
    r5.add_pit_stop("R2", 6)
    r5.add_pit_stop("E", 5)
    manager.add_route(r5)

    r6 = Route("B", "E")
    r6.add_pit_stop("B", 0)
    r6.add_pit_stop("S1", 5, has_obstacle=True, obstacle_type="Road Block")
    r6.add_pit_stop("S2", 4)
    r6.add_pit_stop("E", 6)
    manager.add_route(r6)

    # C to F
    r7 = Route("C", "F")
    r7.add_pit_stop("C", 0)
    r7.add_pit_stop("T1", 3)
    r7.add_pit_stop("T2", 6)
    r7.add_pit_stop("F", 4, has_obstacle=True, obstacle_type="Road Block")
    manager.add_route(r7)

    r8 = Route("C", "F")
    r8.add_pit_stop("C", 0)
    r8.add_pit_stop("U1", 4, has_obstacle=True, obstacle_type="Traffic Jam")
    r8.add_pit_stop("U2", 3)
    r8.add_pit_stop("F", 5)
    manager.add_route(r8)

    r9 = Route("C", "F")
    r9.add_pit_stop("C", 0)
    r9.add_pit_stop("V1", 6)
    r9.add_pit_stop("F", 6)
    manager.add_route(r9)


# Main program
def main():
    manager = RouteManager()
    setup_routes(manager)

    manager.display_all_routes()

    print("\nStart your journey")
    start = input("Enter start point (A/B/C): ").strip().upper()
    end = input("Enter destination point (D/E/F): ").strip().upper()

    manager.select_and_traverse(start, end)


if __name__ == "__main__":
    main()
