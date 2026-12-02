from handy_dandy_library.file_processing import read_lines
from day2_1 import move_distance, COLOURS

from collections import Counter

# roygbv
WORST_MOVES = {"r": "rvbgyo", "o": "orvbgy", "y": "yorvbg",
               "g": "gyorvb", "b": "bgyorv", "v": "vbgyor"}


def max_robot_total_moves(targets: str) -> int:
    colour_counts = Counter(targets)

    n = len(targets)
    total = 0
    current = "r"
    for i in range(n):
        worst_targets = WORST_MOVES[current]
        for target in worst_targets:
            if colour_counts.get(target, 0) > 0:
                colour_counts[target] -= 1
                total += move_distance(current, target)
                current = target
                break

    return total


def main():
    assert max_robot_total_moves("rybryb") == 32
    assert max_robot_total_moves("vrvbvg") == 33
    assert max_robot_total_moves("groovyyoyo") == 55
    assert max_robot_total_moves("roygbvroygbvroygbv") == 103

    t = max_robot_total_moves(read_lines("puzzle2_1.txt")[0])
    assert t == 5599


if __name__ == "__main__":
    main()
