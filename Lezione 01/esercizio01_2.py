testo = input('Dammi un numero intero: ')
n = int(testo)

# somma = 0
# i = 1
# while i <= n:
#     somma = somma + i
#     i = i + 1

somma = 0
for i in range(1, n + 1):
    somma = somma + i

print('La somma dei numeri da 1 a', n, 'è', somma)
