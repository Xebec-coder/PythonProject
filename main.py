# Напишіть сервер для збереження даних про фільми.
# Дані знаходяться у файлі films.json
# Напишіть модель на pydentic з такими даними:
# ● id
# ● title
# ● director
# ● year
# Функціонал:
# 1. Отримання даних за ID фільму
# ○ шлях – movies/{movie_id}
# ○ метод – GET
# 2. Додавання нового фільму
# ○ шлях – movies
# ○ метод – POST
# 3. Видалення фільму за ID
# ○ шлях – movies/{movie_id}
# ○ метод – DELETE
# Запустіть сервер
# Напишіть клієнта з таким фуннкціоналом для
# користувача:
# ● отримати дані про фільм
# ● додати новий фільм
# ● видалити фільм
from fastapi import FastAPI
from pydantic import BaseModel
import json
import os


app = FastAPI()
filename = "movies.json"

def load_movies():
    if not os.path.exists(filename):
        with open(filename, "w", encoding="utf-8") as f:
            json.dump([], f)
    with open(filename, "r", encoding="utf-8") as f:
        return json.load(f)


def save_movies(movies):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(movies, f, indent=4, ensure_ascii=False)

class Movie(BaseModel):
    id: int
    title: str
    director: str
    year: int

if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump([], f)

# 1. Отримання даних за ID фільму
@app.get("/movies/{movie_id}")
def read_movie(movie_id: int):
    with open(filename, "r", encoding="utf-8") as f:
        movies = json.load(f)

    for movie in movies:
        if movie["id"] == movie_id:
            return movie

# 2. Додавання нового фільму
@app.post("/movies")
def add_new_movie(new_movie: Movie):
    movies = load_movies()

    with open(filename, 'r', encoding='utf-8') as f:
        data = json.load(f)

    movies.append(new_movie.dict())
    save_movies(movies)
    return {"message": "Фільм додано успішно", "movie": new_movie}

@app.delete("/movies/{movie_id}")
def delete_movie(movie_id: int):
    with open(filename, 'r', encoding='utf-8') as f:
        data = json.load(f)

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    return {"message": f"Фільм з ID {movie_id} видалено"}