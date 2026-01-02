import os

class NotFCreate:
    def __init__(self) -> None:
        ...

    def file(path: str, content="") -> None:
        if not os.path.exists(path):
            with open(path, "w", encoding="UTF-8") as db:
                db.write(content)

    def dir(path: str) -> None:
        if not os.path.exists(path):
            os.mkdir(path)