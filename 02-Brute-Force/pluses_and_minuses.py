# Problem: Given an array A of n integers and a target sum S, 
# determine all valid expressions (or count how many ways) formed by placing '+' or '-' signs before each element in A such that the resulting sum equals S.

numbers = [1, 2, 3, 4]
target = 4

# For each number we can make it positive or negative (-X +X)
# We have 4 numbers so total is 2*2*2*2 posibilites. so our formula is 2^n posibilities
# it is similar to binary. like 101 + 1 = 110 so we can thought 0 is - and 1 is +

def pluses_and_minuses(nums,target):
    n = len(nums)
    results = []

    for x in range(2**n): # --> 15 2^n -1
        binary = str(bin(x)[2:])
        sign = (n - len(binary))*"0" + binary
        if sign == "1"*n: return results
        total = 0
        pattern = ""
        for i in range(n):
            if sign[i] == "0":
                total -= nums[i]
                pattern += "-" + str(nums[i])
            else:
                total += nums[i]
                pattern += "+" + str(nums[i])
        if total == target:
            results.append(pattern)

    return results

def pluses_and_minuses_rec(nums, target):
    results = []

    def backtrack(index, current_sum, expr):
        if index == len(nums):
            if current_sum == target:
                results.append(expr)
            return
        
        # Way '+'
        backtrack(index + 1, current_sum + nums[index], f"{expr}+{nums[index]}")
        # Way '-'
        backtrack(index + 1, current_sum - nums[index], f"{expr}-{nums[index]}")

    backtrack(0, 0, "")
    return results


def main():
    valids = pluses_and_minuses(numbers,target)
    print(valids)
    valids1 = pluses_and_minuses_rec(numbers,target)
    print(valids1)

main()

# Complexity: O(n.2^n) for both pluses_and_minuses_rec and pluses_and_minuses
# Space Complexity: Total Space = O(n), Auxiliary Space = O(n)