"""
Esercizio 5 - Liste
Scrivere la funzione nodup_ord() che restituisce una lista con gli stessi
numeri di quella fornita in input, ma presenti una volta sola e nello
STESSO ORDINE con cui sono stati incontrati la prima volta nell'input.

Esempio: nodup_ord([4, 1, 1, 4, 7, 9, 7]) deve ritornare [4, 1, 7, 9].
"""


# ---------------------------------------------------------------------------
# soluzione 1: ciclo esplicito con controllo manuale di presenza
# (stessa idea dell'esercizio nodup, ma qui l'ordine e' gia' garantito
# perche' si scorre la lista dall'inizio alla fine)
# ---------------------------------------------------------------------------
def nodup_ord_v1(valori: list) -> list:
    risultato = []
    for v in valori:
        gia_presente = False
        for r in risultato:
            if r == v:
                gia_presente = True
                break
        if not gia_presente:
            risultato.append(v)
    return risultato


# ---------------------------------------------------------------------------
# soluzione 2: usando l'operatore "in"
# ---------------------------------------------------------------------------
def nodup_ord_v2(valori: list) -> list:
    risultato = []
    for v in valori:
        if v not in risultato:
            risultato.append(v)
    return risultato


# ---------------------------------------------------------------------------
# soluzione 3: usando un set "di appoggio" per ricordare velocemente cosa
# e' gia' stato incontrato. E' piu' efficiente della v2 perche' controllare
# se un elemento e' in un set e' molto piu' veloce che controllarlo in una
# lista (specialmente per liste lunghe).
# ---------------------------------------------------------------------------
def nodup_ord_v3(valori: list) -> list:
    risultato = []
    gia_visti = set()
    for v in valori:
        if v not in gia_visti:
            risultato.append(v)
            gia_visti.add(v)
    return risultato

dati = [4, 1, 1, 4, 7, 9, 7]

print("dati:", dati)
print("nodup_ord_v1:", nodup_ord_v1(dati))
print("nodup_ord_v2:", nodup_ord_v2(dati))
print("nodup_ord_v3:", nodup_ord_v3(dati))    