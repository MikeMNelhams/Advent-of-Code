from html.parser import tagfind_tolerant

from handy_dandy_library.file_processing import read_lines


COLOURS = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def move_distance(current: str, target: str) -> int:
    # roygbv
    # 012345

    current_index = COLOURS[current]
    target_index = COLOURS[target]

    if target_index == current_index:
        return 6
    if target_index > current_index:
        return target_index - current_index
    return 6 - current_index + target_index


def robot_total_moves(targets: str) -> int:
    total = COLOURS[targets[0]]
    if targets[0] == "r":
        total = 6
    n = len(targets)
    for i in range(1, n):
        current = targets[i - 1]
        target = targets[i]
        d = move_distance(current, target)
        total += d
    return total


def main():
    assert robot_total_moves("roygbv") == 11
    assert robot_total_moves("vbgyor") == 30
    assert robot_total_moves("vvvvvv") == 35

    d = robot_total_moves(read_lines("puzzle2_1.txt")[0])
    assert d == 3400
    print(d)


if __name__ == "__main__":
    main()
