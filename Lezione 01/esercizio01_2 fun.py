def somma_da_1_a_n(n: int) -> int:
    somma = 0
    for i in range(1, n + 1):
        somma = somma + i
    return somma


testo = input('Dammi un numero intero: ')
n = int(testo)
x = somma_da_1_a_n(n)
print('La somma dei numeri da 1 a', n, 'è', x)

x = somma_da_1_a_n(n * 2)
print('La somma dei numeri da 1 a', n * 2, 'è', x)
