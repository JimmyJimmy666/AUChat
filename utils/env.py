import os

def loadEnviron(path: str) -> None:
    environFiles: list[str] = os.listdir(path)

    for environFile in environFiles:
        environFilePath: str = f"{path}\\{environFile}"
        environFileName = environFile.replace(".env", "")

        with open(environFilePath, "r", encoding="UTF-8") as environ:
            data: str = environ.read()

        lines = data.split("\n")
        for line in lines:
            key, value = line.split("=")

            os.environ[f"{environFileName}-{key}"] = value

def getEnvironValue(name: str, key: str) -> str:
    return os.environ[f"{name}-{key}"]