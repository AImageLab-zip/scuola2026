"""
Esercizio 5
Scrivi la funzione third_largest che data una lista di numeri ritorna il
terzo piu' grande in essa contenuto. Se la lista contiene meno di tre
elementi la funzione ritorna None.
"""

def third_largest_v1(numeri: list) -> float | None:
    if len(numeri) < 3:
        return None
    ordinati = sorted(numeri, reverse=True)
    return ordinati[2]


def third_largest_v2(numeri: list) -> float | None:
    if len(numeri) < 3:
        return None
    return sorted(numeri)[-3]


def third_largest_v3(numeri: list) -> float | None:
    if len(numeri) < 3:
        return None
    copia = list(numeri) # copia = numeri[:]
    for _ in range(2):
        copia.remove(max(copia))
    return max(copia)


def third_largest_v4(numeri: list) -> float | None:
    if len(numeri) < 3:
        return None

    # inizializzo con i primi tre elementi gia' ordinati
    primo, secondo, terzo = sorted(numeri[:3], reverse=True)

    for n in numeri[3:]:
        if n > primo:
            primo, secondo, terzo = n, primo, secondo
        elif n > secondo:
            secondo, terzo = n, secondo
        elif n > terzo:
            terzo = n

    return terzo


def third_largest_distinct(numeri: list) -> float | None:
    distinti = sorted(set(numeri), reverse=True)
    if len(distinti) < 3:
        return None
    return distinti[2]


if __name__ == "__main__":
    dati = [4, 1, 12, 9, 7, 3]
    print("dati:", dati)
    print("v1:", third_largest_v1(dati))
    print("v2:", third_largest_v2(dati))
    print("v3:", third_largest_v3(dati))
    print("v4:", third_largest_v4(dati))
    print("dati (non modificata):", dati)

    print()
    print("lista corta [5, 2]:", third_largest_v1([5, 2]), third_largest_v4([5, 2]))

    con_duplicati = [9, 9, 7, 5]
    print()
    print("con duplicati:", con_duplicati)
    print("v1 (duplicati contati) :", third_largest_v1(con_duplicati))
    print("v4 (duplicati contati) :", third_largest_v4(con_duplicati))
    print("distinct (duplicati no):", third_largest_distinct(con_duplicati))
