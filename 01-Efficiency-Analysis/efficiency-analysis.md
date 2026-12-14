# Efficiency Analysis of Algorithms

## 1. Theoretical Framework & RAM Model

To evaluate an algorithm's efficiency independently of hardware (CPU speed, memory architecture) and software (programming language, compiler), we use theoretical models rather than measuring actual execution time in seconds.

### The RAM (Random Access Machine) Model
- Memory consists of an infinite sequence of $w$-bit words ($w \ge \log n$).
- Instructions are executed **sequentially** (one after another, no parallel operations).
- Every **basic operation** (arithmetic operations `+`, `-`, `*`, `/`, `%`, memory read/write, comparisons `if`, function calls) takes **1 unit of constant time**.

### Measuring Input Size ($n$) & Basic Operation
- **Input Size ($n$):**
  - Searching, sorting, or finding the maximum in a list: number of elements in the list ($n$).
  - Matrix operations: dimension of the matrix ($n \times n$).
  - Numerical algorithms (e.g., primality testing): number of bits required to represent the number in binary ($\lfloor \log_2 n \rfloor + 1$).
- **Running Time Formula:** If $c_{op}$ is the execution time of the most frequently executed **basic operation** and $C(n)$ is the number of times it runs:
  $$T(n) \approx C(n) \cdot c_{op}$$
- **Order of Growth:** When doubling the input size ($2n$), constant factors cancel out ($\frac{T(2n)}{T(n)} \approx \frac{C(2n)}{C(n)}$), showing that the **rate of growth** for large $n$ determines efficiency.

### Best-Case, Worst-Case, and Average-Case Efficiencies
- **Worst-Case Efficiency:** The maximum number of steps the algorithm takes for any input of size $n$. It provides a guaranteed upper bound (e.g., in `LinearSearch`, when the target $x$ is at the end or not in the list: $T(n) = n + 1$).
- **Best-Case Efficiency:** The minimum number of steps for the most favorable input of size $n$ (e.g., in `LinearSearch`, when $x$ is the first element: $T(n) = 2$).
- **Average-Case Efficiency:** The expected number of steps over all possible random inputs ($E(X) = \sum p(s) \cdot X(s)$). Since input distributions are often unknown, **worst-case analysis** is the primary standard in algorithm analysis.

---

## 2. Asymptotic Notations ($O$, $\Omega$, $\Theta$)

Asymptotic notations classify functions according to their growth rates as $n \to \infty$, ignoring lower-order terms and leading constants.

1. **Big-Oh — $O(g(n))$ (Asymptotic Upper Bound):**
   - Represents functions that grow **at the same rate or slower** than $g(n)$.
   - **Formal Definition:** $f(n) = O(g(n))$ if there exist positive constants $C$ and $n_0$ such that $|f(n)| \le C \cdot |g(n)|$ for all $n \ge n_0$.
2. **Big-Omega — $\Omega(g(n))$ (Asymptotic Lower Bound):**
   - Represents functions that grow **at the same rate or faster** than $g(n)$.
   - **Formal Definition:** $f(n) = \Omega(g(n))$ if there exist positive constants $C$ and $n_0$ such that $|f(n)| \ge C \cdot |g(n)|$ for all $n \ge n_0$.
3. **Big-Theta — $\Theta(g(n))$ (Asymptotic Tight Bound):**
   - Represents functions that grow **at the exact same rate** as $g(n)$ (both upper and lower bounded).
   - **Formal Definition:** $f(n) = \Theta(g(n))$ if $C_1 \cdot |g(n)| \le |f(n)| \le C_2 \cdot |g(n)|$ for all $n \ge n_0$.

### Common Complexity Classes (Fastest to Slowest)
$$1 \prec \log n \prec n \prec n \log n \prec n^2 \prec n^3 \prec 2^n \prec n!$$

### Useful Rules for Combining Functions
- **Sum Rule:** $f_1(n) + f_2(n) = O(\max\{g_1(n), g_2(n)\})$ — The slower-growing (dominant) block determines the overall complexity.
- **Product Rule:** $f_1(n) \cdot f_2(n) = O(g_1(n) \cdot g_2(n))$ — Nested loops multiply their complexities.

### Worked Example 1: Proving Big-Oh with $C$ and $n_0$
- **Question:** Prove that $f(n) = 5n^2 + 3n + 1$ is $O(n^2)$ by finding valid constants $C$ and $n_0$.
- **Solution:**
  For all $n \ge 1$, we know that $n \le n^2$ and $1 \le n^2$. Substituting these upper bounds into $f(n)$:
  $$5n^2 + 3n + 1 \le 5n^2 + 3n^2 + n^2 = 9n^2$$
  Therefore, choosing **$C = 9$** and **$n_0 = 1$** satisfies $|f(n)| \le C \cdot |n^2|$ for all $n \ge 1$, proving $f(n) = O(n^2)$.

---

## 3. Worst-Case Analysis of Iterative Algorithms

To analyze algorithms containing loops:
1. Identify the input size $n$ and the **basic operation** inside the innermost loop.
2. Express the total number of executions as a summation ($\sum$) for the worst-case scenario.
3. Simplify the summation using standard arithmetic series formulas:
   $$\sum_{i=1}^{n} 1 = n, \qquad \sum_{i=1}^{n} i = \frac{n(n+1)}{2} \in O(n^2), \qquad \sum_{i=1}^{n} i^2 = \frac{n(n+1)(2n+1)}{6} \in O(n^3)$$

### Worked Example 2: Iterative Loop Analysis (`UniqueElements`)
- **Question:** Find the worst-case time complexity of the following algorithm that checks whether all elements in a list are distinct.

```text
Algorithm UniqueElements(A[1..n])
for i ← 1 to n - 1 do
    for j ← i + 1 to n do
        if A[i] = A[j] then
            return false
return true
```

- **Solution:**
  - **Basic Operation:** The comparison `A[i] = A[j]` inside the inner loop ($1$ unit operation).
  - **Worst-Case Scenario:** All elements are unique, so the algorithm never exits early and completes all iterations.
  - **Summation Setup & Evaluation:**
    $$T(n) = \sum_{i=1}^{n-1} \sum_{j=i+1}^{n} 1 = \sum_{i=1}^{n-1} \big(n - (i + 1) + 1\big) = \sum_{i=1}^{n-1} (n - i)$$
    $$T(n) = \sum_{i=1}^{n-1} n - \sum_{i=1}^{n-1} i = n(n - 1) - \frac{n(n - 1)}{2} = \frac{1}{2}n(n - 1) = \frac{1}{2}n^2 - \frac{1}{2}n$$
  - **Conclusion:** Taking the dominant term, the worst-case time complexity is **$O(n^2)$** (and $\Theta(n^2)$).

---

## 4. Analysis of Recursive Algorithms

When an algorithm calls itself on smaller subproblems, its running time is expressed as a **Recurrence Relation** (e.g., `BinarySearch`: $T(n) = T(n/2) + 1$; `MergeSort`: $T(n) = 2T(n/2) + n$).

### Method 1: Backward Substitution
We repeatedly substitute the recurrence into itself until we notice a general pattern at step $i$, then plug in the base case to solve for $i$ in terms of $n$.

#### Worked Example 3: Solving a Recurrence via Backward Substitution
- **Question:** Solve the recurrence $T(n) = 2T(n/2) + n$ with base case $T(n) = 1$ for $n \le 2$ (assuming $n = 2^k$).
- **Solution:**
  1. **Expand step by step:**
     $$T(n) = 2\big(2T(n/4) + n/2\big) + n = 2^2 T(n/2^2) + 2n$$
     $$T(n) = 2^2\big(2T(n/8) + n/4\big) + 2n = 2^3 T(n/2^3) + 3n$$
     Generalizing to step $i$:
     $$T(n) = 2^i T(n/2^i) + i \cdot n$$
  2. **Reach the base case ($n / 2^i = 2$):**
     $$n = 2^{i+1} \implies i + 1 = \log_2 n \implies i = \log_2 n - 1$$
  3. **Substitute $i$ back into the equation:**
     $$T(n) = 2^{\log_2 n - 1} T(2) + (\log_2 n - 1)n = \frac{n}{2}(1) + n\log_2 n - n = n\log_2 n - \frac{n}{2}$$
  - **Conclusion:** **$T(n) \in \Theta(n \log n)$**.

---

### Method 2: Recursion Tree (For Unequal Subproblems)
When subproblems have different sizes (e.g., $T(n) = T(n/3) + T(2n/3) + n$), we draw a tree of recursive calls, sum the cost at each level ($n$), and multiply by the longest path from root to leaf ($\log_{3/2} n$), yielding **$O(n \log n)$**.

---

### Method 3: The Master Theorem
For Divide-and-Conquer recurrences of the form:
$$T(n) = aT(n/b) + f(n) \quad \text{where } a \ge 1,\; b > 1$$
We compare the leaf work **$n^{\log_b a}$** against the root/combine work **$f(n)$**:

1. **Case 1 (Leaves Dominate):** If $f(n) = O(n^{\log_b a - \varepsilon})$ for some constant $\varepsilon > 0$, then:
   $$T(n) = \Theta(n^{\log_b a})$$
2. **Case 2 (Balanced Work):** If $f(n) = \Theta(n^{\log_b a} \cdot \log^k n)$ for some $k \ge 0$, then:
   $$T(n) = \Theta(n^{\log_b a} \cdot \log^{k+1} n)$$
3. **Case 3 (Root Dominates):** If $f(n) = \Omega(n^{\log_b a + \varepsilon})$ for some $\varepsilon > 0$, and $a f(n/b) \le c f(n)$ for some $c < 1$ and large $n$, then:
   $$T(n) = \Theta(f(n))$$

*(Note: The Master Theorem cannot be applied if $a < 1$, if $b \le 1$, or if the gap between $f(n)$ and $n^{\log_b a}$ is smaller than a polynomial factor $n^\varepsilon$.)*

#### Worked Example 4: Applying the Master Theorem
- **Question:** Find the asymptotic tight bound ($\Theta$) for $T(n) = 4T(n/2) + n^2$.
- **Solution:**
  - Identify the parameters: **$a = 4$**, **$b = 2$**, and **$f(n) = n^2$**.
  - Compute the critical exponent $n^{\log_b a}$:
    $$n^{\log_2 4} = n^2$$
  - Compare $f(n)$ with $n^{\log_b a}$: Since $f(n) = n^2 = \Theta(n^2 \cdot \log^0 n)$, this matches **Case 2** with $k = 0$.
  - Apply Case 2 formula:
    $$T(n) = \Theta(n^2 \cdot \log^{0+1} n) = \Theta(n^2 \log n)$$