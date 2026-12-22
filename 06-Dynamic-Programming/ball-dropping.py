
# Memoization
# memory = {(M,N):R}
# memory[(M,N)] = R
memory = {}

def ball(balls, floors):
    if floors == 0:
        return 0
    elif floors == 1:
        return 1
    elif balls == 1:
        return floors

    if (balls,floors) in memory:
        return memory[(balls,floors)]
    else:
        min_drops = float("inf")

        for x in range(1, floors + 1):
            max_drop = 1 + max(ball(balls - 1, x - 1), ball(balls, floors - x))
            min_drops = min(min_drops, max_drop)
        memory[(balls,floors)] = min_drops
        #print(f"balls: {balls:<5} | floors: {floors:<5} | min_drops: {min_drops}")

    return min_drops



def main():
    M = int(input("Enter number of balls: "))
    N = int(input("Enter number of floors: "))

    result = ball(M,N)

    print("RESULT: ",result)

main()