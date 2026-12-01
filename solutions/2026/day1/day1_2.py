from handy_dandy_library.file_processing import read_lines
from collections import Counter


def three_least_frequent_product(lines: list[str], k=3) -> int:
    numbers = [int(line) for line in lines]
    counts = Counter(numbers)

    product = 1
    n = len(counts)
    c = 0
    # Could use heapq and inverse dict, but this is fine.
    for x, _ in reversed(counts.most_common(n)):
        product *= x
        c += 1
        if c == k:
            return product
    return product


def main():
    assert three_least_frequent_product(read_lines("puzzle1_1_test_input.txt")) == 193_050

    p = three_least_frequent_product(read_lines("puzzle1_1.txt"))
    assert p == 317_759_715


if __name__ == "__main__":
    main()
