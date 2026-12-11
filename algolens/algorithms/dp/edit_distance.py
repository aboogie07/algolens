"""
name: Edit Distance (Levenshtein)
category: dynamic-programming
time: O(mn)
space: O(mn)
difficulty: intermediate
tags: [dp, strings, distance]
description: >
  Computes the minimum number of single-character edits (insertions,
  deletions, or substitutions) required to change one string into another.
"""


def run(s1, s2):
    """Yield a trace of the edit-distance DP table fill.

    s1, s2: strings

    Each yielded dict has:
      step: "fill" | "done"
      i, j: current cell
      operation: which edit was chosen
      table: snapshot of DP table
    """
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Base cases
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j

    yield {
        "step": "init",
        "table": [row[:] for row in dp],
    }

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
                op = "match"
            else:
                delete = dp[i - 1][j] + 1
                insert = dp[i][j - 1] + 1
                substitute = dp[i - 1][j - 1] + 1
                best = min(delete, insert, substitute)
                dp[i][j] = best
                if best == substitute:
                    op = "substitute"
                elif best == delete:
                    op = "delete"
                else:
                    op = "insert"
            yield {
                "step": "fill",
                "i": i,
                "j": j,
                "char1": s1[i - 1],
                "char2": s2[j - 1],
                "operation": op,
                "value": dp[i][j],
                "table": [row[:] for row in dp],
            }

    yield {
        "step": "done",
        "distance": dp[m][n],
        "table": [row[:] for row in dp],
    }
