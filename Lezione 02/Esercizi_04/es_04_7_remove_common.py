"""
Esercizio 7
Scrivi la funzione remove_common che date due liste rimuove dalla prima
gli elementi che sono gia' nella seconda.

Esempio: a = [1, 2, 3, 4, 2], b = [2, 4, 8]
         dopo remove_common(a, b) -> a vale [1, 3]

La modifica e' *in-place*: la prima lista viene svuotata degli elementi
comuni, la seconda non viene toccata.
"""

def remove_common_v1(a: list, b: list) -> None:
    for elem in list(a):
        if elem in b:
            a.remove(elem)

def remove_common_v2(a: list, b: list) -> None:
    for i in range(len(a) - 1, -1, -1):
        if a[i] in b:
            del a[i]

def remove_common_v3(a: list, b: list) -> None:
    a[:] = [elem for elem in a if elem not in b]

def remove_common_v4(a: list, b: list) -> None:
    da_rimuovere = set(b)
    a[:] = [elem for elem in a if elem not in da_rimuovere]

def remove_common_v5(a: list, b: list) -> None:
    i = 0
    while i < len(a):
        if a[i] in b:
            del a[i]
        else:
            i += 1

def remove_common_sbagliata(a: list, b: list) -> None:
    for elem in a:          # niente copia: salta degli elementi
        if elem in b:
            a.remove(elem)


if __name__ == "__main__":
    b = [2, 4, 8]

    for nome, f in [("v1", remove_common_v1), ("v2", remove_common_v2),
                    ("v3", remove_common_v3), ("v4", remove_common_v4),
                    ("v5", remove_common_v5)]:
        a = [1, 2, 3, 4, 2, 8, 5]
        f(a, b)
        print(f"{nome}: {a}")


    a = [2, 2, 3]
    remove_common_sbagliata(a, [2])
    print("versione sbagliata su [2, 2, 3]:", a, "(dovrebbe essere [3])")
