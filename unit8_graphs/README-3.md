# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explores graph traversal using Breadth-First Search (BFS).

## Learning Objectives

- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Analyze graph traversal behavior

## Requirements

1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.


## Implementation and Results

I created an adjacency list representing six network devices and their two-way communication links. I implemented BFS using a deque and a visited set to explore each level without revisiting devices.

- Original traversal: Router, Switch A, Switch B, PC 1, Server, PC 2.
- After adding a printer to Switch B: Router, Switch A, Switch B, PC 1, Server, PC 2, Printer.
- Starting from PC 1 changed the traversal order.
- A disconnected device was excluded from the traversal.
- A missing starting node and an empty graph returned empty lists.
- A single-node graph returned only that node.

The results demonstrated that BFS explored reachable devices in order of their distance in hops from the starting node. DFS, in comparison, would have followed a branch before backtracking.
