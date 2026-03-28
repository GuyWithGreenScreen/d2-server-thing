import os
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi import Request
from fastapi.staticfiles import StaticFiles
from threading import Lock
import subprocess

FILES_DIR: str = "../files/"

error: str = None

def callError(err: str) -> None:
    global error
    error = err

def _err() -> str:
    global error
    err = error
    error = None
    return err


def getFiles() -> list[str]:
    output: list[str] = []
    for item in os.listdir(FILES_DIR):
        if (item[-2:] == "d2"):
            output.append(item)
    return output

def getFile(name: str) -> dict[str, str]:
    if name in os.listdir(FILES_DIR) and len(name)>2 and name[-2:] == "d2":
        return {
                "fileContent": open(FILES_DIR+name, "r", encoding="utf-8").read(),
                "imageLocation": name[:-2]+"svg"
            }
    else:
        callError("getFile: Invalid File Name")
        return None

def editFile(fileName: str, fileContents: str) -> None:
    if fileName in os.listdir(FILES_DIR):
        if len(fileContents) > 0:
            open(FILES_DIR+fileName, "w").write(fileContents)
            subprocess.run(["./../../bin/d2", f"../files/{fileName}"])
        else:
            callError("editFile: File Contents Blank")
    else:
        callError("editFile: File Does Not Exist")
            
def createFile(filename: str) -> None:
    if filename+".d2" not in os.listdir(FILES_DIR):
        open(FILES_DIR+filename+".d2", "x").write("bob->alice : Hi")
        subprocess.run(["./../../bin/d2", f"../files/{filename}.d2"])
    else:
        callError("createFile: File Already Exists")
        

def translateRequest(request: dict) -> dict[str, str, any]:
    
    try:
    
        match request["request"]:
            case "getFiles":
                dat = getFiles()
                
                if error == None:
                    return {
                        "response": "accept",
                        "error": None,
                        "dat": dat
                    }
                else:
                    return {
                        "response": "deny",
                        "error": _err(),
                        "dat": {}
                    }
            
            case "getFile":
                out = getFile(request["dat"]["dat"])
                
                if error == None:
                    return {
                        "response": "accept",
                        "error": None,
                        "dat": out
                    }
                else:
                    return {
                        "response": "deny",
                        "error": _err(),
                        "dat": {}
                    }
            
            case "editFile":
                editFile(request["dat"]["fileName"], request["dat"]["fileContents"])
                
                if error == None:
                    return {
                        "response": "accept",
                        "error": None,
                        "dat": {}
                    }
                else:
                    return {
                        "response": "deny",
                        "error": _err(),
                        "dat": {}
                    }
            
            case "createFile":
                createFile(request["dat"]["dat"])
                
                if error == None:
                    return {
                        "response": "accept",
                        "error": None,
                        "dat": {}
                    }
                else:
                    return {
                        "response": "deny",
                        "error": _err(),
                        "dat": {}
                    } 
                
            case _:
                return {
                        "response": "deny",
                        "error": "Invalid Request",
                        "dat": {}
                    } 
    except Exception as e:
        return {
                    "response": "deny",
                    "error": "Exception: " + str(e),
                    "dat": {}
                } 


templates = Jinja2Templates(directory="../site/templates")
api_lock = Lock()

app = FastAPI()

app.mount("/static", StaticFiles(directory="../site/static"), name="static")

app.mount("/files", StaticFiles(directory="../files"), name="files")

class RequestData(BaseModel):
    request: str
    dat: dict

class ResponseData(BaseModel):
    response:str
    error: str
    dat: dict
    
@app.post("/api")
def api(data: RequestData):
    api_lock.acquire()
    try:
        global error
        error = None
        
        jsonify = {"request": data.request, "dat": data.dat}
                        
        response = translateRequest(jsonify)
                
        return response
    finally:
        api_lock.release()

@app.get("/", response_class=HTMLResponse)
def index_page(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )
