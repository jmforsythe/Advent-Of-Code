import heapq
import itertools

lines = open("input.txt").read().splitlines()
blanks = [-1]+[i for i,line in enumerate(lines) if line == ""]+[len(lines)]
regions = []
for i in range(len(blanks)-1):
    region_lines = lines[blanks[i]+1:blanks[i+1]]
    regions.append({j+1j*i:region_lines[i][j] for i in range(len(region_lines)) for j in range(len(region_lines[i]))})

out = 1
for grid in regions:
    moves = 0
    robots = [z for z in grid if grid[z] == "@"]
    for r in robots:
        q = [(r,0)]
        seen = {r}
        for pos, dist in q:
            if grid[pos] == "S":
                moves += dist
                break
            nbrs = [pos+a for a in (1,-1,1j,-1j) if grid[pos+a] != "#" and pos+a not in seen]
            for n in nbrs:
                seen.add(n)
                q.append((n, dist+1))
    out *= moves
print(out)

regions = []
for i in range(len(blanks)-1):
    region_lines = lines[blanks[i]+1:blanks[i+1]]
    robot_count = sum(line.count("@") for line in region_lines)
    grid_width = (len(region_lines[0]) - 1) // robot_count
    # neighbouring sub-grids share their wall column, so each one spans grid_width+1 columns
    new_regions = [{j - k*grid_width + 1j*y: region_lines[y][j]
                    for y in range(len(region_lines))
                    for j in range(k*grid_width, (k+1)*grid_width + 1)}
                   for k in range(robot_count)]
    regions.append(new_regions)

out2 = 1

for group_of_regions in regions:
    # dists[k][cell] = distance from cell to the S of sub-grid k
    dists = []
    for g in group_of_regions:
        q = [next(z for z in g if g[z] == "S")]
        d = {q[0]: 0}
        for p in q:
            for a in (1,-1,1j,-1j):
                if g[p+a] != "#" and p+a not in d:
                    d[p+a] = d[p] + 1
                    q.append(p+a)
        dists.append(d)
    # each move brings a robot at most 1 closer, so the furthest robot's distance never overestimates
    h = lambda positions: max(d[r] for d, r in zip(dists, positions))
    tie = itertools.count()  # complex positions can't be compared on heap ties

    # dp key = robot_positions, val = distance
    # q = heap of (distance + h, distance, tie, robot_positions)
    robots = tuple(next(z for z in g if g[z] == "@") for g in group_of_regions)
    q = [(h(robots), 0, next(tie), robots)]
    dp = {robots: 0}
    while q:
        _, distance, _, robot_positions = heapq.heappop(q)
        if distance > dp[robot_positions]:
            continue
        if all(g[r] == "S" for g, r in zip(group_of_regions, robot_positions)):
            out2 *= distance
            print(distance)
            break
        for move in (1,-1,1j,-1j):
            new_robot_positions = []
            for g, r in zip(group_of_regions, robot_positions):
                if g[r+move] != "#":
                    new_robot_positions.append(r+move)
                else:
                    new_robot_positions.append(r)
            new_robot_positions = tuple(new_robot_positions)
            if new_robot_positions not in dp or dp[new_robot_positions] > distance+1:
                dp[new_robot_positions] = distance+1
                heapq.heappush(q, (distance+1+h(new_robot_positions), distance+1, next(tie), new_robot_positions))

print(out2)
