# Problem: Given a single processor and n processes, each with a processing time (t_i) and a deadline (d_i), schedule all processes to minimize the maximum lateness.

# Main Case: 4 processes from lecture slides
processes = [
    # (process_id, processing_time, deadline)
    ("P1", 4, 6),
    ("P2", 2, 4),
    ("P3", 5, 10),
    ("P4", 3, 8)
]

# Counter-Example 1: Proves Shortest Processing Time (t_i) fails
counter_processing_time = [
    ("P1", 1, 12),
    ("P2", 5, 5)
]

# Counter-Example 2: Proves Smallest Slack Time (d_i - t_i) fails
counter_slack_time = [
    ("P1", 1, 2),   # slack = 1
    ("P2", 5, 5)    # slack = 0 (tie keeps P1 first -> suboptimal)
]

def calculate_lateness(procs, key_func):
    used_processes = []  #  # id and it's latency time () , )
    sorted_processes = sorted(procs, key=key_func)
    time = 0
    max_latency = 0

    for process in sorted_processes:
        time += process[1]
        latency = max(0, time - process[-1])
        used_processes.append((process[0], latency))
        if max_latency < latency:
            max_latency = latency

    return used_processes, max_latency

def main():
    # lets try for both smallest processing_time and smallest deadline on the main case
    print("Main Case:")
    schedule_pt, max_lat_pt = calculate_lateness(processes, lambda x: x[1])    # by processing time
    schedule_dl, max_lat_dl = calculate_lateness(processes, lambda x: x[-1])   # by deadline
    print(f"PT Schedule: {schedule_pt}\nMax Lateness: {max_lat_pt}")
    print(f"DL Schedule: {schedule_dl}\nMax Lateness: {max_lat_dl}\n")

    # As we can see, both give the same max lateness (4) here!
    # So why do we choose earliest deadline instead of smallest processing time (or slack time)?
    # Let's prove why the other two strategies fail using counter-examples:

    print("Counter-Example 1: Processing Time vs Deadline")
    schedule_pt2, lat_pt = calculate_lateness(counter_processing_time, lambda x: x[1])           # by processing time
    schedule_dl1, lat_dl1 = calculate_lateness(counter_processing_time, lambda x: x[-1])        # by deadline
    print(f"PT Schedule: {schedule_pt2}\nMax Lateness: {lat_pt}")
    print(f"DL Schedule: {schedule_dl1}\nMax Lateness: {lat_dl1}\n")

    print("Counter-Example 2: Slack Time vs Deadline")
    schedule_slack, lat_slack = calculate_lateness(counter_slack_time, lambda x: x[-1] - x[1])  # by slack time
    schedule_dl2, lat_dl2 = calculate_lateness(counter_slack_time, lambda x: x[-1])             # by deadline
    print(f"SL Schedule: {schedule_slack}\nMax Lateness: {lat_slack}")
    print(f"DL Schedule: {schedule_dl2}\nMax Lateness: {lat_dl2}\n")
    
main()

# Complexity: Time O(n log n) per run because sorting n processes takes O(n log n) and the single for loop takes O(n).
# Space Complexity: O(n) to store sorted_processes and the used_processes list.