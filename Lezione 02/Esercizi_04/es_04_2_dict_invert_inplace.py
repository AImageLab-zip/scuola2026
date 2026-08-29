"""
Esercizio 2 - Dizionari
Scrivi la funzione dict_invert_inplace che dato un dizionario con valori
univoci scambia chiavi e valori *in-place*.

"In-place" significa che NON si crea e restituisce un nuovo dizionario:
si modifica l'oggetto ricevuto come parametro, cosi' che la modifica sia
visibile anche a chi ha chiamato la funzione.
"""

def dict_invert_inplace_v1(d: dict) -> None:
    coppie = list(d.items())
    d.clear()
    for key, value in coppie:
        d[value] = key


def dict_invert_inplace_v2(d: dict) -> None:
    invertito = {value: key for key, value in d.items()}
    d.clear()
    d.update(invertito)


def dict_invert_inplace_v3(d: dict) -> None:
    for key in list(d.keys()):
        value = d.pop(key)
        d[value] = key


def dict_invert_inplace_v4(d: dict) -> None:
    for k in d.copy().keys():
        v = d.pop(k)
        d[v] = k


if __name__ == "__main__":
    students = {"Theodore": 10, "Mathew": 11, "Roxanne": 9}
    print("prima :", students)
    dict_invert_inplace_v1(students)
    print("dopo v1:", students)
    dict_invert_inplace_v1(students)  # applicandola due volte si torna all'originale
    print("dopo v1 x2:", students)

    d2 = {"a": 1, "b": 2, "c": 3}
    dict_invert_inplace_v2(d2)
    print("dopo v2:", d2)

    d3 = {"a": 1, "b": 2, "c": 3}
    dict_invert_inplace_v3(d3)
    print("dopo v3:", d3)

    d4 = {"a": 1, "b": 2, "c": 3}
    dict_invert_inplace_v4(d4)
    print("dopo v4:", d3)
