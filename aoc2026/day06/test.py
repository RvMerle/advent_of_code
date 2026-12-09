from .code import part1


def test_part1_sample():
    assert (
        part1(
            [
                "7-8",
                "6-9,8",
                "1-4,6",
                "5-7,6,2",
                "9-2,4",
                "3-1",
                "8-3",
            ]
        )
        == 6
    )
