# Greedy Algorithms I

## 1. Why Greedy Algorithms? (Core Philosophy)

In optimization problems—where we want to maximize or minimize a certain value under specific constraints—exploring every possible combination (Brute Force) usually leads to exponential time complexity ($O(2^n)$ or $O(n!)$). **Greedy Algorithms** exist to solve such optimization problems significantly faster by avoiding exhaustive search.

- **Myopic Decision-Making:** A greedy algorithm builds a solution step by step, always choosing the option that looks best **at the current moment** (locally optimal choice) without worrying about past choices or future consequences.
- **No Backtracking:** Once a choice is made, it is never reconsidered or undone (unlike Dynamic Programming or Backtracking).
- **The Golden Rule (Greedy-Choice Property):** Because a greedy strategy is short-sighted, it does **not** work for every problem (e.g., 0/1 Knapsack or arbitrary coin systems). To use a greedy algorithm safely, we must prove mathematically that making locally optimal choices guarantees a **globally optimal** solution.

### General Structure of a Greedy Algorithm

1. **Selection / Priority Rule:** Define a local criterion to pick the "best" candidate at each step (often achieved by sorting the input first).
2. **Feasibility Check:** Verify whether adding the chosen candidate violates any problem constraints.
3. **Solution Update:** If feasible, add the candidate to the solution set and update the current state; otherwise, discard it and move on.

---

## 2. Canonical Example: Interval Scheduling

### Problem Definition

- **Input:** A set of $n$ requests (intervals) $I_1, I_2, \dots, I_n$, where each interval $I_i$ has a start time $s_i$ and a finish time $f_i$ ($s_i < f_i$).
- **Constraint:** Two intervals $I_i$ and $I_j$ are **compatible** if they do not overlap ($f_i \le s_j$ or $f_j \le s_i$). Only one interval can use the resource at a time.
- **Goal:** Find a subset $S$ of mutually compatible intervals of **maximum size** (maximize the count of scheduled intervals).

### Choosing the Right Priority Rule

To apply the greedy paradigm, we need a priority rule that leaves the resource free as soon as possible for remaining requests:

1. **Earliest Start Time ($s_i$):** _Fails._ An interval that starts very early might also last the entire day, blocking all other compatible intervals.
2. **Shortest Duration ($f_i - s_i$):** _Fails._ A short interval might sit right in the middle of two longer, non-overlapping intervals (e.g., `[4, 7]` blocking `[1, 6]` and `[6, 10]`), reducing the total count from 2 to 1.
3. **Earliest Finish Time ($f_i$):** _Optimal._ Picking the interval that finishes earliest frees up the resource at the earliest possible time, maximizing the remaining available window for subsequent intervals.

### Data Structure & Algorithm (Pseudocode)

By storing intervals as objects/tuples `(start, finish)` in a linear array, we can sort them in-place by finish time and perform a single linear pass.

```text
Algorithm IntervalScheduling(intervals)
// Input: A list of n intervals I_1, ..., I_n with start (s_i) and finish (f_i) times
// Output: Maximum-size subset S of mutually compatible intervals

Sort intervals by finish time in ascending order (f_1 <= f_2 <= ... <= f_n)
S ← empty list
last_finish ← -infinity

for i ← 1 to n do
    if intervals[i].start >= last_finish then
        append intervals[i] to S
        last_finish ← intervals[i].finish

return S
```

### Proof of Correctness (Exchange Argument)

To prove the **Greedy-Choice Property**, we show that the first greedy choice $I_1$ (the interval with the earliest finish time) is always part of at least one optimal solution:

1. Assume by contradiction that there is an optimal solution $S$ that does **not** contain $I_1$.
2. Let $I_i^{\ast}$ be the interval in $S$ with the earliest finish time. Since $I_1$ has the minimum finish time among all intervals, we know that $f_1 \le f_i^{\ast}$.
3. Replace $I_i^{\ast}$ with $I_1$ to form a new set $S' = (S \setminus \{I_i^{\ast}\}) \cup \{I_1\}$.
4. Since $f_1 \le f_i^{\ast}$, $I_1$ finishes no later than $I_i^{\ast}$, meaning it cannot overlap with any other interval in $S$. Thus, $S'$ is still valid and $|S'| = |S|$, proving that choosing $I_1$ is always safe. Repeating this inductively proves optimality for the entire algorithm.

### Complexity Analysis

- **Time Complexity:**
  - Sorting $n$ intervals by finish time takes $O(n \log n)$.
  - Scanning through the sorted list once to select compatible intervals takes $O(n)$.
  - Overall dominant time complexity: **$O(n \log n)$**.
- **Space Complexity:** **$O(1)$** auxiliary space if sorted in-place (or **$O(n)$** to store the output subset $S$).

---

## 3. Summary: When to Use Greedy?

- **Pros:** Simple to design, easy to implement, and very fast (typically $O(n \log n)$ due to sorting or priority queues).
- **Cons:** Fails when local optimality does not lead to global optimality (requires rigorous proof via Exchange Argument or "Greedy Stays Ahead").
