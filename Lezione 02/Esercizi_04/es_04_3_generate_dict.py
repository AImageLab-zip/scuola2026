"""
Esercizio 3 - Dizionari
Scrivi la funzione generate_dict che dato un dizionario e una funzione
(func) genera e ritorna un nuovo dizionario con le stesse chiavi del
dizionario di input e i cui valori sono ottenuti passando quelli
originali alla funzione func.
"""

def generate_dict_v1(d: dict, func) -> dict:
    risultato = {}
    for key, value in d.items():
        risultato[key] = func(value)
    return risultato


def generate_dict_v2(d: dict, func) -> dict:
    risultato = {}
    for key in d:
        risultato[key] = func(d[key])
    return risultato


def generate_dict_v3(d: dict, func) -> dict:
    return {key: func(value) for key, value in d.items()}


def generate_dict_v4(d: dict, func) -> dict:
    return dict(zip(d.keys(), map(func, d.values())))


# funzioni di esempio da passare come parametro
def raddoppia(n):
    return n * 2


def al_quadrato(n):
    return n ** 2


def summa_uno(n):
    return n + 1


if __name__ == "__main__":
    voti = {"Theodore": 10, "Mathew": 11, "Roxanne": 9}

    #ret = [a for a in map(str, range(100))]

    print("voti:", voti)
    print("v1 + raddoppia   :", generate_dict_v1(voti, raddoppia))
    print("v2 + al_quadrato :", generate_dict_v2(voti, al_quadrato))
    print("v3 + str         :", generate_dict_v3(voti, str))

    # una funzione "anonima" definita al volo con lambda
    print("v3 + lambda (+1) :", generate_dict_v3(voti, lambda n: n + 1))
    print("v4 + raddoppia   :", generate_dict_v4(voti, raddoppia))

    # funziona anche con valori non numerici
    nomi = {1: "theodore", 2: "mathew", 3: "roxanne"}
    print("v3 + str.upper   :", generate_dict_v3(nomi, str.upper))

    print("voti (non modificato):", voti)
