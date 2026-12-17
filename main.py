from typing import Optional
from fastapi import FastAPI
import os.path

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/health-check")
def health_check():

    if os.path.isfile('manifest.txt'):
        f = open("manifest.txt", "r")

        props = {}
        for line in f.readlines():
            if "=" in line:
                name, value = line.split('=', 1)
                props[name] = value.strip('\n')

        f.close()

        build_number = props.get("BUILDNUMBER", "not found")
        artifact_prefix = props.get("artifactPrefix", "")
        version = f"{artifact_prefix}.{build_number}" if artifact_prefix else build_number

        return {"version": version}
    else:
        print ("manifest.txt does not exist")
        return {"version": "manifest.txt not found"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: Optional[str] = None):
    return {"item_id": item_id, "q": q}
