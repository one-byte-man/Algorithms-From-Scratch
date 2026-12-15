# Problem: Given an amount of money M and a set of coin denominations, make change for M using the minimum total number of coins.

# Case 1: Standard US Coins (Optimal Solution)
amount_1 = 147
coins_1 = [1, 25, 5, 10]

# Case 2: Non-Canonical Coin System (Greedy Fails to Find Optimal!)
amount_2 = 24
coins_2 = [1, 10, 6]

def get_coins(amount,coins):
    remainder = amount
    used_coins = {}
    coins = sorted(coins, reverse= True)
    for coin in coins:
        used_coins[coin] = remainder // coin
        remainder = remainder % coin

    return used_coins

def display(output):
    total_coins = 0
    for n in output.keys():
        total_coins += output[n]
        if output[n] > 0:
            print(f"{output[n]} coins of {n}")
    print(f"Required number of coins: {total_coins}\n")


def main():
    result1 = get_coins(amount_1,coins_1)
    result2 = get_coins(amount_2,coins_2)
    display(result1)    # 9 ,it is the optimal
    display(result2)    # 6 ,it is not the optimal because we can gives 4 coins of 6 so the result is 4, 
                        # so what can we do? we can solving case 2 with dynamic programming

main()

# Complexity: Time O(n log n) because sorting n coin denominations takes O(n log n) and the single for loop takes O(n).
# Space Complexity: O(n) to store the sorted coins list and the used_coins dictionary.