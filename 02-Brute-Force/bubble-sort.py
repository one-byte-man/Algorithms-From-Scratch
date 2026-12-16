# Problem: Given an unsorted array A of n elements, sort A in non-decreasing (ascending) order by repeatedly stepping through the list,
# comparing adjacent elements, and swapping them if they are in the wrong order.

arr = [51, 14, 28, 3, 42, 9, 19, 35, 7]
arr1 = [x for x in range(10)]

def bubble_sort(array):
    for i in range(len(array)):
        swapped = False
        for j in range(len(array)-1):
            if array[j] > array[j+1]:
                swapped = True
                array[j], array[j+1] = array[j+1], array[j]
        #print(array)
        if swapped == False:
            break
    return array

def main():
    array = bubble_sort(arr)
    print(array)
    array1 = bubble_sort(arr1) # see helps of swapped variable
    print(array1)

main()

# Complexity: O(n^2)
# Space Complexity: Total Space = O(n), Auxiliary Space = O(1) swapped,i and j variables