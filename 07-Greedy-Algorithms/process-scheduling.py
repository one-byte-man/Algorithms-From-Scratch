# Problem: Given a single processor and n processes with known execution times, find an execution order that minimizes the average completion time.

processes = [
    # (process_id, execution_time)
    ("P1", 4),
    ("P2", 2),
    ("P3", 5),
    ("P4", 3)
]

def main():
    sorted_proc = sorted(processes, key= lambda x : x[-1])
    used_processes = [] # Process , it's finish time
    time = 0
    total = 0
    for process in sorted_proc:
        time += process[-1]
        total += time
        used_processes.append((process[0], time))

    average_compl_time = total / len(used_processes)
    print(used_processes)
    print(average_compl_time)

main()

# Complexity: Time O(n log n) because sorting n processes by execution time takes O(n log n) and the single for loop takes O(n).
# Space Complexity: O(n) to store sorted_proc and the used_processes list.