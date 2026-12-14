# Problem: Given a set of meetings with start and finish times, schedule the maximum number of non-overlapping meetings in a single room.
# Time:  0 1 2 3 4 5 6 7 8 9 10 11 12 13 14
# I6:                |---|                  (6, 8)
# I1:    |-------------|                    (0, 7)
# I8:                           |---------| (11, 14)
# I3:        |---------|                    (2, 7)
# I5:              |-------|                (5, 9)
# I2:      |-------|                        (1, 5)
# I7:                     |-----|           (8, 11)
# I4:            |-----|                    (4, 7)

intervals = [
    ("I6", 6, 8),
    ("I1", 0, 7),
    ("I8", 11, 14),
    ("I3", 2, 7),
    ("I5", 5, 9),
    ("I2", 1, 5),
    ("I7", 8, 11),
    ("I4", 4, 7)
]
#0    1   2  . . . n-2
#n-2 n-3 n-4 . . .  0    Complexity for buble_sort O(n) = (n-2) * (n-1) / 2 = n^2
def bubble_sort(arr): # we learn before
    n = len(arr)
    for i in range(n-1):
        for j in range(n-1-i):
            if arr[j+1][-1] < arr[j][-1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr


def main():
    #sorted_intervals = sorted(intervals, key= lambda x : x[-1]) 
    sorted_intervals = bubble_sort(intervals)
    print(sorted_intervals)
    result = []
    last_finish = -1
    for interval in sorted_intervals:
        if last_finish <= interval[1]:
            last_finish = interval[-1]
            result.append(interval)

    print(result)

main()

#Note: you can upgrade this by using a set of intervals in a .csv file. 
# maybe like there are 100 intervals and use all of them to find best sequence
# or maybe write a .txt file that include 7 days intervals and your algoritm find the best sequence for each day. 

# Complexity: Time O(n^2) because bubble_sort uses two nested loops ((n-1)*n/2), followed by a single O(n) scan loop.
# Space Complexity: O(n) to store the selected compatible intervals in the result list (sorting is done in-place).