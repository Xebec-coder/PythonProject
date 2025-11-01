import requests

BASE_URL = "http://127.0.0.1:8000/movies"

def get_movie():
    movie_id = input("Введіть ID фільму: ")
    response = requests.get(f"{BASE_URL}/{movie_id}")
    if response.status_code == 200:
        print("🎬 Фільм знайдено:")
        print(response.json())
    else:
        print("Помилка:", response.json()["detail"])

def add_movie():
    try:
        id_ = int(input("ID: "))
        title = input("Назва: ")
        director = input("Режисер: ")
        year = int(input("Рік: "))

        data = {"id": id_, "title": title, "director": director, "year": year}
        response = requests.post(BASE_URL, json=data)

        if response.status_code == 200:
            print("Фільм додано!")
        else:
            print("Помилка:", response.json()["detail"])
    except ValueError:
        print("ID та Рік мають бути числами.")

def delete_movie():
    movie_id = input("Введіть ID фільму для видалення: ")
    response = requests.delete(f"{BASE_URL}/{movie_id}")
    if response.status_code == 200:
        print(response.json()["message"])
    else:
        print("Помилка:", response.json()["detail"])

def main():
    while True:
        print("\nМеню")
        print("1. Отримати фільм за ID")
        print("2. Додати новий фільм")
        print("3. Видалити фільм за ID")
        print("4. Вихід")

        choice = input("Ваш вибір: ")
        if choice == "1":
            get_movie()
        elif choice == "2":
            add_movie()
        elif choice == "3":
            delete_movie()
        elif choice == "4":
            print("Вихід з програми.")
            break
        else:
            print("Невірний вибір!")

if __name__ == "__main__":
    main()
