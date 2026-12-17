from .code import compute_cost, part1, part2


def test_cost_sample():
    small_example = [
        "F-7",
        "|#|",
        "L-J",
    ]
    assert compute_cost([list(line) for line in small_example]) == 50104

    large_example = [
        "F7F-.....7",
        "|||F..|L..",
        "..||FJL-..",
        "...LJF-..J",
        "L..7#L..-7",
        "F..JF-.F7|",
        "|F7#L..|||",
        "|||F...JLJ",
        "||||..---7",
        "LJLJL----J",
    ]
    assert compute_cost([list(line) for line in large_example]) == 1853455


def test_part1_sample():
    lines = [
        "...#..",
        "......",
        "F...F.",
        "L..7..",
        "......",
        "...#..",
    ]
    assert part1([list(line) for line in lines]) == 290521

    lines = [
        "..........",
        ".|.F..|...",
        "..|....-..",
        "...L.F-..J",
        "L...#...-.",
        ".....-...|",
        "..7#L..|..",
        "|.........",
        "..||..-.-.",
        "..........",
    ]
    assert part1([list(line) for line in lines]) == 1853455


def test_part2_sample():
    lines = [
        "...#..",
        "......",
        "F...F.",
        "L..7..",
        "......",
        "...#..",
    ]
    assert part2([list(line) for line in lines]) == 662985

    lines = [
        "..........",
        ".|.F..|...",
        "..|....-..",
        "...L.F-..J",
        "L...#...-.",
        ".....-...|",
        "..7#L..|..",
        "|.........",
        "..||..-.-.",
        "..........",
    ]
    assert part2([list(line) for line in lines]) == 2663193
