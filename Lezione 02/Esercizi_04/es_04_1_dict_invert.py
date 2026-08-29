"""
Esercizio 1 - Dizionari
Scrivi la funzione dict_invert che dato un dizionario con valori univoci
genera e ritorna un NUOVO dizionario con chiavi e valori invertiti.
"""

def dict_invert_v1(d: dict) -> dict:
    risultato = {}
    for key in d:
        value = d[key]
        risultato[value] = key
    return risultato


def dict_invert_v2(d: dict) -> dict:
    risultato = {}
    for key, value in d.items():
        risultato[value] = key
    return risultato


def dict_invert_v3(d: dict) -> dict:
    return {value: key for key, value in d.items()}


def dict_invert_v4(d: dict) -> dict:
    return dict(zip(d.values(), d.keys()))



if __name__ == "__main__":
    students = {
        "Theodore": 10,
        "Mathew": 11,
        "Roxanne": 9,
    }

    print("students:", students)
    print("dict_invert_v1:", dict_invert_v1(students))
    print("dict_invert_v2:", dict_invert_v2(students))
    print("dict_invert_v3:", dict_invert_v3(students))
    print("dict_invert_v4:", dict_invert_v4(students))
    print("students (non modificato):", students)

