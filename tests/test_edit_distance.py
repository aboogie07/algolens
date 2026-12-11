from algolens.algorithms.dp import edit_distance


def final(trace):
    last = None
    for step in trace:
        last = step
    return last


def test_kitten_sitting():
    result = final(edit_distance.run("kitten", "sitting"))
    assert result["step"] == "done"
    assert result["distance"] == 3


def test_identical():
    result = final(edit_distance.run("abc", "abc"))
    assert result["distance"] == 0
