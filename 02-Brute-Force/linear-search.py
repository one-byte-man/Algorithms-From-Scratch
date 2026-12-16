# # Problem: Given an unsorted list of n elements and a target value k, find the index of the first occurrence of k in the list, or return -1 if k is not present.

arr = [42, 17, 8, 99, 23, 8, 54, 12, 90, 123, 82, 28, 53, 124, 52, 10, 198]
target = 10

def linear_search(arr,target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

def main():
    #target = input("Enter a number: ")
    index = linear_search(target=target,arr=arr)
    if index > -1:
        print(f"There is {target} in index {index}.")
    else:
        print(f"There is no {target} in index {index}.")
main()

# Complexity: O(n)
# Space Complexity: Total Space = O(n), Auxiliary Space = O(1)