# Brute Force & Exhaustive Search

---

## 1. What is Brute Force?

**Brute Force** is the most straightforward approach to solving a problem. It is directly based on the problem's statement and the definitions of the concepts involved. Instead of looking for clever shortcuts or hidden patterns in the data, it simply tries all obvious possibilities until it finds the answer.

### Key Characteristics
* **Directness:** Translates the problem definition directly into an algorithm.
* **No Domain Exploitation:** Does not use advanced data structures or mathematical tricks to optimize the search.
* **Generality:** Can be applied to almost any computational problem.

### Why Do We Use Brute Force?
Even though brute force algorithms are rarely the most efficient, they are essential in computer science for four main reasons:
1. **Wide Applicability:** Unlike advanced techniques that only work on specific problem structures, brute force works almost everywhere.
2. **Simplicity:** For some problems (like finding the maximum element or basic matrix multiplication), the brute force algorithm is already simple and fast enough.
3. **Small Input Sizes:** When the input size ($n$) is small, the time difference between a brute force algorithm and a complex optimal algorithm is negligible. In such cases, writing a simple brute force solution saves development time.
4. **Benchmarking:** It serves as a reliable baseline. You can use a brute force solution to verify the correctness of a faster, more complex algorithm or to compare their runtimes.

---

## 2. Core Problem Categories in Brute Force

When practicing brute force, problems generally fall into four main categories:

### A. Elementary & Combinatorial Problems
* **Exponentiation ($a^n$):** Multiplying $a$ by itself $n$ times directly follows the definition of power. Time complexity: $\Theta(n)$.
* **Pluses and Minuses (Sign Assignment):** Placing $+$ or $-$ signs between $n$ numbers to reach a target sum requires testing every possible sign combination. Since there are 2 choices per position, the search space grows exponentially: $\Theta(2^n)$.

### B. Sorting Algorithms
* **Selection Sort:** Scans the unsorted portion of the array to find the minimum element and swaps it into its correct position at the front. Always takes $\Theta(n^2)$ comparisons regardless of the initial order of elements.
* **Bubble Sort:** Repeatedly steps through the list, compares adjacent elements, and swaps them if they are in the wrong order, causing larger elements to "bubble up" to the end. Worst and average time complexity: $\Theta(n^2)$.

### C. Searching & String Matching
* **Linear (Sequential) Search:** Checks every element in a list one by one from start to finish until the target is found or the list ends.
* **Brute Force String Matching:** Given a text of length $n$ and a pattern of length $m$, aligns the pattern at every possible starting position ($0$ to $n - m$) in the text and compares characters one by one. Worst-case time complexity: $O(n \cdot m)$.

### Minimal Example: Linear Search (Pseudocode)
To keep things clean so you can implement the other algorithms yourself, here is the single foundational pseudocode example showing the pure brute force mindset:

```text
ALGORITHM LinearSearch(A[0..n-1], target)
    // Input: An array A of n elements and a target value
    // Output: Index of the target if found, otherwise -1

    for i <- 0 to n - 1 do
        if A[i] == target then
            return i
    return -1
```
* **Time Complexity:** Best case $\Omega(1)$ (found at index 0), Worst & Average case $\Theta(n)$.

---

## 3. Exhaustive Search

**Exhaustive Search** is a brute force approach specifically used for **combinatorial optimization problems** (problems that ask you to find the *best* combination, subset, or permutation that satisfies certain constraints).

### How It Works
1. Systematically generate **every single possible candidate solution** in the search space.
2. Check if each candidate satisfies the problem's constraints (feasibility).
3. Keep track of the best valid candidate found so far (optimality).

### 0/1 Knapsack Problem (Brute Force Perspective)
* **The Problem:** Given $n$ items, each with a weight $w_i$ and a value $v_i$, and a knapsack with maximum weight capacity $W$, find the most valuable subset of items that fits into the knapsack.
* **Exhaustive Search Approach:** Generate all $2^n$ possible subsets of the $n$ items. For each subset, calculate its total weight and total value. Discard subsets whose total weight exceeds $W$, and select the valid subset with the maximum value.
* **Time Complexity:** $\Theta(2^n)$, because generating all subsets of an $n$-element set takes exponential time.
* **Note on Paradigms:** *0/1 Knapsack* is a problem, not an algorithm. While Exhaustive Search solves it in $\Theta(2^n)$ time by checking all subsets, **Dynamic Programming** solves the exact same problem much faster in $O(n \cdot W)$ time by storing subproblem results in a table.

---

## 4. Graph Theory Essentials

A graph $G = (V, E)$ consists of a set of **vertices (nodes)** $V$ and a set of **edges** $E$ connecting pairs of vertices.

### Key Terminology
* **Undirected vs. Directed Graph:** In an undirected graph, edges have no direction ($(u, v)$ is the same as $(v, u)$). In a directed graph (digraph), edges are ordered pairs $(u, v)$ pointing from $u$ to $v$.
* **Degree of a Vertex:**
  * In an undirected graph, $\deg(v)$ is the number of edges incident to $v$.
  * In a directed graph, **in-degree** is the number of incoming edges, and **out-degree** is the number of outgoing edges.
* **Path & Cycle:** A path is a sequence of vertices connected by edges. A **cycle** is a path that starts and ends at the same vertex without repeating other vertices or edges.
* **Connected Graph:** An undirected graph is connected if there is a path between every pair of vertices. Otherwise, it is divided into **Connected Components**.

### Graph Representations
| Representation | Space Complexity | Check if edge $(u,v)$ exists | Find all neighbors of $u$ | Best Used For |
| :--- | :--- | :--- | :--- | :--- |
| **Adjacency Matrix** | $\Theta(|V|^2)$ | $\Theta(1)$ | $\Theta(|V|)$ | **Dense graphs** ($|E| \approx |V|^2$) |
| **Adjacency List** | $\Theta(|V| + |E|)$ | $O(\deg(u))$ | $\Theta(\deg(u))$ | **Sparse graphs** ($|E| \ll |V|^2$) |

---

## 5. Graph Traversal Algorithms

Graph traversal means visiting every vertex and exploring every edge in a graph systematically. To prevent infinite loops in graphs with cycles, vertices are tracked using three states:
1. **Undiscovered (White):** Not visited yet.
2. **Discovered (Gray):** Visited for the first time, currently being explored.
3. **Processed (Black):** Fully explored (all adjacent vertices have been checked).

### A. Breadth-First Search (BFS)
* **Core Idea:** Explores the graph **level by level** (ripples outward from the starting vertex). It visits all neighbors at distance $k$ before visiting any vertex at distance $k + 1$.
* **Data Structure:** **Queue (FIFO - First In, First Out)**.
* **Time Complexity:** $\Theta(|V| + |E|)$ using an Adjacency List; $\Theta(|V|^2)$ using an Adjacency Matrix.
* **Primary Applications:**
  * Finding the **shortest path** (minimum number of edges) in an unweighted graph.
  * Finding all **Connected Components** in an undirected graph.
  * Checking if a graph is **Bipartite** (2-colorable).

### B. Depth-First Search (DFS)
* **Core Idea:** Explores **as deep as possible** along each branch before backtracking to the previous vertex to explore remaining unvisited paths.
* **Data Structure:** **Stack (LIFO - Last In, First Out)** or **Recursion** (call stack).
* **Timestamps:** DFS assigns two timestamps to each vertex $v$:
  * **Discovery time ($d[v]$):** When $v$ is first discovered (turns Gray).
  * **Finish time ($f[v]$):** When all neighbors of $v$ are finished (turns Black).
* **Time Complexity:** $\Theta(|V| + |E|)$ using an Adjacency List; $\Theta(|V|^2)$ using an Adjacency Matrix.
* **Edge Classification (During DFS):**
  * **Tree Edge:** Edge used to discover a new unvisited vertex.
  * **Back Edge:** Edge connecting a vertex to one of its ancestors in the DFS tree.
  * **Forward Edge:** Non-tree edge connecting a vertex to a descendant in the DFS tree (directed graphs only).
  * **Cross Edge:** All other edges (connecting vertices in different branches or trees).
* **Primary Applications:**
  * **Cycle Detection:** A graph contains a cycle if and only if DFS encounters a **Back Edge**.
  * **Topological Sorting** of a Directed Acyclic Graph (DAG).
  * Finding Strongly Connected Components.

---

## 6. Complexity Summary Table

| Algorithm / Problem | Approach / Data Structure | Time Complexity | Space Complexity |
| :--- | :--- | :--- | :--- |
| **Selection Sort** | Brute Force (Repeated Min) | $\Theta(n^2)$ | $\Theta(1)$ |
| **Bubble Sort** | Brute Force (Adjacent Swaps) | $\Theta(n^2)$ | $\Theta(1)$ |
| **Linear Search** | Brute Force (Sequential) | $\Theta(n)$ | $\Theta(1)$ |
| **String Matching** | Brute Force (Sliding Window) | $O(n \cdot m)$ | $\Theta(1)$ |
| **0/1 Knapsack** | Exhaustive Search (All Subsets) | $\Theta(2^n)$ | $\Theta(n)$ |
| **BFS** | Queue (Level-by-Level) | $\Theta(|V| + |E|)$ | $\Theta(|V|)$ |
| **DFS** | Stack / Recursion (Deep-First) | $\Theta(|V| + |E|)$ | $\Theta(|V|)$ |