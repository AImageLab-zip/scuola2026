"""
Esercizio 4 - Dizionari
Scrivi la funzione occorrenze che data una lista (o una stringa) crea e
ritorna un dizionario che ha per chiavi gli elementi della lista (o i
caratteri della stringa) e per valore il numero di occorrenze di quel
elemento (o di quel carattere).

Esempio: occorrenze("abracadabra") -> {'a': 5, 'b': 2, 'r': 2, 'c': 1, 'd': 1}
"""

def occorrenze_v1(sequenza) -> dict:
    risultato = {}
    for elem in sequenza:
        if elem in risultato:
            risultato[elem] = risultato[elem] + 1
        else:
            risultato[elem] = 1
    return risultato


def occorrenze_v2(sequenza) -> dict:
    risultato = {}
    for elem in sequenza:
        risultato[elem] = risultato.get(elem, 0) + 1
    return risultato


def occorrenze_v3(sequenza) -> dict:
    risultato = {}
    for elem in sequenza:
        risultato.setdefault(elem, 0)
        risultato[elem] = risultato[elem] + 1
    return risultato

def occorrenze_v0(sequenza) -> dict:
    risultato = dict(zip(set(sequenza), [0] * len(sequenza)))
    for elem in sequenza:
        risultato[elem] = risultato[elem] + 1
    return risultato


def occorrenze_v4(sequenza) -> dict:
    risultato = {} 
    for elem in set(sequenza):
        risultato[elem] = sequenza.count(elem)
    return risultato

def occorrenze_v5(sequenza) -> dict:
    return {elem: sequenza.count(elem) for elem in set(sequenza)}


from collections import Counter

def occorrenze_v6(sequenza) -> dict:
    return dict(Counter(sequenza))


if __name__ == "__main__":
    parola = "abracadabra"
    print("stringa:", parola)
    print("v1:", occorrenze_v1(parola))
    print("v2:", occorrenze_v2(parola))
    print("v3:", occorrenze_v3(parola))
    print("v4:", occorrenze_v4(parola))

    lista = [4, 1, 1, 4, 7, 9, 7, 4]
    print()
    print("lista:", lista)
    print("v1:", occorrenze_v1(lista))
    print("v2:", occorrenze_v2(lista))
    print("v3:", occorrenze_v3(lista))
    print("v0:", occorrenze_v3(lista))
