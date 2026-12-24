# Given a nonzero number A and a nonnegative integer n, compute A^n

def exponentiation(A,n):
    result = 1
    for i in range(n):
        result *= A
    return result

def main():
    A = -3
    n = 3
    result = exponentiation(A,n)
    print(result)


main()

# Complexity: O(n)
# Space Complexity: Total Space = O(1), Auxiliary Space = O(1)

