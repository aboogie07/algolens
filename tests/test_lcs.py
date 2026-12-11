from algolens.algorithms.dp import lcs


def final(trace):
    last = None
    for step in trace:
        last = step
    return last


def test_classic():
    result = final(lcs.run("AGGTAB", "GXTXAYB"))
    assert result["step"] == "done"
    assert result["length"] == 4
    assert result["lcs"] in {"GTAB", "GTXB"}  # multiple valid LCS possible
