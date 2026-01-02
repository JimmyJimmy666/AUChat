import os

def splitLanguageFile(datapackPath: str) -> None:
    languagespackPath: str = f"{datapackPath}\\languages"
    languageFileNames: list[str] = os.listdir(languagespackPath)

    result: dict[str:dict[str:str]] = {}

    for languageFileName in languageFileNames:
        languageFilePath: str = f"{languagespackPath}\\{languageFileName}"

        with open(languageFilePath, "r", encoding="UTF-8") as languageFile:
            languageFileData: str = languageFile.read()

            lines: list[str] = languageFileData.split("\n")
            name: str = ""
            key, value = "", ""
            for line in lines:
                if not line:
                    continue

                if "&" in line:
                    ANDIndex: int = line.index("&")
                    name: str = line[ANDIndex+1:]
                    result[name] = {}

                    continue
                else:
                    while " ~" in line:
                        line: str = line.replace(" ~", "~")
                    while "~ " in line:
                        line: str = line.replace("~ ", "~")

                    key, value = line.split("~")

                    result[name][key] = value

    return result