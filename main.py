def poly_multiply(p, q):
    res = [0]*(len(p) + len(q) - 1)
    for i in range(len(p)):
        for j in range(len(q)):
            res[i+j] += p[i] * q[j]
    return res

n = int(input("Введіть кількість точок n: "))

x = []
y = []

print("Введіть значення x:")
for i in range(n):
    x.append(float(input()))

print("Введіть значення y:")
for i in range(n):
    y.append(float(input()))

x_star = float(input("Введіть точку x*: "))

P = [0] * n 

for i in range(n):
    Li = [1]
    denom = 1
    for j in range(n):
        if i != j:
            Li = poly_multiply(Li, [1, -x[j]])
            denom *= (x[i] - x[j])
    Li = [coef * y[i] / denom for coef in Li]
    P = [P[k] + Li[k] for k in range(len(P))]

y_star = 0
deg = len(P) - 1
for i in range(len(P)):
    y_star += P[i] * (x_star ** (deg - i))

print(f"y* = {y_star}")