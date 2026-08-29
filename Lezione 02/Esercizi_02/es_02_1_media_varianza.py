"""
Esercizio 1 - Liste
Scrivere le funzioni media() e varianza() che calcolano il corrispondente
valore per una lista di numeri.
"""


# ---------------------------------------------------------------------------
# media() - soluzione 1: ciclo while
# ---------------------------------------------------------------------------
def media_v1(valori: list[float]) -> float:
    somma = 0
    i = 0
    while i < len(valori):
        somma += valori[i]
        i += 1
    return somma / len(valori)


# ---------------------------------------------------------------------------
# media() - soluzione 2: ciclo for con range() e indice
# ---------------------------------------------------------------------------
def media_v2(valori: list[float]) -> float:
    somma = 0
    for i in range(len(valori)):
        somma += valori[i]
    return somma / len(valori)


# ---------------------------------------------------------------------------
# media() - soluzione 3: ciclo for-each (piu' pythonico: non serve l'indice)
# ---------------------------------------------------------------------------
def media_v3(valori: list[float]) -> float:
    somma = 0
    for v in valori:
        somma += v
    return somma / len(valori)


# ---------------------------------------------------------------------------
# media() - soluzione 4: funzione built-in sum()
# ---------------------------------------------------------------------------
def media_v4(valori: list[float]) -> float:
    return sum(valori) / len(valori)


media = media_v4

# ---------------------------------------------------------------------------
# varianza() - soluzione 1: due passaggi sulla lista (calcolo prima la media,
# poi la somma degli scarti al quadrato), con ciclo for-each esplicito
# ---------------------------------------------------------------------------
def varianza_v1(valori: list[float]) -> float:
    m = media(valori)
    somma_scarti = 0
    for v in valori:
        somma_scarti += (v - m) ** 2
    return somma_scarti / len(valori)

def varianza_v0(valori: list[float]) -> float:
    m = media(valori)
    scarti = []
    for v in valori:
        scarti += [(v - m) ** 2]
    return sum(scarti) / len(valori)


# ---------------------------------------------------------------------------
# varianza() - soluzione 2: come sopra, ma con una list comprehension
# ---------------------------------------------------------------------------
def varianza_v2(valori: list[float]) -> float:
    m = media(valori)
    scarti_quadrati = [(v - m) ** 2 for v in valori]
    return sum(scarti_quadrati) / len(valori)


# out = []
# for i in range(0, 101):
#     out += [i]

# out = [i for i in range(101)]


# out = []
# for i in range( 101):
#     out += [1]
# out = [1 for i in range(101)]

# out = [1] * 100


dati = [2, 4, 4, 4, 5, 5, 7, 9]

print("media_v1:", media_v1(dati))
print("media_v2:", media_v2(dati))
print("media_v3:", media_v3(dati))
print("media_v4:", media_v4(dati))

print("varianza_v0:", varianza_v0(dati))
print("varianza_v1:", varianza_v1(dati))
print("varianza_v2:", varianza_v2(dati))