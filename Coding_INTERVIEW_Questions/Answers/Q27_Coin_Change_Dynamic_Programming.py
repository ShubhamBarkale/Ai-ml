# Q27. Find the Minimum Coins Needed to Make an Amount
coins = [1, 2, 5]
amount = 11

minimum_coins = [float("inf")] * (amount + 1)
minimum_coins[0] = 0

for current_amount in range(1, amount + 1):
    for coin in coins:
        if coin <= current_amount:
            minimum_coins[current_amount] = min(
                minimum_coins[current_amount],
                minimum_coins[current_amount - coin] + 1,
            )

if minimum_coins[amount] == float("inf"):
    print("Amount cannot be made with the given coins")
else:
    print("Minimum number of coins:", minimum_coins[amount])
