"""
name: 0/1 Knapsack
category: dynamic-programming
time: O(nW)
space: O(nW)
difficulty: intermediate
tags: [dp, combinatorial-optimization]
description: >
  Given items with weights and values and a knapsack capacity W, decide
  which items to take to maximize total value without exceeding capacity.
  Uses classic bottom-up dynamic programming.
"""


def run(weights, values, capacity):
    """Yield a trace of the 0/1 knapsack DP table fill.

    weights, values: lists of equal length
    capacity: int

    Each yielded dict has:
      step: "fill" | "done"
      i, w: current cell being computed
      table: snapshot of the DP table (list of lists)
      decision: whether the item was taken at this cell (optional)
    """
    n = len(weights)
    # dp[i][w] = max value using first i items with capacity w
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        wt = weights[i - 1]
        val = values[i - 1]
        for w in range(capacity + 1):
            if wt > w:
                dp[i][w] = dp[i - 1][w]
                taken = False
            else:
                without = dp[i - 1][w]
                with_item = dp[i - 1][w - wt] + val
                if with_item > without:
                    dp[i][w] = with_item
                    taken = True
                else:
                    dp[i][w] = without
                    taken = False
            yield {
                "step": "fill",
                "i": i,
                "w": w,
                "item": i - 1,
                "taken": taken,
                "value": dp[i][w],
                "table": [row[:] for row in dp],
            }

    # Reconstruct chosen items
    chosen = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen.append(i - 1)
            w -= weights[i - 1]
    chosen.reverse()

    yield {
        "step": "done",
        "max_value": dp[n][capacity],
        "chosen_items": chosen,
        "table": [row[:] for row in dp],
    }
