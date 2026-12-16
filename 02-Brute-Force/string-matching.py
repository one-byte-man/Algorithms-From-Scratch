# Problem: Given a text string T of length n and a pattern string P of length m (m <= n), 
# find all starting indices in T where P occurs as a contiguous substring using brute-force character-by-character comparison.

text = "ABABDABACDABABCABAB"
pattern = "ABABCABAB"

def string_matching(text, word):
    n = len(text)
    m = len(word)
    indices = []

    for i in range(n - m + 1):
        j = 0
        while j < m and word[j] == text[i + j]:
            j += 1
        if j == m:
            indices.append(i)

    return indices

def main():
    index = string_matching(text,pattern)
    print(index)
    print(text[index[0]:index[0] + len(pattern)])

main()

# Complexity: Worst Case = O(n * m), Best Case = Omega(n)
# Space Complexity: Total Space = O(n + m), Auxiliary Space = O(1)
