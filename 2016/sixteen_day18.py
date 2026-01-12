import time


def main():
    start_time = time.time()
    startingLine = "^..^^.^^^..^^.^...^^^^^....^.^..^^^.^.^.^^...^.^.^.^.^^.....^.^^.^.^.^.^.^.^^..^^^^^...^.....^....^."

    grid = [startingLine]

    rows = 400000
    for r in range(1, rows):
        #  print(r)
        previousLine = grid[r - 1]
        newLine = ""
        for i in range(len(previousLine)):
            left = previousLine[i - 1] if i - 1 >= 0 else "."
            center = previousLine[i]
            right = previousLine[i + 1] if i + 1 < len(previousLine) else "."
            if isTrap(left, center, right):
                newLine += "^"
            else:
                newLine += "."
        grid.append(newLine)
    # print("Grid:")
    # for line in grid:
    #     print(line)

    totalSafeTiles = 0
    for line in grid:
        totalSafeTiles += line.count(".")
    print("Total safe tiles: ", totalSafeTiles)

    endTime = time.time()
    print(f"Completed in {endTime - start_time:.6f} seconds.")
    print("Time in ms: ", (endTime - start_time) * 1000, "ms       ")


def isTrap(left: str, center: str, right: str) -> bool:
    return (
        (left == "^" and center == "^" and right == ".")
        or (left == "." and center == "^" and right == "^")
        or (left == "^" and center == "." and right == ".")
        or (left == "." and center == "." and right == "^")
    )


if __name__ == "__main__":
    main()
