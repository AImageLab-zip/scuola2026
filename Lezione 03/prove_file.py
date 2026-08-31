import locale
print(locale.getpreferredencoding())

f = open('input.txt', encoding='utf8')
# Leggi tutto (a mano)
# s = ''
# while True:
#     a = f.read(1)
#     if a == '':
#         break
#     s = s + a

# Leggi tutto (one shot)
# s = f.read()

# Leggi una riga alla volta
# while True:
#     line = f.readline()
#     if line == '':
#         break
#     line = line.rstrip('\n')
#     print(line)

# Leggi una riga alla volta e mettile in una lista
# lst = []
# while True:
#     line = f.readline()
#     if line == '':
#         break
#     # line = line.rstrip('\n')
#     lst.append(line)
# print(lst)

# Versione "easy"
# lst = f.readlines()
# print(lst)

lst = []
for line in f:
    line = line.rstrip('\n')
    lst.append(line)
print(lst)
