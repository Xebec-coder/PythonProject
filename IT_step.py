import json
import pickle

bands = {}

def add_band(name):
    if name in bands:
        print("Такий гурт уже є!")
    else:
        bands[name] = []
        print(f"Гурт '{name}' додано!")


def add_album(band_name, album_name):
    if band_name not in bands:
        print("Такого гурту немає!")
    else:
        bands[band_name].append(album_name)
        print(f"Альбом '{album_name}' додано до гурту '{band_name}'.")


def save_json(filename):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(bands, f, ensure_ascii=False, indent=4)
    print("Дані збережено у JSON!")


def load_json(filename):
    global bands
    with open(filename, "r", encoding="utf-8") as f:
        bands = json.load(f)
    print("Дані завантажено з JSON!")


def save_pickle(filename):
    with open(filename, "wb") as f:
        pickle.dump(bands, f)
    print("Дані збережено через pickle!")


def load_pickle(filename):
    global bands
    with open(filename, "rb") as f:
        bands = pickle.load(f)
    print("Дані завантажено через pickle!")


add_band("Coldplay")
add_album("Coldplay", "Parachutes")
add_album("Coldplay", "Ghost Stories")
add_band("Imagine Dragons")
add_album("Imagine Dragons", "Evolve")
save_json("bands.json")
save_pickle("bands.pkl")
load_json("bands.json")
print("Після завантаження з JSON:", bands)


