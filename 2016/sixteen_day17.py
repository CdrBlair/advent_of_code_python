import hashlib
import os
import time
from collections import deque


def main():
    start_time = time.time()
    script_dir = os.path.dirname(__file__)
    rel_path = "../inputs/2016/vaultmap.txt"
    abs_file_path = os.path.join(script_dir, rel_path)
    vaultmap = {}
    with open(abs_file_path, "r") as file:
        lines = file.readlines()
        for i in range(len(lines)):
            for j, c in enumerate(lines[i].strip()):
                if c == "S":
                    start = (j, i)
                    c = " "
                elif c == "V":
                    vault = (j, i)
                    c = " "
                vaultmap[(j, i)] = c
    # print Map
    for i in range(len(lines)):
        row = ""
        for j in range(len(lines[i].strip())):
            if (j, i) == start:
                row += "S"
            elif (j, i) == vault:
                row += "V"
            else:
                row += vaultmap[(j, i)]
        print(row)

    passcode = "bwnlcvfs"
    path = ""
    visitedstates = set()
    visitedstates.add((path, start))
    queue = deque()
    queue.append((path, start))
    while queue:
        current = queue.popleft()
        currentpath = current[0]
        currentpos = current[1]
        if currentpos == vault:
            print("Found vault with path: ", currentpath)
            break
        saltpath = passcode + currentpath
        md5hash = calcMD5(saltpath)
        possibleWays = findpossibleWays(md5hash, vaultmap, currentpos)
        for way in possibleWays:
            newpath = currentpath + way[0]
            newpos = way[1]
            state = (newpath, newpos)
            if state not in visitedstates:
                visitedstates.add(state)
                queue.append(state)
    endP1 = time.time()
    print(f"Part 1 completed in {endP1 - start_time:.6f} seconds.")
    print("Part 1 took in ms: ", (endP1 - start_time) * 1000)

    path = ""
    visitedstates = set()
    visitedstates.add((path, start))
    queue = deque()
    queue.append((path, start))
    longestpath = ""
    while queue:
        current = queue.popleft()
        currentpath = current[0]
        currentpos = current[1]
        if currentpos == vault:

            if len(currentpath) > len(longestpath):
                longestpath = currentpath
            continue
        saltpath = passcode + currentpath
        md5hash = calcMD5(saltpath)
        possibleWays = findpossibleWays(md5hash, vaultmap, currentpos)
        for way in possibleWays:
            newpath = currentpath + way[0]
            newpos = way[1]
            state = (newpath, newpos)
            if state not in visitedstates:
                visitedstates.add(state)
                queue.append(state)
    print("Longest path to vault has length: ", len(longestpath))
    print("Longest path: ", longestpath)
    endP2 = time.time()


def findpossibleWays(md5hash, map, pos):
    newPos = []
    directions = ["U", "D", "L", "R"]
    deltas = [(0, -1), (0, 1), (-1, 0), (1, 0)]
    for i in range(4):
        if md5hash[i] in "bcdef":
            doorposx = pos[0] + deltas[i][0]
            doorposy = pos[1] + deltas[i][1]
            if (doorposx, doorposy) in map and map[(doorposx, doorposy)] != "#":
                newPosx = pos[0] + deltas[i][0] * 2
                newPosy = pos[1] + deltas[i][1] * 2
                if (newPosx, newPosy) in map and map[(newPosx, newPosy)] != "#":
                    newPos.append((directions[i], (newPosx, newPosy)))
    return newPos


def calcMD5(saltpath):
    md5 = hashlib.md5()
    md5.update(saltpath.encode("utf-8"))
    return md5.hexdigest()


if __name__ == "__main__":
    main()
