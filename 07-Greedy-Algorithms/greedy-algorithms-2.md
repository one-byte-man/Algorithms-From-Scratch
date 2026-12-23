# Greedy Algorithms II: MST & Shortest Paths

In this guide, we cover three fundamental greedy graph algorithms using our custom example graph:

1. **Kruskal's Algorithm** (Minimum Spanning Tree)
2. **Prim's Algorithm** (Minimum Spanning Tree)
3. **Dijkstra's Algorithm** (Single-Source Shortest Paths)

---

## 1. Example Graph

![Custom Graph Example](\Algorithms-From-Scratch\assets\greedy_graph.png)

### Graph Properties

- **Nodes ($|V| = 8$):** `A, B, C, D, E, F, G, H`
- **Edges ($|E| = 11$):** Undirected, connected, and weighted.
- **MST Goal:** Connect all 8 nodes with **$7$ edges** ($|V| - 1$), no cycles, and minimum total weight.

### Sorted Edge List (Ascending Order)

1.  `(A, F)` = 2
2.  `(B, C)` = 2
3.  `(A, B)` = 3
4.  `(C, G)` = 3
5.  `(B, D)` = 4
6.  `(G, H)` = 4
7.  `(F, D)` = 5
8.  `(B, G)` = 6
9.  `(D, E)` = 6
10. `(D, H)` = 8
11. `(E, H)` = 10

---

## 2. Core Idea: Greedy Choice Property (Safe Edge)

- **Cut $(S, V - S)$:** Splits the graph's vertices into two disjoint groups.
- **Crossing a cut:** An edge with one endpoint in $S$ and the other in $V - S$.
- **Respecting a cut:** None of our already-selected edges ($A$) cross the cut.
- **Theorem:** If $(u, v)$ is the **lightest edge** crossing a cut that respects $A$, then adding $(u, v)$ to $A$ is always **safe** (it is part of some MST).

---

## 3. Kruskal's Algorithm (with Union-Find)

**Idea:** Focus on **edges**. Sort all edges from smallest to largest and add an edge if it does not create a cycle.

**Why Union-Find?** It quickly checks whether two nodes are already connected (same group/root) in nearly $O(1)$ time:

- `Find(u) == Find(v)` → Same group → **Cycle! Skip it.**
- `Find(u) != Find(v)` → Different groups → **Add edge & `Union(u, v)`.**

### Walkthrough

| Step  | Edge (Weight) | `Find(u)` vs `Find(v)` | Action           | Merged Groups              |
| :---- | :------------ | :--------------------- | :--------------- | :------------------------- |
| **1** | `(A, F)` — 2  | Different              | **ADD (1/7)**    | `{A, F}`                   |
| **2** | `(B, C)` — 2  | Different              | **ADD (2/7)**    | `{A, F}`, `{B, C}`         |
| **3** | `(A, B)` — 3  | Different              | **ADD (3/7)**    | `{A, F, B, C}`             |
| **4** | `(C, G)` — 3  | Different              | **ADD (4/7)**    | `{A, F, B, C, G}`          |
| **5** | `(B, D)` — 4  | Different              | **ADD (5/7)**    | `{A, F, B, C, G, D}`       |
| **6** | `(G, H)` — 4  | Different              | **ADD (6/7)**    | `{A, F, B, C, G, D, H}`    |
| **7** | `(F, D)` — 5  | **Same group**         | **SKIP (Cycle)** | —                          |
| **8** | `(B, G)` — 6  | **Same group**         | **SKIP (Cycle)** | —                          |
| **9** | `(D, E)` — 6  | Different              | **ADD (7/7)**    | `{A, B, C, D, E, F, G, H}` |

- **Selected Edges:** `(A, F), (B, C), (A, B), (C, G), (B, D), (G, H), (D, E)`
- **Total MST Weight:** $2 + 2 + 3 + 3 + 4 + 4 + 6 = \mathbf{24}$
- **Time Complexity:** $O(|E|\log|E|)$

---

## 4. Prim's Algorithm

**Idea:** Focus on **vertices**. Start from one node (`A`) and grow a single tree by always picking the cheapest edge connecting a visited node ($S$) to an unvisited node ($V - S$), using a **Min Priority Queue**.

### Walkthrough (Start: `A`)

| Step  | Visited Nodes ($S$)     | Lightest Edge Crossing Cut | Added Node |
| :---- | :---------------------- | :------------------------- | :--------- |
| **1** | `{A}`                   | `(A, F)` — 2               | **F**      |
| **2** | `{A, F}`                | `(A, B)` — 3               | **B**      |
| **3** | `{A, F, B}`             | `(B, C)` — 2               | **C**      |
| **4** | `{A, F, B, C}`          | `(C, G)` — 3               | **G**      |
| **5** | `{A, F, B, C, G}`       | `(B, D)` — 4               | **D**      |
| **6** | `{A, F, B, C, G, D}`    | `(G, H)` — 4               | **H**      |
| **7** | `{A, F, B, C, G, D, H}` | `(D, E)` — 6               | **E**      |

- **Selected Edges:** `(A, F), (A, B), (B, C), (C, G), (B, D), (G, H), (D, E)`
- **Total MST Weight:** $2 + 3 + 2 + 3 + 4 + 4 + 6 = \mathbf{24}$
- **Time Complexity:** $O(|E|\log|V|)$

---

## 5. Dijkstra's Algorithm (Shortest Paths)

**Idea:** Find the **shortest path from a single source (`A`) to all other nodes** (works when edge weights are non-negative).

At each step, pick the unvisited node with the smallest accumulated distance (`dis[]`) and **relax** its neighbors:

$$
\text{if } v.\text{dis} > u.\text{dis} + w(u, v) \implies v.\text{dis} = u.\text{dis} + w(u, v)
$$

### Walkthrough (Start: `A`)

Initial distances: `A = 0`, all other nodes = `∞`.

| Step  | Popped Node (`dis`) | Neighbor Relaxations                     | Updated `dis[]` & Parent |
| :---- | :------------------ | :--------------------------------------- | :----------------------- |
| **1** | **A (0)**           | `F: 0+2=2`, `B: 0+3=3`                   | `F=2 (A)`, `B=3 (A)`     |
| **2** | **F (2)**           | `D: 2+5=7`                               | `D=7 (F)`                |
| **3** | **B (3)**           | `C: 3+2=5`, `D: 3+4=7` (tie), `G: 3+6=9` | `C=5 (B)`, `G=9 (B)`     |
| **4** | **C (5)**           | `G: 5+3=8` ($< 9$, update!)              | `G=8 (C)`                |
| **5** | **D (7)**           | `E: 7+6=13`, `H: 7+8=15`                 | `E=13 (D)`, `H=15 (D)`   |
| **6** | **G (8)**           | `H: 8+4=12` ($< 15$, update!)            | `H=12 (G)`               |
| **7** | **H (12)**          | `E: 12+10=22` ($> 13$, ignore)           | —                        |
| **8** | **E (13)**          | Done                                     | —                        |

### Final Shortest Distances from `A`

- `A = 0`, `F = 2`, `B = 3`, `C = 5`, `D = 7`, `G = 8`, `H = 12`, `E = 13`

> **Why is the total weight different?** Because `A → F → D` ($2+5=7$) and `A → B → D` ($3+4=7$) tie for the shortest distance to `D`, Dijkstra may keep `(F, D) = 5` instead of `(B, D) = 4`. That gives a shortest-path tree with a total edge weight of **25** instead of the MST weight of **24**!

---

## 6. Quick Comparison

| Feature                 | Kruskal                          | Prim                           | Dijkstra                                 |
| :---------------------- | :------------------------------- | :----------------------------- | :--------------------------------------- |
| **Goal**                | Minimum Spanning Tree (MST)      | Minimum Spanning Tree (MST)    | Single-Source Shortest Paths (SSSP)      |
| **Selection Rule**      | Cheapest edge overall (no cycle) | Cheapest edge leaving the tree | Smallest **total distance** from source  |
| **Data Structure**      | Union-Find (Disjoint Set)        | Min Priority Queue             | Min Priority Queue                       |
| **Time Complexity**     | \$O(                             | E                              | \\log                                    |
| **Best Use Case**       | Sparse graphs (few edges)        | Dense graphs (many edges)      | Non-negative shortest paths              |
| **Result on Our Graph** | Total weight: **24**             | Total weight: **24**           | Total tree weight: **25** (or 24 on tie) |
