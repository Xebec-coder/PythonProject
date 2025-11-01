# Програма складається з трьох потоків. Перший
# просить в користувача вводити числа, поки не введено
# порожній рядок, та зберігає числа в список.
# Інші два потоки чекають поки перший завершить
# роботу, і вже потім запускаються. Один рахує суму чисел в
# списку, інший рахує середнє арифметичне.
# Список чисел, сума та середнє виводяться на екран
import threading

nums = []
results = {}
def create_nums():
    global nums

    while True:
        user_input = input("Enter a number: ")
        if user_input.isdigit():
            nums.append(int(user_input))
        elif user_input == "":
            break
        else:
            print("Invalid input")

    print(f"Number of numbers:{nums}")

def sum_nums():
    total = sum(nums)
    results["sum"] = total

def average_nums():
    avg = sum(nums) / len(nums)
    results["avg"] = avg


# Потоки
thread_1 = threading.Thread(target=create_nums)
thread_2 = threading.Thread(target=sum_nums)
thread_3 = threading.Thread(target=average_nums)

#перший поток й очікування його завершення
thread_1.start()
thread_1.join()

#запуск інших потоків
thread_2.start()
thread_3.start()

print(f"Введені числа: {nums}")
print(f"Сума чисел: {results.get('sum')}")
print(f"Середнє арифметичне: {results.get('avg')}")
