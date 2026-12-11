"""
name: Longest Common Subsequence
category: dynamic-programming
time: O(mn)
space: O(mn)
difficulty: intermediate
tags: [dp, strings, sequence]
description: >
  Finds the longest subsequence common to two strings (not necessarily
  contiguous). Builds a DP table where each cell records the LCS length
  of the corresponding prefixes.
"""


def run(s1, s2):
    """Yield a trace of the LCS DP table fill.

    s1, s2: strings (or sequences)

    Each yielded dict has:
      step: "fill" | "done"
      i, j: current cell
      table: snapshot of DP table
      match: whether characters matched
    """
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
                match = True
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
                match = False
            yield {
                "step": "fill",
                "i": i,
                "j": j,
                "char1": s1[i - 1],
                "char2": s2[j - 1],
                "match": match,
                "value": dp[i][j],
                "table": [row[:] for row in dp],
            }

    # Reconstruct one LCS
    lcs_chars = []
    i, j = m, n
    while i > 0 and j > 0:
        if s1[i - 1] == s2[j - 1]:
            lcs_chars.append(s1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] > dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    lcs_chars.reverse()

    yield {
        "step": "done",
        "length": dp[m][n],
        "lcs": "".join(lcs_chars) if isinstance(s1, str) else lcs_chars,
        "table": [row[:] for row in dp],
    }
