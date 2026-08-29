"""
Esercizio 3 - Liste
Scrivere la funzione potenze() che accetta due numeri base e maxesp
(intero). La funzione restituisce una lista con le potenze di base
da 1 a maxesp (esponenti 1, 2, 3, ..., maxesp).

Esempio: potenze(2, 4) -> [2, 4, 8, 16]
"""


# ---------------------------------------------------------------------------
# soluzione 1: ciclo while, calcolando ogni potenza con l'operatore **
# ---------------------------------------------------------------------------
def potenze_v1(base: float, maxesp: int) -> list[float]:
    risultato = []
    esp = 1
    while esp <= maxesp:
        risultato.append(base ** esp)
        esp += 1
    return risultato


# ---------------------------------------------------------------------------
# soluzione 2: ciclo for con range()
# ---------------------------------------------------------------------------
def potenze_v2(base: float, maxesp: int) -> list[float]:
    risultato = []
    for esp in range(1, maxesp + 1):
        risultato.append(base ** esp)
    return risultato


# ---------------------------------------------------------------------------
# soluzione 3: senza usare l'operatore **, moltiplicando via via per base
# (mostra come si potrebbe implementare la potenza "a mano")
# ---------------------------------------------------------------------------
def potenze_v3(base: float, maxesp: int) -> list[float]:
    risultato = []
    valore_corrente = 1
    for _ in range(maxesp):
        valore_corrente *= base
        risultato.append(valore_corrente)
    return risultato


# ---------------------------------------------------------------------------
# soluzione 4: list comprehension (idiomatico Python)
# ---------------------------------------------------------------------------
def potenze_v4(base: float, maxesp: int) -> list[float]:
    return [base ** esp for esp in range(1, maxesp + 1)]


# ---------------------------------------------------------------------------
# soluzione 5: ricorsiva
# ---------------------------------------------------------------------------
def potenze_v5(base: float, maxesp: int) -> list[float]:
    if maxesp == 0:
        return []
    return potenze_v5(base, maxesp - 1) + [base ** maxesp]


b, n = 2, 5

print("potenze_v1:", potenze_v1(b, n))
print("potenze_v2:", potenze_v2(b, n))
print("potenze_v3:", potenze_v3(b, n))
print("potenze_v4:", potenze_v4(b, n))
print("potenze_v5:", potenze_v5(b, n))
