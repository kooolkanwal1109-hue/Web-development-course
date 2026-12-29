class Parrot:
    species = "bird"

    def __init__(self, name, age):
        self.name = name
        if age < 0:
            age = 0
        self.age = age

parrot_name = input("name of the parrot? ")
blu = Parrot(parrot_name, 10)
woo = Parrot("Woo", 15)
print(f"{blu.name} is a {blu.species}.")
print(f"{woo.name} is a {woo.species}.")
