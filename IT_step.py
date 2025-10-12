# Завдання 1
# Створіть клас Passenger з атрибутами
#  name – ім’я
#  destination – місце, куди прямує

class Passenger:
    def __init__(self,name, destination):
        self.name=name
        self.destination=destination

# Завдання 2
# Створіть клас Transport з атрибутами
#  speed – швидкість
# Методи
#  move(destination, distance) – рухається до місця
# призначення, виводить інформацію як довго їхали

class Transport:
    def __init__(self, speed):
        self.speed=speed

    def move(self, destination, distance):
        self.destination=destination
        print(f"Їхати до {self.destination} -- {distance} км")
# Завдання 3
# Створіть клас Bus з атрибутами
#  passengers – список пасажирів(об’єкти класу Passenger)
#  capacity – максимальна можлива кількість пасажирів
# Методи
#  board_passenger(passenger) – якщо є місце, додає
# пасажира
#  move(destination, distance) – висаджує всіх пасажирів, які
# хочуть вийти в даному місці(виводить їхню загальну
# кількість) та викликає батьківський метод move()

class Bus(Transport):
    def init(self, passengers: list[Passenger], capacity, speed):
        super().init(speed)
        self.passengers = passengers
        self.capacity = capacity

    def board_passenger(self, passenger):
        if len(self.passengers) < self.capacity:
            self.passengers.append(passenger)
        else:
            print("Більше немає місць!")

    def move(self, destination, distance):
        exiting = [p for p in self.passengers if p.destination == destination]
        self.passengers = [p for p in self.passengers if p.destination != destination]
        print(f"Вийшло {len(exiting)} пасажирів у {destination}.")
        super().move(destination, distance)

