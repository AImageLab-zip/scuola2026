# Replace
dato = 'primo,secondo,terzo'
print(dato)
print(dato.replace(',', ' '))

# Split senza parametri
dato2 = '''prova   test  bambi
cane gatto'''
print(dato2.split())

# Split con parametri
dato3 = '''prova,,,test,,bambi,cane,gatto'''
print(dato3.split(','))
# Split con parametro "spazio"
print(dato2.split(' '))

#Esempio formattazione stringhe
m = 15
n = 9
p = min(m, n)
mcd = 1
for i in range(2, p + 1):
    if m % i == 0 and n % i == 0:
        mcd = i

# Output con print
print('Il M.C.D. tra', m, 'e', n, 'è', mcd)
# Costruzione di stringa con +
msg = 'Il M.C.D. tra ' + str(m) + ' e ' + str(n) + ' è ' + str(mcd)
print(msg)
# Costruzione di stringa con .format()
msg = 'Il M.C.D. tra {} e {} è {}'.format(m, n, mcd)
print(msg)
# Formattazione di numeri float
msg = 'Numero: {:.30f}'.format(3.1415926535897932384626433832795)
print(msg)

# Altro modo (f-strings)
msg = ('Il M.C.D. tra {primo} e {secondo} è {terzo}'
       .format(primo=m, secondo=n, terzo=mcd))
print(msg)
msg = ('Il M.C.D. tra {m} e {n} è {mcd}'
       .format(m=m, n=n, mcd=mcd))
print(msg)
msg = f'Il M.C.D. tra {m} e {n} è {mcd}'
print(msg)
msg = f'Il M.C.D. tra {m:*^10} e {n:*^10} è {mcd:*^10}'
print(msg)
