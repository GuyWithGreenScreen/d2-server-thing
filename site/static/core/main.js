async function APICall(request) {

    const response = await fetch("/api", 
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(request)
        }
    );

    const data = await response.json();
    return data;
}

export async function getFiles() {
    const response = await APICall(
        {
            "request": "getFiles",
            "dat": {}
        }
    );

    return response;
}

export async function getFile(name) {
    const response = await APICall(
        {
            "request": "getFile",
            "dat": {
                "dat": name
            }
        }
    );

    return response;
}

export async function editFile(name, contents) {
    const response = await APICall(
        {
            "request": "editFile",
            "dat": {
                "fileName": name,
                "fileContents": contents
            }
        }
    );

    return response;
}

export async function createFile(name) {
    const response = await APICall(
        {
            "request": "createFile",
            "dat": {
                "dat": name
            }
        }
    );

    return response;
}