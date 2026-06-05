def find_ways(amount, coins, current_combination, index):
    if amount == 0:
        for c, qty in zip(coins, current_combination):
            print(f"{c}: {qty}", end=" ")
        print()
        return

    if index >= len(coins):
        return

    coin = coins[index]
    max_qty = amount // coin

    for qty in range(max_qty, -1, -1):
        current_combination[index] = qty
        find_ways(amount - (qty * coin), coins, current_combination, index + 1)
        current_combination[index] = 0

def main():
    n = int(input("Enter n : "))
    denominations = [500, 100, 10, 5, 1]
    find_ways(n, denominations, [0] * 5, 0)

main()
