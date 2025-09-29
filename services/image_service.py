from fastapi import FastAPI

app = FastAPI()

@app.post("/vision")
def vision_endpoint(data: dict):
    return {"description": "Descripción de ejemplo de la imagen."}
