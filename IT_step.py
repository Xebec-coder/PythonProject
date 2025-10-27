# Створіть дочірні класи від Zone та перевизначте метод
# serve_passenger() щоб він повертав пару: пасажир та True/False
# в залежності від успішності перевірки.
# Перевірки:
#  реєстрація – наявність білету(у багажі)
#  безпека – відсутність небезпечних предметів у багажі:
# ніж, зброя, вибухівка
#  посадка – перевірка не потрібна
# Для цього скористайтесь класом Passenger
# Атрибути:
#  name – ім’я
#  priority – пріоритет
#  baggage – список з предметами в багажі

class Passenger:
    def __init__(self, name, priority, baggage=None):
        if baggage is None:
            baggage = []
        self.name = name
        self.priority = priority
        self.baggage = baggage

class Zone:
    def __init__(self, name):
        self.name = name
        self.passengers = []

    def add(self, passenger):
        self.passengers.append(passenger)
        self.passengers.sort(key=lambda p: p.priority)

    def serve_passenger(self):
        if not self.passengers:
            return None
        return self.passengers.pop(0)

class Registration(Zone):
    def serve_passenger(self):
        passenger = super().serve_passenger()
        if passenger:
            has_ticket = "ticket" in passenger.baggage
            return passenger, has_ticket
        return None, False

class Security(Zone):
    def serve_passenger(self):
        passenger = super().serve_passenger()
        if passenger:
            dangerous = {"knife", "gun", "explosives"}
            has_danger = any(item in dangerous for item in passenger.baggage)
            return passenger, not has_danger
        return None, False

class Boarding(Zone):
    def serve_passenger(self):
        passenger = super().serve_passenger()
        if passenger:
            return passenger, True
        return None, False

class Airport:
    def __init__(self):
        self.registration = Registration("Реєстрація")
        self.security = Security("Безпека")
        self.boarding = Boarding("Посадка")
        self.successful = 0
        self.failed = 0

    def add(self, passenger):
        self.registration.add(passenger)

    def serve_registration(self):
        passenger, ok = self.registration.serve_passenger()
        if passenger:
            print(f"{passenger.name} проходить реєстрацію → {'True' if ok else 'False'}")
            if ok:
                self.security.add(passenger)
            else:
                self.failed += 1

    def serve_security_control(self):
        passenger, ok = self.security.serve_passenger()
        if passenger:
            print(f"{passenger.name} проходить безпеку → {'True' if ok else 'False'}")
            if ok:
                self.boarding.add(passenger)
            else:
                self.failed += 1

    def serve_boarding(self):
        passenger, ok = self.boarding.serve_passenger()
        if passenger:
            print(f"{passenger.name} проходить посадку")
            self.successful += 1

    def show_statistics(self):
        print(f"\n Пройшли всі етапи: {self.successful}")
        print(f" Не пройшли: {self.failed}")


# Використання
passenger1 = Passenger("Alice", 2, ["ticket", "phone"])
passenger2 = Passenger("Bob", 1, ["ticket", "knife"])
passenger3 = Passenger("Charlie", 3, ["ticket"])
passenger4 = Passenger("David", 4, ["ticket", "laptop"])
passenger5 = Passenger("Eva", 2, ["bottle", "knife"])
passenger6 = Passenger("Frank", 3, ["book"])
passenger7 = Passenger("Grace", 1, ["ticket", "explosives"])
passenger8 = Passenger("Hannah", 5, ["phone", "tablet"])
passenger9 = Passenger("Ivy", 2, ["ticket", "earphones"])
passenger10 = Passenger("Jack", 1, ["ticket", "gun"])

# Створюємо аеропорт
airport = Airport()

# Додаємо пасажирів до реєстрації
airport.add(passenger1)
airport.add(passenger2)
airport.add(passenger3)
airport.add(passenger4)
airport.add(passenger5)
airport.add(passenger6)
airport.add(passenger7)
airport.add(passenger8)
airport.add(passenger9)
airport.add(passenger10)

# Проходимо етапи для кожного пасажира
for _ in range(10):
    airport.serve_registration()
    airport.serve_security_control()
    airport.serve_boarding()

# Показуємо статистику
airport.show_statistics()
