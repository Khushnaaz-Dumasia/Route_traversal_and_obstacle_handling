import tkinter as tk
import time
import threading

class PitStop:
    def __init__(self, name, distance, has_obstacle=False, obstacle_type=None):
        self.name = name
        self.distance = distance
        self.has_obstacle = has_obstacle
        self.obstacle_type = obstacle_type
        self.prev = None
        self.next = None

class Route:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_pit_stop(self, name, distance, has_obstacle=False, obstacle_type=None):
        new_stop = PitStop(name, distance, has_obstacle, obstacle_type)
        if self.head is None:
            self.head = new_stop
            self.tail = new_stop
        else:
            self.tail.next = new_stop
            new_stop.prev = self.tail
            self.tail = new_stop

class RouteVisualizer(tk.Tk):
    def __init__(self, route):
        super().__init__()
        self.title("Pit Stop Route Visualizer")
        self.geometry("800x300")
        self.route = route
        self.canvas = tk.Canvas(self, bg="white")
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self.status = tk.Label(self, text="Click 'Start' to begin", fg="blue")
        self.status.pack()
        self.start_button = tk.Button(self, text="Start Traversal", command=self.start_traversal)
        self.start_button.pack()
        self.nodes = []  # for coordinates
        self.draw_route()

    def draw_route(self):
        x = 50
        y = 100
        current = self.route.head
        while current:
            color = "red" if current.has_obstacle else "green"
            node = self.canvas.create_oval(x, y, x+60, y+60, fill=color)
            text = self.canvas.create_text(x+30, y+30, text=current.name)
            self.nodes.append((node, text, current))
            if current.next:
                self.canvas.create_line(x+60, y+30, x+90, y+30, arrow=tk.LAST)
            current = current.next
            x += 100

    def start_traversal(self):
        threading.Thread(target=self.traverse_route).start()

    def traverse_route(self):
        for i, (node_id, text_id, pit) in enumerate(self.nodes):
            self.canvas.itemconfig(node_id, outline="blue", width=3)
            self.status.config(text=f"Reached: {pit.name} ({pit.distance} km)")
            self.update()
            time.sleep(1)

            if pit.has_obstacle:
                msg = f"⚠️ Obstacle at {pit.name}: {pit.obstacle_type}"
                self.status.config(text=msg)
                self.update()
                time.sleep(1)

                if pit.obstacle_type == "Road Closed":
                    self.status.config(text=f"⛔ Skipping {pit.name}")
                    self.canvas.itemconfig(node_id, fill="gray")
                    self.update()
                    time.sleep(1)
                    continue

            self.canvas.itemconfig(node_id, fill="yellow")
            time.sleep(1)

        self.status.config(text="✅ Journey Completed!")

# ----------- Sample Data and Run ------------
route = Route()
route.add_pit_stop("Start", 0)
route.add_pit_stop("A", 5)
route.add_pit_stop("B", 6, has_obstacle=True, obstacle_type="Traffic Jam")
route.add_pit_stop("C", 4, has_obstacle=True, obstacle_type="Road Closed")
route.add_pit_stop("D", 8)
route.add_pit_stop("End", 10)

app = RouteVisualizer(route)
app.mainloop()
