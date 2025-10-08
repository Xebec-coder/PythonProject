# Створіть клас Pet з атрибутами
#  name – ім’я тварини
#  satiety – рівень ситості(від 0 до 100, за замовчуванням 50)
#  energy – рівень енергії (від 0 до 100, за замовчуванням 50)
# Методи:
#  sleep() – збільшує energy до 100
#  eat(food_amont) – їсть, збільшує satiety на food_amount
#  play(activity_level) – абстрактний метод
#  make_sound() – просто pass
# Створіть клас Cat
# Методи:
#  play(activity_level) – якщо satiety > 60, зменшує energy на
# 2*acticity_level та satiety на acticity_level
#  make_sound() – виводить ‘Мяу’
#  catch_mouse() – якщо energy > 30, ловить мишу. Якщо
# satiety > 40, то грається з мишею, інакше їсть
# Створіть клас Dog
# Методи:
#  play(activity_level) – якщо satiety > 15, зменшує energy на
# acticity_level//2 та satiety на acticity_level//2
#  make_sound() – виводить ‘Гав’
#  fetch_ball() – ловить м’яча якщо satiety>10, зменшує
# energy на 5

class Pet:
    def __init__(self, name, satiety = 50, energy = 50):
        self.name = name
        self.satiety = satiety
        self.energy = energy

    def sleep(self):
        self.energy = 100

    def eat(self, food_amount):
        self.energy += food_amount

    def play(self, activity_level):
        None

    def make_sound(self):
        pass

class Cat(Pet):
    def __init__(self, name, satiety = 50, energy = 50):
        Pet.__init__(self, name, satiety, energy)

    def play(self, activity_level):
        if self.satiety > 60:
            self.energy -= 2 * activity_level
            self.satiety -= activity_level

    def make_sound(self):
        print("Мяу")

    def catch_mouse(self):
        if self.energy > 30 and self.satiety < 40:
            print("Зловила та зʼїла мишу")
        elif self.energy > 30 and self.satiety > 40:
            print("Грається з мишаю")
        else:
            print("Не зміг зловити мишу")

class Dog(Pet):
    def __init__(self, name, satiety = 50, energy = 50):
        Pet.__init__(self, name, satiety, energy)

    def play(self, activity_level):
        if self.satiety > 15:
            self.energy -= activity_level //2
            self.satiety -= activity_level // 2

    def make_sound(self):
        print("Гав")

    def fetch_ball(self):
        if self.satiety > 10:
            self.energy -= 5
            print("Зловив мʼяч")