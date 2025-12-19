# Depth-First Search (DFS) Algorithm

## Overview

Depth-First Search (DFS) is a graph traversal algorithm that explores a graph by going as **deep as possible** along each path before backtracking. Unlike Breadth-First Search (BFS), which explores neighbors level by level, DFS follows one path from the starting node until it reaches the end of that path, then backtracks to explore other paths.

DFS is often implemented using a **stack**, which allows the algorithm to remember the most recently visited nodes that still have unexplored neighbors. This "last-in, first-out" behavior ensures that the algorithm dives deep into one branch before exploring others.

### Key Points:

* Visits nodes along a path as far as possible before backtracking.
* Uses a **stack** (explicitly or via recursion) to track nodes to visit.
* Useful for:

  * Finding connected components.
  * Detecting cycles in a graph.
  * Solving puzzles or maze problems.
  * Pathfinding in AI and game algorithms.

---

## How the Code Works

The provided `dfs` function implements DFS on an **undirected graph** represented as an **adjacency matrix**:

```python
def dfs(adj_matrix, start_node):
    n = len(adj_matrix)           # Number of nodes
    visited = []                  # List of visited nodes
    stack = [start_node]          # Stack initialized with start node

    while stack:
        node = stack.pop()        # Take last node added to stack
        if node not in visited:
            visited.append(node)  # Mark node as visited

            # Add neighbors to stack in order
            for neighbor in range(n):
                if adj_matrix[node][neighbor] == 1 and neighbor not in visited:
                    stack.append(neighbor)
    
    return visited
```

### Step-by-Step Explanation

1. **Initialization**: Start with a stack containing the `start_node` and an empty `visited` list.
2. **Processing Nodes**: Repeatedly pop a node from the stack:

   * If it hasn't been visited, mark it as visited.
   * Add all unvisited neighbors to the stack.
3. **Termination**: Continue until the stack is empty.
4. **Output**: The `visited` list contains all nodes reachable from the start node in DFS order.

---

## Example

```python
adj_matrix = [
    [0, 1, 0, 0],
    [1, 0, 1, 0],
    [0, 1, 0, 1],
    [0, 0, 1, 0]
]

dfs(adj_matrix, 1)  # Output: [1, 2, 3, 0]
```

Here, starting from node `1`, DFS visits node `2`, then `3`, and finally backtracks to visit `0`.

---

## Depth-First Search Diagram

Here’s a simple visual representation of DFS starting from node `1` in the example above:

```
    0
    |
    1
    |
    2
    |
    3
```

* Start at **1** → go to **2** → go to **3** → backtrack → visit **0**.
* DFS follows each branch fully before exploring other paths.