# Problem: Given n items with weights and values, and a knapsack of capacity M, maximize the total value in the knapsack when taking fractions of items is allowed.
capacity = 25
items = [
    # (name, weight, price)
    ("Pearl", 20, 10),
    ("Gold", 5, 5),
    ("Silver", 15, 5),
    ("Diamonds", 5, 15)
]

def main():
    sorted_items = sorted(items,key= lambda x : x[-1]/x[1], reverse=True)
    remainder = capacity
    total_prices = 0
    used_items = []

    for item in sorted_items:
        weight = 0
        if remainder == 0:
            break
        elif remainder >= item[1]:
            weight = item[1]
            remainder -= item[1]
        elif remainder < item[1]:
            weight = remainder
            remainder -= remainder
            
        used_items.append((item[0],weight,weight*(item[-1]/item[1])))
        total_prices += weight*(item[-1]/item[1])

    print(used_items)
    print(total_prices)

main()

# Complexity: Time O(n log n) because sorting n items by value/weight ratio takes O(n log n) and the for loop takes O(n).
# Space Complexity: O(n) to store sorted_items and the used_items result list.