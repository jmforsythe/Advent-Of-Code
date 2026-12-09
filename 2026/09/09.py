mat = [list(line.rstrip()) for line in open("input.txt")]
grid = {j+1j*i: mat[i][j] for i in range(len(mat)) for j in range(len(mat[0]))}
obs_score = {}
tra_score = {}
next_pass = []
has_right = {"-", "F", "L"}
has_left = {"-", "7", "J"}
has_up = {"|", "L", "J"}
has_down = {"|", "F", "7"}
traces = has_right | has_left | has_up | has_down
for coord in grid:
    if grid[coord] != ".":
        continue
    obs_score[coord] = 0
    tra_score[coord] = 0
    for n in (coord+1, coord-1, coord+1j, coord-1j):
        if n not in grid or grid[n] == "#":
            obs_score[coord] += 1
        elif grid[n] in traces:
            if n==coord+1 and grid[n] in has_left:
                tra_score[coord] += 1
            elif n==coord-1 and grid[n] in has_right:
                tra_score[coord] += 1
            elif n==coord+1j and grid[n] in has_up:
                tra_score[coord] += 1
            elif n==coord-1j and grid[n] in has_down:
                tra_score[coord] += 1
            else:
                obs_score[coord] += 1
    if obs_score[coord] == 2 or tra_score[coord] == 2:
        next_pass.append(coord)

while next_pass:
    cur_pass, next_pass = next_pass, []
    for c in cur_pass:
        if grid[c] != ".":
            continue
        if obs_score[c] == 2 or tra_score[c] == 2:
            up, down, left, right = False, False, False, False
            if obs_score[c] == 2:
                up = c-1j in grid and grid[c-1j] in has_down | {"."}
                down = c+1j in grid and grid[c+1j] in has_up | {"."}
                left = c-1 in grid and grid[c-1] in has_right | {"."}
                right = c+1 in grid and grid[c+1] in has_left | {"."}
            elif tra_score[c] >= 2:
                up = c-1j in grid and grid[c-1j] in has_down
                down = c+1j in grid and grid[c+1j] in has_up
                left = c-1 in grid and grid[c-1] in has_right
                right = c+1 in grid and grid[c+1] in has_left
            if up and down:
                grid[c] = "|"
            elif up and left:
                grid[c] = "J"
            elif up and right:
                grid[c] = "L"
            elif down and left:
                grid[c] = "7"
            elif down and right:
                grid[c] = "F"
            elif left and right:
                grid[c] = "-"
            else:
                print("ERROR")
            if c+1 in grid and grid[c+1] == ".":
                (tra_score if grid[c] in has_right else obs_score)[c+1] += 1
            if c-1 in grid and grid[c-1] == ".":
                (tra_score if grid[c] in has_left else obs_score)[c-1] += 1
            if c+1j in grid and grid[c+1j] == ".":
                (tra_score if grid[c] in has_down else obs_score)[c+1j] += 1
            if c-1j in grid and grid[c-1j] == ".":
                (tra_score if grid[c] in has_up else obs_score)[c-1j] += 1

            for n in (c+1, c-1, c+1j, c-1j):
                if n not in grid:
                    continue
                if grid[n] == "." and (obs_score[n]==2 or tra_score[n]==2):
                    next_pass.append(n)

def print_grid():
    for i in range(len(mat)):
        print("".join([grid[j+i*1j] for j in range(len(mat[i]))]))

print_grid()

def calculate_cost():
    out = 0
    cost = {"#": 0, ".": 0, "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    for c in grid:
        out += cost[grid[c]] * (1 + int(c.imag) + 1000*int(c.real))
    return out

print(calculate_cost())

def is_valid(c):
    if grid[c] in has_right and (c+1 not in grid or grid[c+1] not in has_left | {"."}):
        return False
    if grid[c] not in has_right and c+1 in grid and grid[c+1] in has_left:
        return False
    if grid[c] in has_left and (c-1 not in grid or grid[c-1] not in has_right | {"."}):
        return False
    if grid[c] not in has_left and c-1 in grid and grid[c-1] in has_right:
        return False
    if grid[c] in has_up and (c-1j not in grid or grid[c-1j] not in has_down | {"."}):
        return False
    if grid[c] not in has_up and c-1j in grid and grid[c-1j] in has_down:
        return False
    if grid[c] in has_down and (c+1j not in grid or grid[c+1j] not in has_up | {"."}):
        return False
    if grid[c] not in has_down and c+1j in grid and grid[c+1j] in has_up:
        return False

    lowest_c, is_finished_c = lowest_coord_in_graph_and_is_finished(c)
    lowest_0, is_finished_0 = lowest_coord_in_graph_and_is_finished(0j)
    if is_finished_c != is_finished_0:
        return False
    if is_finished_0 and is_finished_c and lowest_0 != lowest_c:
        return False
    return True

connected_parts_before_part2 = []
seen = set()
for coord in grid:
    if coord in seen:
        continue
    q = [coord]
    for c in q:
        if grid[c] in has_up and c-1j in grid and c-1j not in seen and grid[c-1j] in has_down:
            seen.add(c-1j)
            q.append(c-1j)
        if grid[c] in has_down and c+1j in grid and c+1j not in seen and grid[c+1j] in has_up:
            seen.add(c+1j)
            q.append(c+1j)
        if grid[c] in has_left and c-1 in grid and c-1 not in seen and grid[c-1] in has_right:
            seen.add(c-1)
            q.append(c-1)
        if grid[c] in has_right and c+1 in grid and c+1 not in seen and grid[c+1] in has_left:
            seen.add(c+1)
            q.append(c+1)

    connected_parts_before_part2.append(set(q))

#print(connected_parts_before_part2)

def lowest_coord_in_graph_and_is_finished(c):
    q = [c]
    seen = {c}
    is_finished = True
    for c in q:
        if grid[c] in has_up and c-1j in grid and c-1j not in seen:
            if grid[c-1j] == ".":
                is_finished = False
            seen.add(c-1j)
            q.append(c-1j)
        if grid[c] in has_down and c+1j in grid and c+1j not in seen:
            if grid[c+1j] == ".":
                is_finished = False
            seen.add(c+1j)
            q.append(c+1j)
        if grid[c] in has_left and c-1 in grid and c-1 not in seen:
            if grid[c-1] == ".":
                is_finished = False
            seen.add(c-1)
            q.append(c-1)
        if grid[c] in has_right and c+1 in grid and c+1 not in seen:
            if grid[c+1] == ".":
                is_finished = False
            seen.add(c+1)
            q.append(c+1)
    return min(seen, key=(lambda z: (z.real, z.imag))), is_finished

# sudoku backtrack solve
# very slow, needs optimisation to not run full bfs every time
s1 = [j+1j*i for i in range(len(mat)) for j in range(len(mat[i])) if grid[j+1j*i] == "."][::-1]
s2 = []
cycle = [".", "|", "-", "F", "7", "L", "J"]
cycle_map = {"J": "."} | {cycle[i]: cycle[i+1] for i in range(len(cycle)-1)}
while s1:
    s2.append(s1.pop())
    c = s2[-1]
    grid[c] = cycle_map[grid[c]]
    if grid[c] == ".":
        s1.append(s2.pop())
        s1.append(s2.pop())
        continue
    if not is_valid(c):
        s1.append(s2.pop())

print()
print_grid()
print(calculate_cost())
