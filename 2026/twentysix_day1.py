# Main method
import os
import time
from collections import Counter


def main():
    start_time = time.time()
    # Open file
    script_dir = os.path.dirname(__file__)
    rel_path = "../inputs/2026/day1.txt"
    abs_file_path = os.path.join(script_dir, rel_path)
    with open(abs_file_path, "r") as file:
        lines = [line.strip() for line in file.readlines()]

    # Part 1
    three_most_common = Counter(lines).most_common(3)
    print("Three most common elements:", three_most_common)
    result = (
        int(three_most_common[0][0])
        * int(three_most_common[1][0])
        * int(three_most_common[2][0])
    )
    print("Result:", result)

    endP1 = time.time()
    print("Part 1 time in ms:", (endP1 - start_time) * 1000, "ms")

    # Part 2
    all = Counter(lines).most_common()
    least_three_common = all[-3:]
    print("Three least common elements:", least_three_common)
    result_p2 = (
        (int(least_three_common[0][0]))
        * (int(least_three_common[1][0]))
        * (int(least_three_common[2][0]))
    )
    print("Result P2", result_p2)

    endP2 = time.time()
    print("Part 2 time in ms:", (endP2 - endP1) * 1000, "ms")


if __name__ == "__main__":
    main()
