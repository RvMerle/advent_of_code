from .code import part1, part2


def test_part1_sample():
    assert part1("abcde", 60, 8) == "dceacbed"


def test_part2_sample():
    assert part2("abcde", 100000000000060, 8) == "edebcaac"
