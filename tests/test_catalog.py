from algolens import registry
from algolens.catalog.generate_catalog import FIELDS, parse_metadata


def test_every_registered_algorithm_has_complete_metadata():
    for name, module in registry.all_modules():
        meta = parse_metadata(module.__doc__)
        for field in FIELDS:
            assert meta[field], f"{name} is missing '{field}' in its docstring header"


def test_parse_metadata_handles_multiline_description():
    doc = """
    name: Example
    category: demo
    time: O(1)
    space: O(1)
    difficulty: beginner
    tags: [x, y]
    description: >
      This spans
      two lines.
    """
    meta = parse_metadata(doc)
    assert meta["name"] == "Example"
    assert "spans" in meta["description"] and "two lines" in meta["description"]


def test_registry_has_expected_count():
    names = list(registry.ALGORITHMS.keys())
    assert len(names) >= 12  # we ship a solid set
