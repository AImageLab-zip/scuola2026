"""
Esercizio 6
Scrivi la funzione max_product che data una lista di numeri trova e
ritorna la coppia che ha prodotto massimo.
"""

def max_product_v1(numeri: list) -> tuple | None:
    if len(numeri) < 2:
        return None

    migliore = (numeri[0], numeri[1])
    prodotto_massimo = numeri[0] * numeri[1]

    for i in range(len(numeri)):
        for j in range(i + 1, len(numeri)):
            prodotto = numeri[i] * numeri[j]
            if prodotto > prodotto_massimo:
                prodotto_massimo = prodotto
                migliore = (numeri[i], numeri[j])

    return migliore


[-30, 10, 15, 20, 20]

def max_product_v2(numeri: list) -> tuple | None:
    if len(numeri) < 2:
        return None

    ordinati = sorted(numeri)
    coppia_bassa = (ordinati[0], ordinati[1])
    coppia_alta = (ordinati[-2], ordinati[-1])

    if coppia_bassa[0] * coppia_bassa[1] > coppia_alta[0] * coppia_alta[1]:
        return coppia_bassa
    return coppia_alta


def max_product_v3(numeri: list) -> tuple | None:
    if len(numeri) < 2:
        return None

    max1 = max2 = float("-inf")   # i due piu' grandi
    min1 = min2 = float("inf")    # i due piu' piccoli

    for n in numeri:
        if n > max1:
            max1, max2 = n, max1
        elif n > max2:
            max2 = n

        if n < min1:
            min1, min2 = n, min1
        elif n < min2:
            min2 = n

    if min1 * min2 > max1 * max2:
        return (min1, min2)
    return (max2, max1)


from itertools import combinations

def max_product_v4(nums: list[int]) -> int:
    return max([c[0]*c[1] for c in combinations(nums, 2)])

def max_product_v4(numeri: list) -> tuple | None:
    if len(numeri) < 2:
        return None
    return max(combinations(numeri, 2), key=lambda coppia: coppia[0] * coppia[1])


# d = {1:4, 2:8, 3:6}
# print(max(d, key=lambda k: d[k]))


def prova(numeri):
    print("lista:", numeri)
    for nome, f in [("v1", max_product_v1), ("v2", max_product_v2),
                    ("v3", max_product_v3), ("v4", max_product_v4)]:
        coppia = f(numeri)
        if coppia is None:
            print(f"  {nome}: None")
        else:
            print(f"  {nome}: {coppia} -> prodotto {coppia[0] * coppia[1]}")
    print()


if __name__ == "__main__":
    prova([1, 5, 3, 9, 2])
    prova([-10, -8, 1, 3])        # vince la coppia dei due negativi
    prova([-4, -2, 0, 1])         # anche qui: (-4, -2) -> 8
    prova([7, 2])
    prova([42])                   # meno di due elementi -> None
