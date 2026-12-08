"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    if start not in graph:
        return []

    # A FIFO queue processes nodes in the order they are discovered.
    queue = deque([start])
    visited = {start}
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)
        # Add unvisited neighbors so the next level can be explored.
        # Mark them immediately to avoid duplicate queue entries.
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    # Unlike DFS, BFS explores each level before going deeper.
    return order


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    print("\n=== GRAPH STRUCTURE ===")
    # Nodes represent network devices; edges represent two-way links.
    graph = {
        "Router": ["Switch A", "Switch B"],
        "Switch A": ["Router", "Switch B", "PC 1", "Server"],
        "Switch B": ["Router", "Switch A", "Server", "PC 2"],
        "PC 1": ["Switch A"],
        "Server": ["Switch A", "Switch B"],
        "PC 2": ["Switch B"]
    }
    for node, neighbors in graph.items():
        print(f"{node}: {neighbors}")

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")
    # BFS visits the router, then its switches, then their neighbors.
    print("Original traversal:", bfs(graph, "Router"))

    # Add a printer and update both ends of its connection.
    graph["Printer"] = ["Switch B"]
    graph["Switch B"].append("Printer")
    print("Added Printer to Switch B.")
    print("Updated traversal:", bfs(graph, "Router"))

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    # A different starting point changes the traversal order.
    print("Different start (PC 1):", bfs(graph, "PC 1"))
    # A disconnected device cannot be reached from the router.
    disconnected = {**graph, "Offline PC": []}
    print("Disconnected graph:", bfs(disconnected, "Router"))
    # Missing start and empty graph return an empty list safely.
    print("Missing start:", bfs(graph, "Unknown"))
    print("Empty graph:", bfs({}, "Router"))
    # A single node is visited once even without any connections.
    print("Single node:", bfs({"Router": []}, "Router"))



if __name__ == "__main__":
    main()
