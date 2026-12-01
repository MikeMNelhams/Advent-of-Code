from handy_dandy_library.file_processing import read_lines
from collections import Counter


def three_most_frequent_product(lines: list[str], k=3) -> int:
    numbers = [int(line) for line in lines]
    counts = Counter(numbers)

    product = 1
    for x, _ in counts.most_common(k):
        product *= x

    return product


def main():
    assert three_most_frequent_product(read_lines("puzzle1_1_test_input.txt")) == 186_276

    assert three_most_frequent_product(read_lines("puzzle1_1.txt")) == 51_261_734


if __name__ == "__main__":
    main()
