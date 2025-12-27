def f(x):
    return x**3 - x - 2

a = 1
b = 2
toleransi = 0.0001
iterasi = 0

while (b - a) >= toleransi:
    c = (a + b) / 2

    if f(c) == 0:
        break
    elif f(a) * f(c) < 0:
        b = c
    else:
        a = c

    iterasi += 1

print("===================================")
print("HASIL METODE BISECTION")
print("Akar persamaan =", c)
print("Jumlah iterasi =", iterasi)
print("===================================")
