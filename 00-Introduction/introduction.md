# Introduction to Algorithms

## What is an Algorithm?

- **Definition:** A sequence of **unambiguous** instructions for solving a given problem (Levitin).
- **Goal:** Obtain a required output for any legitimate input in a **finite amount of time**.

### Workflow

```text
              [ Problem ]
                   │
                   ▼
             [ Algorithm ]
                   │
                   ▼
[ Input ] ──► ( Computer ) ──► [ Output ]
```

### Key Requirements

- **Clarity:** Every step must be clear and exact.
- **Input Specification:** The format and boundaries of the input must be well-defined.

---

# Fundamentals of Algorithmic Problem Solving

Let's walk through the **6 steps of algorithmic problem solving** using a practical example.

> **Case Study:** A class of $N = 20$ students (`ID: 600–619`, name, midterm, final). We need each student's average, the passed/failed lists and counts ($\ge 60$), the top student, and the class average.

## Step 1: Understanding the Problem

Define valid inputs, rules, and expected outputs clearly before designing the solution.

- **Input:** A CSV file with $20$ records (`id, name, midterm, final`), scores between $0$ and $100$.
- **Rules:** $\text{Average} = (\text{Midterm} \times 0.4) + (\text{Final} \times 0.6)$, passing grade $\ge 60$.
- **Output:** Student averages, passed/failed lists with counts, top student, and overall class average.

**Sample Input (`students.csv`):**

```text
600,Ahmet Yilmaz,72,85
601,Zeynep Kaya,88,92
602,Mehmet Demir,45,50
603,Elif Sahin,64,70
604,Can Celik,30,40
... (+15 more)
```

> **Note on Tied Averages:** Handling tied highest averages is intentionally skipped here to keep the logic simple and focus on the fundamentals (assuming all averages are unique). _In a real-world app, this is a critical edge case you shouldn't miss!_

## Step 2: Deciding on Algorithm Design Techniques

Choose a general problem-solving strategy (e.g., _Brute-Force_, _Divide-and-Conquer_, _Greedy_, _Dynamic Programming_).

- **Our Choice — Brute-Force:** We must check every student to calculate their grade and the class average, so a simple **linear scan** from start to finish is best.
- **Why Others Don't Fit:** Splitting the data (_Divide-and-Conquer_) adds extra work without saving steps, while _Greedy_ and _Dynamic Programming_ are meant for optimization problems.

## Step 3: Choosing an Appropriate Data Structure

Pick a systematic way to organize and access data in memory.

- **Our Choice — Linear Data Structure (Array / Python List):**
  - We know the exact size ($N = 20$) and only read records sequentially without middle insertions/deletions. Contiguous lists are fast and memory-efficient.
- **Why Others Don't Fit:**
  - _Trees (Hierarchical):_ Used for parent-child hierarchies or fast $O(\log n)$ searches. Tracking the max score in one variable during our scan is much simpler.
  - _Graphs:_ Used for **many-to-many** connections (edges). Here, each student's grades are completely independent.

## Step 4: Specifying the Algorithm

Write the logic in **pseudocode**—a mix of plain English and code structures (`←` for assignment, `//` for comments). _(Actual coding happens right after this 6-step process.)_

```text
// Helper Function: Reads and parses student records
Algorithm ReadFile(filename)
// Input: Text file with student records (id, name, midterm, final)
// Output: List of parsed student records
lines ← empty list
for each raw_line in filename do
    record ← split raw_line by ','
    append record to lines
return lines

// Helper Function: Computes weighted average
Algorithm CalculateAverage(midterm, final)
// Input: Numeric midterm and final grades (0-100)
// Output: Weighted average
return (midterm * 0.4) + (final * 0.6)

// Main Algorithm
Algorithm EvaluateClassGrades(filename)
// Input: File with N = 20 student records (unique averages)
// Output: Passed/failed lists & counts, class average, top student
lines ← ReadFile(filename)
passed_students ← empty list
failed_students ← empty list
total_averages ← 0
max_avg ← -1
best_student ← null

for each student in lines do
    midterm ← float(student[2])
    final ← float(student[3])
    avg ← CalculateAverage(midterm, final)
    append avg to student
    total_averages ← total_averages + avg

    if avg > max_avg then
        max_avg ← avg
        best_student ← student

    if avg >= 60 then
        append student to passed_students
    else
        append student to failed_students

print "Passed Students:", passed_students
print "Passed Count:", length(passed_students)
print "Failed Students:", failed_students
print "Failed Count:", length(failed_students)
print "Most Successful Student:", best_student
print "Overall Class Average:", total_averages / length(lines)
```

## Step 5: Proving the Correctness of the Algorithm

Working on one example doesn't prove an algorithm is always right. We must verify it works for _all_ valid inputs.

1. **Termination:** There are $N = 20$ lines, so the loop ends in $N$ steps.
2. **Loop Invariant:** After step $k$, `total_averages` holds the sum of the first $k$ students, `passed_students` and `failed_students` correctly split those $k$ records, and `best_student` has the highest average among them. At $k = N$, the entire output is proven valid.

## Step 6: Evaluating the Efficiency of the Algorithm

Measure how running time and memory scale as input size $n$ grows.

- **Time Complexity — $O(n)$ (Linear Time):**
  - There are no nested loops. Reading ($n$), processing ($n$), and printing ($\le n$) run sequentially ($\approx 3n$ steps). Dropping constants gives $O(n)$, which is optimal since every student must be checked once.
- **Space Complexity — $O(n)$ (Linear Space):**
  - Storing `lines` takes $n$ space, and `passed_students` + `failed_students` take $n$ space combined. Helper variables take $O(1)$, giving $O(n)$ total memory.
