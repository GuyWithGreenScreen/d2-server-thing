# REQUESTS

## Get Files

> Request

```
{
    "request": "getFiles",
    "dat": {}
}
```

> Response

```
{
    "response": "accept" / "deny",
    "error": null / "X",
    "dat": [
        "file1.d2",
        "file2.d2",
        ...
    ]
}
```

## Get File

> Request

```
{
    "request": "getFile",
    "dat": {
        "dat": "name.d2"
        }
}
```

> Response

```
{
    "response": "accept" / "deny",
    "error": null / "X",
    "dat": {
        "fileContent": "<file_content>",
        "imageLocation": "x.svg" 
    }
}
```

## Edit File

> Request

```
{
    "request": "editFile",
    "dat": {
        "fileName": "name.d2",
        "fileContents": "<new_contents>"
    }
}
```

> Response

```
{
    "response": "accept" / "deny",
    "error": null / "X",
    "dat": {}
}
```

## Create File

> Request

```
{
    "request": "createFile",
    "dat": {
        "dat": "fileName"
        }
}
```

> Response

```
{
    "response": "accept" / "deny",
    "error": null / "X",
    "dat": {}
}
```