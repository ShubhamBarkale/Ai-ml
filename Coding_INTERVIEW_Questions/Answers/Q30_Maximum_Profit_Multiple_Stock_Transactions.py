# Q30. Find the Maximum Stock Profit with Multiple Transactions
prices = [7, 1, 5, 3, 6, 4]

maximum_profit = 0

for index in range(1, len(prices)):
    if prices[index] > prices[index - 1]:
        maximum_profit += prices[index] - prices[index - 1]

print("Maximum profit:", maximum_profit)
