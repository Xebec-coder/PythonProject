# Використовуючи бінарні дерева, організуйте роботу
# автопарку, де зберігаються автомобілі, відсортовані за
# маркою
# Клас Car
# Атрибути:
#  brand – модель автомобіля
#  model – марка автомобіля
#  year – рік випуску
# Клас CarPark
# Атрибути:
#  cars – дерево з автомобілями
# Методи:
#  add(car) – добавити автомобіль
#  remove(model) – видалити автомобіль
#  search(model) – пошук автомобіля за маркою, якщо є
# то повертає книгу інакше None
#  __len__() – кількість автомобілів
#  sell_car(client, model) – продати автомобіль клієнту,
# якщо така марка присутня
class Node:
    def __init__(self, car):
        self.car = car
        self.left = None
        self.right = None

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

class CarPark:
    def __init__(self):
        self.root = None

    # Додавання машини у дерево
    def add(self, car):
        if not self.root:
            self.root = Node(car)
        else:
            self._add_recursive(self.root, car)

    def _add_recursive(self, node, car):
        if car.brand < node.car.brand:
            if node.left is None:
                node.left = Node(car)
            else:
                self._add_recursive(node.left, car)
        elif car.brand > node.car.brand:
            if node.right is None:
                node.right = Node(car)
            else:
                self._add_recursive(node.right, car)

    # Видалення машини за model
    def remove(self, model):
        self.root = self._remove_recursive(self.root, model)

    def _remove_recursive(self, node, model):
        if not node:
            return None
        if model < node.car.model:
            node.left = self._remove_recursive(node.left, model)
        elif model > node.car.model:
            node.right = self._remove_recursive(node.right, model)
        else:
            if not node.left:
                return node.right
            elif not node.right:
                return node.left
            temp = self._find_min(node.right)
            node.car = temp.car
            node.right = self._remove_recursive(node.right, temp.car.model)
        return node

    def _find_min(self, node):
        while node.left:
            node = node.left
        return node

    # Пошук машини
    def search(self, model):
        return self._search_recursive(self.root, model)

    def _search_recursive(self, node, model):
        if not node:
            return None
        if node.car.model == model:
            return node.car
        elif model < node.car.model:
            return self._search_recursive(node.left, model)
        else:
            return self._search_recursive(node.right, model)

    # Кількість машин
    def __len__(self):
        return self._count(self.root)

    def _count(self, node):
        if not node:
            return 0
        return 1 + self._count(node.left) + self._count(node.right)

    # Продаж машини
    def sell_car(self, client, model):
        car = self.search(model)
        if car:
            print(f"{car.brand} {car.model} ({car.year}) продано клієнту {client}")
            self.remove(model)
        else:
            print("Такої моделі немає в автопарку.")


car1 = Car("Toyota", "Corolla", 2020)
car2 = Car("Audi", "A4", 2019)
car3 = Car("BMW", "X5", 2021)

park = CarPark()
park.add(car1)
park.add(car2)
park.add(car3)

print("Кількість авто:", len(park))
found = park.search("A4")
print("Знайдено:", found.brand if found else "Немає")

park.sell_car("Іван", "A4")
print("Після продажу:", len(park))
