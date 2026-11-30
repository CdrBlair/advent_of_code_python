# Main method
import os
import time


def main():
    start_time = time.time()
    # Open file
    script_dir = os.path.dirname(__file__)
    rel_path = "../inputs/2026/day10.txt"
    abs_file_path = os.path.join(script_dir, rel_path)
    with open(abs_file_path, "r") as file:
        lines = [line.strip() for line in file.readlines()]

    # Part 1

    endP1 = time.time()
    print("Part 1 time in ms:", (endP1 - start_time) * 1000, "ms")

    # Part 2

    endP2 = time.time()
    print("Part 2 time in ms:", (endP2 - endP1) * 1000, "ms")


if __name__ == "__main__":
    main()
