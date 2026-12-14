# Problem: Given a set of characters and their frequencies, construct a prefix-free binary code that minimizes the total number of bits required to encode the data.

frequencies = {
    "A": 25,
    "U": 2,
    "B": 10,
    "M": 13,
    "K": 7,
    "T": 5,
    "E": 18,
    "L": 1
}

class Node:
    def __init__(self, char, freq, left=None, right=None):
        self.char = char
        self.freq = freq
        self.left = left
        self.right = right

def generate_codes(node, current_code="", codes=None):
    if codes is None:
        codes = {}
    if node is None:
        return codes

    if node.char is not None:
        codes[node.char] = current_code
        return codes

    generate_codes(node.left, current_code + "1", codes) # recursive
    generate_codes(node.right, current_code + "0", codes)
    return codes

def main():
    nodes = [Node(char, freq) for char, freq in frequencies.items()]

    while len(nodes) > 1:
        nodes = sorted(nodes, key=lambda x: x.freq, reverse=True)
        n1 = nodes.pop()
        n2 = nodes.pop()

        merged = Node(None, n1.freq + n2.freq, left=n2, right=n1)
        nodes.append(merged)

    root = nodes[0]
    codes = generate_codes(root)

    print(f"{'Char':<6} | {'Freq':>4} | {'Code':<8} | {'Bits':>4}")
    print("-" * 31)

    total_bits = 0
    for char, code in codes.items():
        bits = frequencies[char] * len(code)
        total_bits += bits
        print(f"{char:<6} | {frequencies[char]:>4} | {code:<8} | {bits:>4}")

    print("-" * 31)
    print(f"{'Total encoded bits:':<24} {total_bits:>4}")


main()

# Complexity: Time O(n^2 log n) because the while loop runs n-1 times and calls sorted() (O(n log n)) on each step; tree traversal is O(n).
# Space Complexity: O(n) to store the binary tree nodes, recursion call stack, and generated bit codes.