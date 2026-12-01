from collections import Counter

counter = Counter(open("input.txt").read().split())
arr = [int(x[0]) for x in counter.most_common()]
print(arr[0]*arr[1]*arr[2])
print(arr[-1]*arr[-2]*arr[-3])
