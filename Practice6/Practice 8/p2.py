class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(self.name, 'is eating')


class Cat(Animal):
    def sound(self):
        print(self.name, 'says Meow!')


c1 = Cat('Kitty')

c1.eat()
c1.sound()