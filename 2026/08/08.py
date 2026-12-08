lines = open("input.txt").read().splitlines()
seed = lines[0].split(": ")[1]
start = int(lines[1].split(": ")[1])
length = int(lines[2].split(": ")[1])

p = seed
i = 1
while len(p) <= start+length:
    p += p[i-1:i+i-1][::-1]
    i += 1
print(p[start-1:start-1+length])

# sum of 1->n = n(n+1)/2
# sqrt (100000000000000+start+length) =~= 10000000
OFFSET = 100000000000000

while len(p)*len(p) <= 10*OFFSET+start+length:
    p += p[i-1:i+i-1][::-1]
    i += 1

fake_length = len(p)
while fake_length+i < OFFSET+start+length:
    fake_length += i
    i += 1
# next copy starts at fake_length
string_to_add = p[i-1:i+i-1][::-1]
print(string_to_add[OFFSET-1-fake_length+start:OFFSET-1-fake_length+start+length])
