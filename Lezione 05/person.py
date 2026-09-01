class Person:

    def __init__(self, firstname = "Federico", lastname = "Bolelli", age = 5):
        self.firstname = firstname
        self.lastname = lastname
        self.age = age

    def greet(self, message):
        self.new_attr = 53
        print(f"{self.firstname} {self.lastname} says {message}!")

    def get_fullname(self):
        return f"{self.firstname} {self.lastname}"

    @staticmethod
    def class_function():
        return 42

    def __str__(self):
        return f"A person named {self.get_fullname()} aged {self.age}"

    # Default Python implementation    
    def __str__(self):
        return f"<{self.__class__.__module__}.{type(self).__name__} object at {hex(id(self))}>"

    # # Default Python implementation
    # def __repr__(self):
    #     return f"<{self.__class__.__module__}.{type(self).__name__} object at {hex(id(self))}>"

    # def __add__(self, other: int):
    #     return self.age + other.age

    def __add__(self, other):
        # if not isinstance(other, Person):
        #     return
        if isinstance(other, int):
            return Person(self.firstname, 
                                self.lastname,
                                self.age + other)    
        else:
            return Person(self.firstname + other.firstname, 
                        self.lastname + other.lastname,
                        self.age + other.age)

    def __iadd__(self, other):
        self.firstname += other.firstname 
        self.lastname += other.lastname
        self.age += other.age
        return self

    def __radd__(self, other):
        pass

    # def __iadd__(self, other):
    #     self = self.age + other.age
    #     return self


p1 = Person(age=20)
p2 = Person()

sum = p1 + p2

p1 += p2  # p1 = p1 + p2

# p1 + 2
# 2 + p1

person = Person("Federico", "Bolelli", 20) 	# What do you mean I don't look 20? 😅
person.greet("I love Beer 🍺🍺!")
Person.greet(person, "I love Beer 🍺🍺!")

person.other_attr = "ciao"
#person.other_fun = foo

person.class_function()
Person.class_function()



person2 = Person("Costantino", "Grana", "30")

# person + person2
# person.__add__(person2)
# Person.__add__(person, person2)

person.class_function()

print(person.age)
print(person.get_fullname())
print(person)
print(type(person))
