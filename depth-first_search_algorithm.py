def dfs(adj_matrix, start_node):
    """
    Perform Depth-First Search (DFS) on an undirected graph represented as an adjacency matrix.

    Args:
    adj_matrix (list of list of int): The adjacency matrix of the graph.
    start_node (int): The node from which to start the DFS.

    Returns:
    list: List of nodes in the order they were visited.
    """

    n = len(adj_matrix)           # Number of nodes in the graph
    visited = []                  # List to store the order of visited nodes
    stack = [start_node]          # Initialize stack with the starting node

    # Continue processing until there are no more nodes in the stack
    while stack:
        node = stack.pop()        # Remove the last node added to the stack (LIFO)
        
        # Only visit the node if it hasn't been visited already
        if node not in visited:
            visited.append(node)  # Mark the node as visited by adding to the list
            
            # Check all neighbors of the current node
            # Adding neighbors to the stack in normal order ensures the first neighbor is visited first
            for neighbor in range(n):
                # If there is an edge to this neighbor and it hasn't been visited yet, add to stack
                if adj_matrix[node][neighbor] == 1 and neighbor not in visited:
                    stack.append(neighbor)
    
    return visited  # Return the list of visited nodes in DFS order
