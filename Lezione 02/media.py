# ---------------------------------------------------------------------------
# media() - soluzione 4: funzione built-in sum()
# ---------------------------------------------------------------------------
def fun_media_v3(valori: list[float]) -> float:
    return sum(valori) / len(valori)

def fun_media_v1(valori: list[float]) -> float:
    return sum(valori) / len(valori)

def fun_media_v2(valori: list[float]) -> float:
    return sum(valori) / len(valori)


if __name__ == "__main__":
    dati = [2, 4, 4, 4, 5, 5, 7, 9]

    print("input:", dati)
    print("media:", fun_media(dati))

