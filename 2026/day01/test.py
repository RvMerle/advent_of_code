from .code import part1, part2

lines = [
    "57",
    "57",
    "55",
    "57",
    "76",
    "78",
    "57",
    "45",
    "43",
    "78",
    "43",
    "76",
    "43",
    "78",
    "57",
    "45",
    "57",
    "76",
    "43",
    "43",
    "76",
]


def test_part1_sample():
    result = part1(lines)

    assert result == 186276


def test_part2_sample():
    result = part2(lines)

    assert result == 193050
