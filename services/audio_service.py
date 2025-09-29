from fastapi import FastAPI

app = FastAPI()

@app.post("/transcribe")
def transcribe_endpoint(data: dict):
    return {"transcription": "Transcripción de ejemplo."}
