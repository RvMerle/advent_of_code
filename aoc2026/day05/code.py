from pathlib import Path


def compute_once(cur: int, button: str) -> int:
    if button[0] == "*":
        # Multiply
        cur *= int(button[1:])
    elif button[0] == "/":
        # Divide
        cur //= int(button[1:])
    elif button[0] == "o":
        # Octal representation
        cur = int(oct(cur)[2:])
    elif button == "bksp":
        # Backspace
        if cur < 10:
            cur = 0
        else:
            cur = int(str(cur)[:-1])
    elif "->" in button:
        # Replace
        old, new = button.split("->", 1)
        cur = int(str(cur).replace(old, new))
    else:
        cur = int(str(cur) + button)
    return cur


def compute(buttons: list[str]) -> int:
    cur = 0
    for button in buttons:
        cur = compute_once(cur, button)
    return cur


def part1(line: str) -> int:
    buttons = [button[1:-1] for button in line.split(" ")]
    outcomes = set([0])

    for button_1 in buttons:
        outcomes.add(compute([button_1]))
        for button_2 in buttons:
            outcomes.add(compute([button_1, button_2]))
            for button_3 in buttons:
                outcomes.add(compute([button_1, button_2, button_3]))

    return sum(outcomes)


def part2(line: str) -> int:
    buttons = [button[1:-1] for button in line.split(" ")]
    outcomes = set()
    queue = [0]

    while queue:
        cur = queue.pop()
        if cur in outcomes:
            continue
        for button in buttons:
            nxt = compute_once(cur, button)
            if nxt in outcomes or nxt > 9999:
                continue
            queue.append(nxt)
        outcomes.add(cur)

    return sum(outcomes)


if __name__ == "__main__":
    with open(Path(__file__).parent / "input.txt") as f:
        line = f.readline()

    print("Part 1:", part1(line))
    print("Part 2:", part2(line))
