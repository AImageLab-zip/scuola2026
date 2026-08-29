#import media as m
from media import fun_media_v1 as mean1, fun_media_v2 as mean2

def varianza(valori: list[float]) -> float:
    m = mean1(valori)
    somma_scarti = 0
    for v in valori:
        somma_scarti += (v - m) ** 2
    return somma_scarti / len(valori)


if __name__ == "__main__":
    dati = [2, 4, 4, 4, 5, 5, 7, 9]
    print("varianza:", varianza(dati))
