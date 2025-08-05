import time

class Node:
    def __init__(self, data, is_obstacle=False):
        self.data = data
        self.next = None
        self.is_obstacle = is_obstacle

class LinkedList:
    def __init__(self, path_name):
        self.head = None
        self.path_name = path_name
        self.nodes = []  # Keep a list of nodes in order

    def append(self, data, is_obstacle=False):
        new_node = Node(data, is_obstacle)
        self.nodes.append(new_node)
        if not self.head:
            self.head = new_node
        else:
            last = self.head
            while last.next:
                last = last.next
            last.next = new_node

    def get_node_list(self):
        return self.nodes

    def display_path(self):
        print(f"{self.path_name}: ", end="")
        for node in self.nodes:
            icon = "🚧" if node.is_obstacle else node.data
            print(f"{icon} → ", end="")
        print("None")

# Global map of jump connections between nodes (inter-path jumps)
jump_map = {
    "X": "P",  # Jump from node X (Path 1) to node P (Path 2)
    "M": "P",  # Another example: from M in Path 3 to P in Path 2
}

# Build path function
def build_paths():
    path1 = LinkedList("Path 1")
    path1.append("A")
    path1.append("X")
    path1.append("Y", is_obstacle=True)  # Obstacle
    path1.append("B")

    path2 = LinkedList("Path 2")
    path2.append("P")
    path2.append("Q")
    path2.append("R")
    path2.append("B")

    path3 = LinkedList("Path 3")
    path3.append("M", is_obstacle=True)
    path3.append("B")

    return [path1, path2, path3]

# Build a dictionary to access all nodes by value
def map_all_nodes(paths):
    node_map = {}
    for path in paths:
        for node in path.get_node_list():
            node_map[node.data] = node
    return node_map

# Traverse with jump switching logic
def traverse_with_jumps(start_node, node_map):
    current = start_node
    visited = set()

    print("\n🚀 Starting path traversal...\n")
    while current:
        time.sleep(1)

        if current.data in visited:
            print(f"🔁 Already visited {current.data}. Loop detected. Aborting.")
            return False
        visited.add(current.data)

        print(f"➡️ At node {current.data}", end="")

        if current.is_obstacle:
            print(" 🚧 Obstacle found!")
            if current.data in jump_map:
                jump_to = jump_map[current.data]
                print(f"🪄 Jumping to node {jump_to}...\n")
                current = node_map.get(jump_to)
                continue
            else:
                print("❌ No jump path available. Stuck.")
                return False

        print()

        if current.data == "B":
            print("🎯 Reached destination B!")
            return True

        current = current.next

    print("❌ Could not reach destination.")
    return False

# Main Execution
if __name__ == "__main__":
    paths = build_paths()
    print("🛣️ Available Paths:")
    for path in paths:
        path.display_path()

    node_map = map_all_nodes(paths)

    print("\n🔁 Beginning traversal from A...")
    if "A" in node_map:
        traverse_with_jumps(node_map["A"], node_map)
    else:
        print("❌ Start node A not found.")


