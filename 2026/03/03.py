grid = open("input.txt").read().splitlines()
rows = [{j for j,c in enumerate(r) if c == "#"} for i,r in enumerate(grid)]

tot = 0
for i1, r1 in enumerate(rows):
    for j1 in r1:
        for square_size in range(1, min(len(grid)-i1, len(grid[0])-j1)):
            i2 = i1+square_size
            j2 = j1+square_size
            if j2 in rows[i1] and j1 in rows[i2] and j2 in rows[i2]:
                tot += 1
print(tot)

tot = 0
for i1, r1 in enumerate(rows):
    for j1 in r1:
        for square_size_down in range(len(grid)-i1):
            for square_size_right in range(1,len(grid[0])-j1):
                if square_size_right <= 0 and square_size_down <= 0:
                    continue
                i2 = i1+square_size_down
                j2 = j1+square_size_right
                if i2 in range(len(grid)) and j2 in rows[i2]:
                    i3 = i2+square_size_right
                    j3 = j2-square_size_down
                    if i3 in range(len(grid)) and j3 in rows[i3]:
                        i4 = i3-square_size_down
                        j4 = j3-square_size_right
                        if i4 in range(len(grid)) and j4 in rows[i4]:
                            tot += 1
print(tot)
