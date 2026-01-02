import os
import json

def get(content: str = "~") -> str:
    return os.path.expanduser(content)

def parent(path: str) -> str:
    return os.path.dirname(path)

def readfile(path: str) -> str:
    with open(path, "r", encoding="UTF-8") as file:
        data = file.read()

    return data

def readjson(path: str) -> str:
    with open(path, "r", encoding="UTF-8") as jofile:
        data = json.load(jofile)

    return data

def writejson(path: str, content = {}) -> str:
    with open(path, "w", encoding="UTF-8") as jofile:
        json.dump(content, jofile, ensure_ascii=False)