def media(numeri: list) -> float:
    # Versione while
    # somma = 0
    # n = len(numeri)
    # i = 0
    # while i < n:
    #     somma = somma + numeri[i]
    #     i = i + 1
    # return somma / n

    # Versione for 1
    # somma = 0
    # n = len(numeri)
    # for i in range(n):
    #     somma = somma + numeri[i]
    # return somma / n

    # Versione for 2
    somma = 0
    n = len(numeri)
    for x in numeri:
        somma = somma + x
    return somma / n


def varianza(numeri: list) -> float:
    mu = media(numeri)
    # scrivi qui il corpo della funzione
    return 0.0

vals = [23, 56, 34, 12, 27, 9]
print('La media è', media(vals))  # 26.8333333...
print('La varianza è', varianza(vals))
