mat = []
for line in open("input.txt").read().splitlines():
    key, i = line.split(" is ")
    if i.startswith("at"):
        a,b = map(int, i[len("at "):].split(","))
        mat.append({key: 1, "units": a+b*1j})
    if i.startswith("between"):
        a,b = i[len("between "):].split(" and ")
        mat.append({key: 2, a: -1, b: -1, "units": 0})
    elif " from " in i:
        offset,origin = i.split(" from ")
        a,b = map(int, offset.split(","))
        mat.append({key: 1, origin: -1, "units": a+b*1j})

for e in mat:
    first_non_empty_index = next((c for c in e if c != "units" and e[c] != 0))
    entry = e[first_non_empty_index]
    for key in e:
        e[key] /= entry
    for f in mat:
        if e==f:
            continue
        if first_non_empty_index not in f or f[first_non_empty_index] == 0:
            continue
        f_val_in_index = f[first_non_empty_index]
        for c in e:
            if c not in f:
                f[c] = 0
            f[c] -= e[c]*f_val_in_index

reduced_mat = [{key: val for key, val in i.items() if val} for i in mat]
filtered = [{key: val for key, val in i.items()} for i in reduced_mat if "SHOVEL" in i or "X" in i]
for key in ("SHOVEL"), ("X"):
    for row in filtered:
        if key in row:
            print(f"{int(row["units"].real)},{int(row["units"].imag)}")
