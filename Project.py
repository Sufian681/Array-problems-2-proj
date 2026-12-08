from itertools import accumulate

def stock_profit(prices):
    return sum(max(0, prices[i] - prices[i - 1]) for i in range(1, len(prices)))

def tallest_bars(heights):
    left = list(accumulate(heights, max))
    right = list(accumulate(heights[::-1], max))[::-1]
    return left, right

def trapped_water(heights):
    left, right = tallest_bars(heights)
    return sum(min(l, r) - h for l, r, h in zip(left, right, heights))

prices = [7, 1, 5, 3, 6, 4]
bars = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]

print("Profit:", stock_profit(prices))       # 7
print("Tallest:", tallest_bars(bars))        # ([0, 1, 1, ...], [3, 3, 3, ...])
print("Water:", trapped_water(bars))         # 6