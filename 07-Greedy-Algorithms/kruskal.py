# Problem: Solve mst(Minimum Spanning Tree) question by kruskal 

vertices = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
edges = [
    ('A', 'F', 2), ('B', 'C', 2), ('A', 'B', 3), ('C', 'G', 3),
    ('B', 'D', 4), ('G', 'H', 4), ('F', 'D', 5), ('B', 'G', 6),
    ('D', 'E', 6), ('D', 'H', 8), ('E', 'H', 10)
]

parent = {}
height = {}

def make_set(x):
    parent[x] = x
    height[x] = 0


def find_set(x):
    while x != parent[x]:
        x = parent[x]
    return x

def union(x,y):
    a = find_set(x)
    b = find_set(y)
    if height[a] <= height[b]:
        if height[a] == height[b]:
            height[b] = height[b] + 1
        parent[a] = b
    else:
        parent[b] = a

def kruskal(V,E):
    mst = set()
    for v in V:
        make_set(v)
    E = sorted(E,key= lambda x:x[2])
    for e in E:
        if len(mst) == len(V) - 1:
            return mst
        if find_set(e[0]) != find_set(e[1]):
            mst.add(e)
            union(e[0],e[1])
    return mst

def main():
    mst = kruskal(vertices,edges)
    print(mst)

main()

# Time Complexity: O(E log E)  (sorting edges dominates; Union-Find takes O(E log V))
# Space Complexity: Total Space = O(V + E), Auxiliary Space = O(V) (parent & height dicts + mst list)