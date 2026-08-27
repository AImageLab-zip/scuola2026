a = input('Scrivi qualcosa: ')

dati = [3, 91, -7, 23]
query = -8

# i = 0
# while i < n:
#     # Faccio qualcosa
#     i = i + 1

i = 0
while i < len(dati):
    if query == dati[i]:
        print('Trovato.')
        break
    i = i + 1
else:
    print('Non trovato.')

print('Fine.')