def is_prime(n: int) -> bool:
    for i in range(2, n):
        if n % i == 0:
            return False
    return True


testo = input('Dammi un numero intero: ')
n = int(testo)
if is_prime(n):
    print('Il numero', n, 'è primo')
else:
    print('Il numero', n, 'non è primo')
    
