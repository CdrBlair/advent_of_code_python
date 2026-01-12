import time
from collections import deque

import matplotlib.pyplot as plt


def main():
    start_time = time.time()

    elfs = 3017957
    elfcircle = deque(range(1, elfs + 1))
    currentIndex = 0

    while len(elfcircle) > 1:

        elfcircle.rotate(-1)
        elfcircle.popleft()

    print("Part 1: Elf with all presents is elf number ", elfcircle[0])

    left = deque(range(1, (elfs // 2) + 1))
    right = deque(range((elfs // 2) + 1, elfs + 1))

    while left and right:
        # Remove elf across the circle
        if len(left) > len(right):
            left.pop()
        else:
            right.popleft()

        # Rotate: move current elf from left to right
        if left:  # Make sure left isn't empty
            right.append(left.popleft())

        # Rebalance: keep left and right roughly equal
        # After rotation, right might be too large
        if len(right) > len(left) + 1:
            left.append(right.popleft())

    winner = left[0] if left else right[0]
    print("Part 2: Elf with all presents is elf number ", winner)
    end_time = time.time()
    print(f"Completed in {end_time - start_time:.6f} seconds.")
    print("Time in ms: ", (end_time - start_time) * 1000, "ms")


if __name__ == "__main__":
    main()
