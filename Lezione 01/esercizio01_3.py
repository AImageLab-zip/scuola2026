print('Dammi due numeri interi m e n')
testo = input('m: ')
m = int(testo)
testo = input('n: ')
n = int(testo)

MCD = 1
i = 2
while i <= m and i <= n:
    if m % i == 0 and n % i == 0:
        MCD = i
    i = i + 1

print('Il M.C.D. tra', m, 'e', n, 'è', MCD)
