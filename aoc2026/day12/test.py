from .code import mundane_doorway_distances, part1

SAMPLE = """\
Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##
"""

SAMPLE_LINES: list[str] = list(SAMPLE.splitlines())


def test_mundane_doorway_distances():
    assert mundane_doorway_distances(SAMPLE_LINES[8:13], 2, 0) == {
        "west": 0,
        "north": 8,
        "east": 6,
        "south": 4,
    }


def test_part1_sample_without_recursive_expansions():
    assert part1(SAMPLE_LINES, expansions=0) == 40


def test_part1_sample():
    assert part1(SAMPLE_LINES) == 19_472_200
