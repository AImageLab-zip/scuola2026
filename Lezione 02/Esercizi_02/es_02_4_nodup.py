"""
Esercizio 4 - Liste
Scrivere la funzione nodup() che restituisce una lista con gli stessi
numeri di quella fornita in input, ma presenti una volta sola, in
QUALSIASI ordine.

Esempio: nodup([4, 1, 1, 4, 7, 9, 7]) potrebbe ritornare [1, 4, 7, 9],
oppure [9, 4, 7, 1], o qualsiasi altra permutazione: l'ordine non conta.
"""

# ---------------------------------------------------------------------------
# soluzione 1: ciclo esplicito, si controlla "a mano" se l'elemento e' gia'
# presente nel risultato prima di aggiungerlo
# ---------------------------------------------------------------------------
def nodup_v1(valori: list) -> list:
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
# soluzione 2: come sopra, ma usando l'operatore "in" al posto del ciclo
# interno (Python controlla la presenza per noi)
# ---------------------------------------------------------------------------
def nodup_v2(valori: list) -> list:
    risultato = []
    for v in valori:
        if v not in risultato:
            risultato.append(v)
    return risultato


# ---------------------------------------------------------------------------
# soluzione 3: usando un insieme (set), che per definizione non ammette
# duplicati. E' la soluzione piu' efficiente, ma non garantisce alcun
# ordine particolare nel risultato.
# ---------------------------------------------------------------------------
def nodup_v3(valori: list) -> list:
    return list(set(valori))


# ---------------------------------------------------------------------------
# soluzione 4: ordinando prima la lista, poi eliminando i duplicati
# consecutivi (funziona perche' dopo l'ordinamento tutti i duplicati
# diventano adiacenti)
# ---------------------------------------------------------------------------
def nodup_v4(valori: list) -> list:
    # if len(valori_ordinati) == 0:
    #     return []
    valori_ordinati = sorted(valori)
    # risultato = [valori_ordinati[0]]
    risultato = valori_ordinati[:1]
    for v in valori_ordinati:
        if risultato[-1] != v:
            risultato.append(v)
    return risultato

dati = [4, 1, 1, 4, 7, 9, 7]

print("dati:", dati)
print("nodup_v1:", nodup_v1(dati))
print("nodup_v2:", nodup_v2(dati))
print("nodup_v3:", nodup_v3(dati))
print("nodup_v4:", nodup_v4(dati))
print("nodup_v4_lista_vuota:", nodup_v4([]))
