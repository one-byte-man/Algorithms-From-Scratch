# Problem: Given a connected, undirected, weighted graph G = (V, E) and a starting vertex s,
# find a Minimum Spanning Tree (MST) — a subset of edges that connects all vertices
# without forming any cycles and has the minimum possible total edge weight.
import heapq

graph = {
    'A': [('F', 2), ('B', 3)],
    'B': [('A', 3), ('C', 2), ('D', 4), ('G', 6)],
    'C': [('B', 2), ('G', 3)],
    'D': [('B', 4), ('F', 5), ('E', 6), ('H', 8)],
    'E': [('D', 6), ('H', 10)],
    'F': [('A', 2), ('D', 5)],
    'G': [('C', 3), ('B', 6), ('H', 4)],
    'H': [('G', 4), ('D', 8), ('E', 10)]
}

start_node = 'A'


def prim(graph, start_node):
    visited = set()     # visited edges
    mst = []
    heaplist = [(0, start_node, None)]

    while heaplist:
        w, u, parent = heapq.heappop(heaplist)

        if u in visited:
            continue

        visited.add(u)
        if parent is not None:
            mst.append((parent, u, w))

        for neighbor, weight in graph[u]:
            if neighbor not in visited:
                heapq.heappush(heaplist, (weight, neighbor, u))

    return mst

def main():
    mst = prim(graph,start_node)
    print(mst)

main()

# Time Complexity: O(E log V)  (using adjacency list and binary min-heap)
# Space Complexity: Total Space = O(V + E), Auxiliary Space = O(V + E) (visited set, mst list, and heaplist)