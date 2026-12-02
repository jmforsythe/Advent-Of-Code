colours = "roygbv"
rev = {c: i for i,c in enumerate(colours)}
s = open("input.txt").read().strip()

def run(code):
    tot = 0
    for c in code:
        m = tot % 6
        tot += 6 if m==rev[c] else (6+rev[c]-m) % 6
    return tot

print(run(s))
print(run(sorted(s, key=lambda x: "rvbgyo".index(x))))
