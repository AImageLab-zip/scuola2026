testo = input('Dammi un numero intero: ')
n = int(testo)

# i = 2
# while i < n:
#     if n % i == 0:
#         print('Il numero', n, 'non è primo')
#         break
#     i = i + 1
# else:
#     print('Il numero', n, 'è primo')

for i in range(2, n):
    if n % i == 0:
        print('Il numero', n, 'non è primo')
        break
else:
    print('Il numero', n, 'è primo')
