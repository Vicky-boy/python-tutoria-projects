class pet: 
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show(self):
        print(f'i am {self.name} and i am {self.age} years old')

class dog(pet):
    def bark(self):
        print ('wo wo wo wo')

class cat(pet):
    def meow(self):
        print('meow meow meow')

p = pet( 'bingo', 20)
p.show()

dog1 = dog('john' ,18)
cat1 = cat('kitty',15)

dog1.show()