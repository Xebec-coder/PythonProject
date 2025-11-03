#1
# Напишіть програму, яка приймає два цілих числа від
# користувача і виводить суму діапазону чисел між ними.
#
# user_number_1 = int(input("Enter a first number: "))
# user_number_2 = int(input("Enter a second number: "))
#
# total = 0
#
# if user_number_1 < user_number_2:
#     for num in range(user_number_1, user_number_2 + 1):
#         total += num
#
# else:
#     for num in range(user_number_2, user_number_1 + 1):
#         total += num
#
# print(total)

# 2. Напишіть програму, для знаходження суми всіх парних
# чисел від 1 до 100.
# total = 0
# for num in range(1, 101):
#     if num % 2 == 0:
#         print(num)
#         total += num
#
# print(total)

# 3. Напишіть програму, яка приймає рядок від користувача і
# виводить кожну літеру рядка на окремому рядку.
#
# user_str = input("Enter a word: ")
#
# for sym in user_str:
#     print(sym)

# 4. Напишіть програму, яка створює список цілих чисел та
# виводить новий список, який містить лише парні числа з
# вихідного списку.

# nums_1 = [1, 2, 3, 4, 5]
# nums_2 = []
#
# for num in nums_1:
#     if num % 2 == 0:
#         nums_2.append(num)
#
# print(nums_2)

# 5. Напишіть функцію, яка приймає список рядків від
# користувача і повертає новий список, що містить лише
# рядки, що починаються з великої літери.

# def only_big_star_words(words):
#     new_words = []
#     for word in words:
#         if word[0].isupper():
#             new_words.append(word)
#
#     return new_words
#
#
# words = ["apple", "Banana", "cherry", "Dog", "elephant", "Fox", "grape", "House"]
#
# new_words = only_big_star_words(words)
#
# print(new_words)

# 6. Напишіть функцію, яка приймає список рядків від
# користувача і повертає новий список, що містить лише
# рядки, які містять слово "Python".
#
# def words_with_python(words):
#     py_words = []
#     for word in words:
#         if 'Python' in word:
#             py_words.append(word)
#
#     return py_words
#
#
# words = [
#     "ILovePython",
#     "JavaScript",
#     "Pythonista",
#     "Rust",
#     "LearnPython",
#     "GoLang",
#     "BestPythonCourse",
#     "HTML",
#     "CSS"]
#
# new_words = words_with_python(words)
#
# print(new_words)

#Частина 2

# Симулятор роботи сайту
# WebSite: Основний клас, який представляє вебсайт.
# Атрибути: назва сайту, URL, список сторінок.
# Методи: додавання/видалення сторінок, відображення
# інформації про сайт.
# WebPage: Клас, який представляє окрему сторінку на сайті.
# Атрибути: заголовок сторінки, вміст, дата публікації.
# Методи: відображення деталей сторінки.

class WebSite:
    def __init__(self, name, url, webpages):
        self.name = name
        self.url = url
        self.webpages = webpages

    def delete_webpage(self, webpage):
        if isinstance(webpage, WebPage):
            if webpage in self.webpages:
                self.webpages.remove(webpage)
                print(f"Сторінка {webpage} була видалена")
            else:
                print("Такої сторінки не існує")


    def add_webpage(self, webpage):
        if isinstance(webpage, WebPage):
            if webpage not in self.webpages:
                self.webpages.append(webpage)
                print(f"Сторінка {webpage} було додано до сайту")
        else:
            print("Помилка: додати можна лише об’єкт WebPage.")

    def info(self):
        print(f"Назва сайту:"
              f"\n{self.name}")
        print()
        print(f"Url:{self.url}")
        print()
        print(f"Має такі сторінки, як: ")
        for webpage in self.webpages:
            print()
            webpage.info()

class WebPage:
    def __init__(self, name, content, date):
        self.name = name
        self.content = content
        self.date = date

    def info(self):
        print(f"Заголовок сторінки:"
              f"\n{self.name}")
        print(f"Вміст сторінки:"
              f"\n{self.content}")
        print(f"Дата створення сторінки:"
              f"\n{self.date}")


page1 = WebPage("Home", "Welcome to our homepage!", "2025-11-01")
page2 = WebPage("About", "We are a worship school based in Odesa.", "2025-10-25")
page3 = WebPage("Courses", "Learn guitar, drums, keys, and bass for worship.", "2025-10-30")
page4 = WebPage("Contact", "Email us at info@worshipschool.ua", "2025-10-28")

webpages = [page1, page2, page3, page4]

website = WebSite("Emiksite", "www.emiksite.com", webpages)
website.delete_webpage(page1)
website.info()