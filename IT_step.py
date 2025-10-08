# Створіть клас Recipe з атрибутами
#  name – назва страви
#  ingredients – список продуктів
#  text – текст рецепту
#  time – час приготування
# методи:
#  __str__(self) – повертає назву страви
#  __contains__(self, item) – перевіряє чи є інгредієнт в
# рецепті
#  __gt__(self, other) – перевіряє чи є час приготування self
# більшим за other
#  display_info(self) – виводить всю інформацію про рецепт

class Recipe:
    def __init__(self, name, ingredients, text, time):
        self.name = name
        self.ingredients = ingredients
        self.text = text
        self.time = time

    def __str__(self):
        return self.name

    def __contains__(self, item):
        if item in self.ingredients:
            return True

        else:
            return False

    def __gt__(self, other):
        return self.time > other.time

    def display_info(self):
        print(f"Назва: {self.name}\n"
              f"Інгредієнти: {', '.join(self.ingredients)}\n"
              f"Рецепт: {self.text}\n"
              f"Час приготування: {self.time} хв\n")

recipe_1 = Recipe("Салат",
 ["томат", "огірок", "зелень", "олія"],
 "Нарізаємо овочі, додаємо зелень та поливаємо олією",10)
recipe_2 = Recipe("Піца", ["борошно", "вода", "дріжджі", "томат", "сир"],
"Готуємо тісто, додаємо інгредієнти та запікаємо",30)
recipe_3 = Recipe("Суп",
 ["вода", "картопля", "морква", "м'ясо"],
 "Варимо всі інгредієнти до готовності",
 45)

recipes = [recipe_1, recipe_2, recipe_3]

for recipe in recipes:
    if recipe.__contains__("томат"):
        print(recipe.__str__())

min_recipe = min(recipes)
min_recipe.display_info()
