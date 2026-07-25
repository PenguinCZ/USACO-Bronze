n = int(input())

weight = sorted(list(map(int, input().split())))
remaining = []
diff = 0
final = 99999

for i in range(2*n):
  for j in range(i+1, 2*n):
    for k in range(len(weight)):
      if k != i and k != j:
        remaining.append(weight[k])
    for num in range(0, len(remaining),  2):
      diff += remaining[num + 1] - remaining[num]
    if final > diff:
      final = diff

    diff = 0
    remaining = []

print(final)