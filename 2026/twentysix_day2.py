# Main method
import os
import time


def main():
    start_time = time.time()
    # Open file
    script_dir = os.path.dirname(__file__)
    rel_path = "../inputs/2026/day2.txt"
    abs_file_path = os.path.join(script_dir, rel_path)
    with open(abs_file_path, "r") as file:
        lines = [line.strip() for line in file.readlines()]
        program = lines[0]

    pattern = "roygbv"
    # Part 1
    # print("pattern:", pattern)
    # print("program", program)
    stepmap = {}
    # defining map to store for c,d the step difference same char is 6 and therefore maximum
    for c in pattern:
        for d in pattern:
            if c == d:
                stepmap[(c, d)] = 6
            else:
                diff = pattern.index(c) - pattern.index(d)
                if diff < 0:
                    stepmap[(c, d)] = abs(diff)
                else:
                    stepmap[(c, d)] = 6 - diff

    print("stepmap:", stepmap)

    current = "r"
    steps = 0
    for s in program:
        steps += stepmap[(current, s)]
        current = s
        # print(steps)

    print("total", steps)

    endP1 = time.time()
    print("Part 1 time in ms:", (endP1 - start_time) * 1000, "ms")

    # Part 2
    current = "r"
    steps = 0
    # while there is still a char in program

    while program != "":
        # get all stepsizes from current and construct list with ((current, target), stepsize) ordered by stepsize
        steps_list = [((current, s), stepmap[(current, s)]) for s in program]
        # sort reverse by stepsize
        steps_list.sort(key=lambda x: x[1], reverse=True)
        # print("steps_list:", steps_list)
        for (cur, target), step in steps_list:
            if target in program:
                # print(f"Choosing target {target} with step {step}")
                steps += step
                program = program.replace(target, "", 1)
                current = target
                break
    print("total", steps)

    endP2 = time.time()
    print("Part 2 time in ms:", (endP2 - endP1) * 1000, "ms")


if __name__ == "__main__":
    main()
