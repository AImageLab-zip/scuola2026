def MCD(m: int, n: int) -> int:
    p = min(m, n)
    mcd = 1
    for i in range(2, p + 1):
        if m % i == 0 and n % i == 0:
            mcd = i
    return mcd


print('Dammi due numeri interi m e n')
m = int(input('m: '))
n = int(input('n: '))
print('Il M.C.D. tra', m, 'e', n, 'è', MCD(m, n))
