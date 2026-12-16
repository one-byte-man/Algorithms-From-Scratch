# Problem: Given an unsorted array A of n elements, 
# sort A in non-decreasing (ascending) order by repeatedly finding the minimum element from the unsorted part and putting it at the beginning.

arr = [64, 25, 12, 22, 11, 12, 90, 100, 24, 67, 82, 23, 97]

def selection_sort(array):
    for k in range(len(array)):
        min_value = k
        for i in range(k,len(array)):
            if array[min_value] > array[i]:
                min_value = i
        array[min_value], array[k] = array[k], array[min_value]
    return array


def main():
    array = selection_sort(arr)
    print(array)
main()

# Complexity: O(n^2)
# Space Complexity: Total Space = O(n), Auxiliary Space = O(1)