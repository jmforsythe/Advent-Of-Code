funcs = []

def make_button(txt):
    but = txt[1:-1]
    if but[0] == "*":
        return lambda num: num*int(but[1:])
    elif but[0] == "/":
        return lambda num: num//int(but[1:])
    elif but == "oct":
        return lambda num: int(oct(num)[2:])
    elif but == "bksp":
        return lambda num: num//10
    elif "->" in but:
        a,b = but.split("->")
        return lambda num: int(str(num).replace(a,b))
    else:
        return lambda num: num*10 + int(but)

for txt in open("input.txt").read().strip().split():
    funcs.append(make_button(txt))

poss = set()

for a in funcs:
    for b in funcs:
        for c in funcs:
            poss.add(a(b(c(0))))

print(sum(poss))

seen = set()
q = [0]

while q:
    n = q.pop(0)
    for i in [func(n) for func in funcs]:
        if i>9999:
            continue
        if i in seen:
            continue
        seen.add(i)
        q.append(i)

print(sum(seen))
