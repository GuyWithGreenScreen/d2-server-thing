import os

FILES_DIR: str = "../files/"

error: str = None

def getFiles() -> list[str]:
    return os.listdir(FILES_DIR)

def getFile(name: str) -> dict[str, str]:
    if name in os.listdir(FILES_DIR) and len(name)>2 and name[-2:] == "d2":
        return {
                "fileContent": open(FILES_DIR+name, "r", encoding="utf-8").read(),
                "imageLocation": name[:-2]+"svg"
            }

def editFile(fileName: str, fileContents: str) -> None:
    if fileName in os.listdir(FILES_DIR):
        if len(fileContents) > 0:
            open(FILES_DIR+fileName, "w").write(fileContents)
            
