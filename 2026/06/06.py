from collections import defaultdict

adjacency_maps = defaultdict(set)
for line in open("input.txt").read().splitlines():
    a, bs = line.split("-")
    for b in map(int,bs.split(",")):
        adjacency_maps[int(a)].add(b)
        adjacency_maps[b].add(int(a))

# Flood fill from edges
edges = [a for a in adjacency_maps if len(adjacency_maps[a])<=3]
dist_from_edges = {a: {a: 0} for a in edges}
next_round = [a for a in edges]
while next_round:
    last_round = next_round
    next_round = []
    for n in last_round:
        for b in adjacency_maps[n]:
            if b not in dist_from_edges:
                next_round.append(b)
                dist_from_edges[b] = {}
            for e in dist_from_edges[n]:
                if e not in dist_from_edges[b]:
                    dist_from_edges[b][e] = dist_from_edges[n][e] + 1
                else:
                    dist_from_edges[b][e] = min(dist_from_edges[b][e], dist_from_edges[n][e] + 1)
print(last_round[0])

closest_edges = {}

for light in dist_from_edges:
    d = min(dist_from_edges[light].values())
    closest_edges[light] = {i for i in dist_from_edges[light] if dist_from_edges[light][i]==d}

# Build the border
corners = [e for e in edges if len(adjacency_maps[e])==2]

coords = {corners[0]: 0+0j}
seen = set()
def next_edge(e):
    for adj in adjacency_maps[e]:
        if adj in dist_from_edges[adj] and adj not in seen:
            return adj
    return None
cur_edge = corners[0]
direction = 0-1j
while cur_edge is not None:
    if len(adjacency_maps[cur_edge]) == 2:
        direction *= 0+1j
    n = next_edge(cur_edge)
    seen.add(cur_edge)
    if n is not None:
        coords[n] = coords[cur_edge] + direction
    cur_edge = n

min_x = 0
min_y = 0
max_x = int(max(z.real for z in coords.values()))
max_y = int(max(z.imag for z in coords.values()))

# Fill in centre
for n in adjacency_maps:
    for e in closest_edges[n]:
        dist = dist_from_edges[n][e]
        c = coords[e]
        if c.real == min_x:
            coords[n] = c + dist
        elif c.real == max_x:
            coords[n] = c - dist
        elif c.imag == min_y:
            coords[n] = c + 1j * dist
        elif c.imag == max_y:
            coords[n] = c - 1j * dist

c1 = coords[1]
D1 = 47+30j
D2 = 29+59j
D3 = 56+35j

# Translate to fix light 1 at 0
for num in coords:
    coords[num] -= c1
min_x -= int(c1.real)
max_x -= int(c1.real)
min_y -= int(c1.imag)
max_y -= int(c1.imag)

# Rotate to fix light 2
while coords[2] != D2-D1:
    c2 = coords[2]
    if D2 - D1 == c2.conjugate():
        for num in coords:
            coords[num] = coords[num].conjugate()
        [min_x, max_x, min_y, max_y] = [min_x, max_x, -max_y, -min_y]
        break
    for num in coords:
        coords[num] *= 1j
        [min_x, max_x, min_y, max_y] = [-max_y, -min_y, min_x, max_x]

# Fix c1==D1
for num in coords:
    coords[num] += D1
min_x += int(D1.real)
max_x += int(D1.real)
min_y += int(D1.imag)
max_y += int(D1.imag)

def print_board():
    rev_map = {coords[num]: num for num in coords}
    for i in range(min_y, max_y+1):
        for j in range(min_x, max_x+1):
            coord = j + i*1j
            if coord in rev_map:
                print(f"{(rev_map[coord]):5}", end="")
            else:
                print("     ", end="")
        print()

print(f"{int(coords[2026].real)},{int(coords[2026].imag)}")
