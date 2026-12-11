# Copy this file into tests/test_<your_algorithm>.py and adjust the
# import + assertions for your algorithm.
#
# from algolens.algorithms.<category> import <your_algorithm>
#
# def final_array(trace):
#     last = None
#     for step in trace:
#         last = step
#     return last["array"]
#
# def test_produces_correct_result():
#     arr = [5, 3, 8, 1]
#     assert final_array(<your_algorithm>.run(arr)) == sorted(arr)
#
# def test_empty_input():
#     assert final_array(<your_algorithm>.run([])) == []
#
# Also add a complexity-sanity test where it's meaningful, e.g. asserting
# binary search never takes more than ~log2(n) probes (see
# tests/test_binary_search.py for a real example).
