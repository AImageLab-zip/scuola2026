print('Dammi due numeri interi m e n')
m = int(input('m: '))
n = int(input('n: '))

# if m < n:
#     p = m
# else:
#     p = n
p = min(m, n)

# MCD = 1
# i = 2
# while i <= m and i <= n:
#     if m % i == 0 and n % i == 0:
#         MCD = i
#     i = i + 1

mcd = 1
for i in range(2, p + 1):
    if m % i == 0 and n % i == 0:
        mcd = i

print('Il M.C.D. tra', m, 'e', n, 'è', mcd)
