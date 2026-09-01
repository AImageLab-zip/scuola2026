class MiaProperty:
    def __init__(self, fget=None, fset=None, fdel=None, doc=None):
        self.fget = fget        # funzione chiamata in lettura
        self.fset = fset        # funzione chiamata in scrittura
        self.fdel = fdel        # funzione chiamata in cancellazione
        self.__doc__ = doc
        self.nome = "?"         # verra' impostato da __set_name__

    def __set_name__(self, owner, nome):
        self.nome = nome

    def __get__(self, istanza, owner=None):
        # Manca la gestione degli errori
        return self.fget(istanza)

    def __set__(self, istanza, valore):
        # Manca la gestione degli errori
        self.fset(istanza, valore)

    def __delete__(self, istanza):
        # Manca la gestione degli errori
        self.fdel(istanza)

    def getter(self, fget):
        return type(self)(fget, self.fset, self.fdel, self.__doc__)

    def setter(self, fset):
        return type(self)(self.fget, fset, self.fdel, self.__doc__)

    def deleter(self, fdel):
        return type(self)(self.fget, self.fset, fdel, self.__doc__)


class Persona:
    def __init__(self, nome, eta):
        self.nome = nome
        self.eta = eta          # anche qui: assegnare chiama il setter

    # def eta(self):
    #     return self.__eta
    # eta = MiaProperty(eta)

    @MiaProperty
    def eta(self):
        return self.__eta

    @eta.setter
    def eta(self, nuova_eta):
        if not isinstance(nuova_eta, int):
            raise TypeError("L'eta' deve essere un intero")
        if nuova_eta < 30:
            self.__eta = nuova_eta
        else:
            print("Mai! Ho sempre meno di 30 anni!")
    #set_eta = eta.setter(fget=set_eta)

    # def set_eta(self, nuova_eta):
    #     if not isinstance(nuova_eta, int):
    #         raise TypeError("L'eta' deve essere un intero")
    #     if nuova_eta < 30:
    #         self.__eta = nuova_eta
    #     else:
    #         print("Mai! Ho sempre meno di 30 anni!")
    # eta = eta.setter(fset=set_eta)

if __name__ == "__main__":
    p = Persona("Josiah Wang", 20)      # anche __init__ passa dal setter
    print(f"{p.nome}, {p.eta} anni")

    p.eta = 10                          # -> MiaProperty.__set__
    print("dopo p.eta = 10 ->", p.eta)

    p.eta = 70                          # rifiutata dal setter
    print("dopo p.eta = 70 ->", p.eta)

