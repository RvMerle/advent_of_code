from .code import cost, part1


def test_cost_sample():
    assert (
        cost(
            [
                "F-7",
                "|#|",
                "L-J",
            ]
        )
        == 50104
    )

    assert (
        cost(
            [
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
        )
        == 1853455
    )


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
