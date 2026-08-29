"""
Esercizio 2 - Liste
Scrivere la funzione ribalta() che restituisce una lista con gli elementi
in ordine inverso rispetto a quella fornita in input.
"""

# ---------------------------------------------------------------------------
# soluzione 1: ciclo while, si costruisce il risultato scorrendo l'input
# dall'ultimo elemento al primo
# ---------------------------------------------------------------------------
def ribalta_v1(valori: list) -> list:
    risultato = []
    i = len(valori) - 1
    while i >= 0:
        risultato.append(valori[i])
        i -= 1
    return risultato

def ribalta_v0(valori: list) -> list:
    risultato = []
    i = -1
    while i >= -len(valori):
        risultato.append(valori[i])
        i -= 1
    return risultato



# ---------------------------------------------------------------------------
# soluzione 2: ciclo for con range() che scorre gli indici a ritroso
# ---------------------------------------------------------------------------
def ribalta_v2(valori: list) -> list:
    risultato = []
    for i in range(len(valori) - 1, -1, -1):
        risultato.append(valori[i])
    return risultato


# ---------------------------------------------------------------------------
# soluzione 3: ciclo for-each "in avanti", ma si inserisce ogni elemento
# in testa alla lista risultato (insert(0, ...))
# Nota didattica: insert(0, ...) e' O(n), quindi questa versione e' meno
# efficiente delle altre (complessivamente O(n^2)) ma e' concettualmente
# semplice.
# ---------------------------------------------------------------------------
def ribalta_v3(valori: list) -> list:
    risultato = []
    for v in valori:
        risultato.insert(0, v)
    return risultato


# ---------------------------------------------------------------------------
# soluzione 4: ricorsiva
# ---------------------------------------------------------------------------
def ribalta_v4(valori: list) -> list:
    if len(valori) == 0:
        return []
    return ribalta_v4(valori[1:]) + [valori[0]]


# ---------------------------------------------------------------------------
# soluzione 5: slicing (idiomatico Python)
# ---------------------------------------------------------------------------
def ribalta_v5(valori: list) -> list:
    return valori[::-1]


# ---------------------------------------------------------------------------
# soluzione 6: funzione built-in reversed() + list()
# ---------------------------------------------------------------------------
def ribalta_v6(valori: list) -> list:
    # out = []
    # for e in reversed(valori):
    #     out += [e]

    # return [e for e in reversed(valori)]
    return list(reversed(valori))


dati = [4, 1, 7, 9, 2]

print("originale:", dati)
print("ribalta_v0:", ribalta_v0(dati))
print("ribalta_v1:", ribalta_v1(dati))
print("ribalta_v2:", ribalta_v2(dati))
print("ribalta_v3:", ribalta_v3(dati))
print("ribalta_v4:", ribalta_v4(dati))
print("ribalta_v5:", ribalta_v5(dati))
print("ribalta_v6:", ribalta_v6(dati))
print("dati (non modificata):", dati)
