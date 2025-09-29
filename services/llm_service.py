from fastapi import FastAPI
from transformers import pipeline

app = FastAPI()
generator = pipeline("text-generation", model="mistralai/Mistral-7B-Instruct-v0.1")

@app.post("/generate")
def generate(data: dict):
    prompt = data.get("prompt", "")
    result = generator(prompt, max_new_tokens=200)
    return {"response": result[0]["generated_text"]}
