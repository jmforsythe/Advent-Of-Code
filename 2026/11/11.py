from collections import defaultdict
import re

def combine(intervals):
    deltas = defaultdict(int)
    for start, end, count in intervals:
        deltas[start] += count
        deltas[end + 1] -= count
    out = []
    running = 0
    points = sorted(deltas)
    for a, b in zip(points, points[1:]):
        running += deltas[a]
        if running == 0:
            continue
        if out and out[-1][1] == a - 1 and out[-1][2] == running:
            out[-1] = (out[-1][0], b - 1, running)
        else:
            out.append((a, b - 1, running))
    return out

acc = 2026
for line in open("input.txt").read().splitlines():
    if "if" in line:
        line += " else acc"
    acc = eval(line.split(" = ")[1])
print(acc)

possible_intervals = [(float('-inf'), float('inf'), 1)]
for line in open("input.txt").read().splitlines():
    _, exp = line.split(" = ")
    cond = None
    if "if" in exp:
        exp, cond = exp.split(" if ")
    if cond is None:
        new_possible_intervals = []
        for start, end, count in possible_intervals:
            if m := re.match(r"acc \+ ([\+\-\d+]*)", exp):
                new_possible_intervals.append((start + int(m.group(1)), end + int(m.group(1)), count))
            elif m := re.match(r"([\+\-\d+]*) \- acc", exp):
                new_possible_intervals.append((int(m.group(1)) - end, int(m.group(1)) - start, count))
        possible_intervals = new_possible_intervals
    else:
        new_possible_intervals = []
        for start, end, count in possible_intervals:
            # trim the interval on the condition: the part where it holds gets transformed, the rest passes through
            k = int(re.search(r"-?\d+", cond).group())
            if "<" in cond:
                (start, end), (rest_start, rest_end) = (start, min(end, k-1)), (max(start, k), end)
            else:
                (start, end), (rest_start, rest_end) = (max(start, k+1), end), (start, min(end, k))
            if rest_start <= rest_end:
                new_possible_intervals.append((rest_start, rest_end, count))
            if start > end:
                continue

            if m := re.match(r"acc \+ ([\+\-\d+]*)", exp):
                new_start = start + int(m.group(1))
                new_end = end + int(m.group(1))
            elif m := re.match(r"([\+\-\d+]*) \- acc", exp):
                new_start = int(m.group(1)) - end
                new_end = int(m.group(1)) - start
            else:
                continue
            new_possible_intervals.append((new_start, new_end, count))

        possible_intervals = new_possible_intervals
    possible_intervals = combine(possible_intervals)

print(sum(count for start, end, count in possible_intervals if start <= 2026 <= end))
