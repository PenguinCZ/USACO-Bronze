read = open("paint.in")

a, b = map(int, read.readline().split())
c, d = map(int, read.readline().split())

nums = [a, b, c, d]

if b < c or d < a:
  answer = (b - a) + (d - c)
else:
  answer = max(nums) - min(nums)

print(answer, file=open("paint.out", "w"))