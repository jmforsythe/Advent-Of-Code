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

# print_grid()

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
    return True

def follow_chain(p, prev=None):
    seen = {p}
    if prev is not None:
        seen.add(prev)
    q = [p]
    chain = []
    for c in q:
        chain.append(c)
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
    return chain

def find_endpoints(p):
    chain = follow_chain(p)
    return chain[-1], follow_chain(chain[-1])[-1]

def get_next_coord(c, prev):
    # prioritise empty
    if grid[c] in has_down and grid[c+1j] == ".":
        return c+1j
    elif grid[c] in has_up and grid[c-1j] == ".":
        return c-1j
    elif grid[c] in has_right and grid[c+1] == ".":
        return c+1
    elif grid[c] in has_left and grid[c-1] == ".":
        return c-1
    if grid[c] in has_down and grid[c+1j] in has_up | {"."} and c+1j != prev:
        return c+1j
    elif grid[c] in has_up and grid[c-1j] in has_down | {"."} and c-1j != prev:
        return c-1j
    elif grid[c] in has_right and grid[c+1] in has_left | {"."} and c+1 != prev:
        return c+1
    elif grid[c] in has_left and grid[c-1] in has_right | {"."} and c-1 != prev:
        return c-1
    raise ValueError(f"no next coord from {c}")

OFFSETS = {"|": (-1j, 1j), "-": (-1, 1), "F": (1, 1j), "7": (-1, 1j), "L": (1, -1j), "J": (-1, -1j)}

def can_link(a, b):
    if b not in grid or grid[b] == "#":
        return False
    return ((grid[a] == "." or b-a in OFFSETS[grid[a]])
            and (grid[b] == "." or a-b in OFFSETS[grid[b]]))

def no_dead_ends(c):
    for n in (c+1, c-1, c+1j, c-1j):
        if n in grid and grid[n] == ".":
            if sum(can_link(n, m) for m in (n+1, n-1, n+1j, n-1j)) < 2:
                return False
    return True

def all_reachable(c, head):
    # the path built so far can't be crossed, so every empty cell must be reachable from the head without it
    blocked = set(follow_chain(c))
    seen = {head}
    q = [head]
    for x in q:
        for m in (x+1, x-1, x+1j, x-1j):
            if m not in seen and m not in blocked and can_link(x, m):
                seen.add(m)
                q.append(m)
    return sum(grid[x] == "." for x in seen) == COUNT_TO_FILL - len(s)

endpoints = find_endpoints(0j)
initial_chain = follow_chain(endpoints[0])
s = [get_next_coord(initial_chain[-1], initial_chain[-2])]
came_from = {s[0]: initial_chain[-1]}
DO_NOT_TOUCH = get_next_coord(initial_chain[0], initial_chain[1])

# sudoku backtrack solve

COUNT_TO_FILL = len([i for i in grid if grid[i]=="."])

cycle = [".", "|", "-", "F", "7", "L", "J"]
cycle_map = {"J": "."} | {cycle[i]: cycle[i+1] for i in range(len(cycle)-1)}
while len(s) < COUNT_TO_FILL:
    c = s[-1]
    if c == DO_NOT_TOUCH:
        s.pop()
        continue
    grid[c] = cycle_map[grid[c]]
    if grid[c] == ".":
        s.pop()
        continue

    # print(s)
    if is_valid(c) and no_dead_ends(c):
        next_pos = get_next_coord(c, came_from[c])
        prev = c
        if grid[next_pos] != ".":
            if next_pos == endpoints[1]:
                continue
            chain = follow_chain(next_pos, prev=s[-1])
            prev = chain[-1]
            next_pos = get_next_coord(chain[-1], chain[-2] if len(chain) > 1 else c)
        if next_pos != DO_NOT_TOUCH and not all_reachable(c, next_pos):
            continue
        came_from[next_pos] = prev
        s.append(next_pos)

for piece in cycle[1:]:
    grid[DO_NOT_TOUCH] = piece
    if is_valid(DO_NOT_TOUCH):
        break

# print()
# print_grid()
print(calculate_cost())
