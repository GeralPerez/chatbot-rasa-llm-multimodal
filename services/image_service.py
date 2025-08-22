from fastapi import FastAPI, UploadFile
from transformers import pipeline

app = FastAPI()
vision = pipeline("image-to-text", model="Salesforce/blip-image-captioning-base")

@app.post("/describe")
async def describe(file: UploadFile):
    path = f"temp_{file.filename}"
    with open(path, "wb") as f:
        f.write(await file.read())
    result = vision(path)
    return {"description": result[0]["generated_text"]}
