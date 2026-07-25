read = open("mixmilk.in")

capacity = []
milk = []

for _ in range(3):
    c, m = map(int, read.readline().split())
    capacity.append(c)
    milk.append(m)

for i in range(100):
    c1 = i % 3
    c2 = (i + 1) % 3

    f = milk[c1]
    s = milk[c2]

    amount = min(capacity[c2] - s, f) 
    
    f -= amount
    s += amount

    milk[c1] = f
    milk[c2] = s

with open("mixmilk.out", "w") as out:
    for amount in milk:
        out.write(str(amount) + "\n")