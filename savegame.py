import os
import time
from utils import path, load_file, write_json


def check():
    chemin = path("savegame.json")
    if not os.path.exists(chemin):
        return False
    data = load_file("savegame.json")
    if "detective" not in data or "context" not in data or "truth" not in data:
        return False
    if data["detective"] == {} or data["context"] == {} or data["truth"] == {}:
        return False
    return True


def load():
    data = load_file("savegame.json")
    return (data["detective"], data["context"], data["truth"])


def save(detective, context, truth):
    data = {
        "detective": detective,
        "context": context,
        "truth": truth,
        "saved_at": time.strftime("%d/%m/%Y %H:%M:%S")
    }
    write_json(data, "savegame.json")


def erase():
    vide = {
        "detective": {},
        "context": {},
        "truth": {},
        "saved_at": ""
    }
    write_json(vide, "savegame.json")


