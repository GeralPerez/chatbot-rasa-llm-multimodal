from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
import requests, os

LLM_API = os.getenv("LLM_API", "http://llm_service:8000/generate")
VISION_API = os.getenv("VISION_API", "http://image_service:8001/vision")
AUDIO_API = os.getenv("AUDIO_API", "http://audio_service:8002/transcribe")

class ActionLLMFallback(Action):
    def name(self):
        return "action_llm_fallback"

    def run(self, dispatcher, tracker, domain):
        user_message = tracker.latest_message.get("text")
        try:
            response = requests.post(LLM_API, json={"prompt": user_message})
            llm_reply = response.json().get("response", "Lo siento, no entendí.")
        except:
            llm_reply = "Error al procesar con el modelo LLM."
        dispatcher.utter_message(text=llm_reply)
        return []

class ActionProcessImage(Action):
    def name(self):
        return "action_process_image"

    def run(self, dispatcher, tracker, domain):
        dispatcher.utter_message(text="Procesando tu imagen...")
        try:
            image_url = tracker.latest_message.get("text")
            response = requests.post(VISION_API, json={"image_url": image_url})
            result = response.json().get("description", "No pude analizar la imagen.")
        except:
            result = "Error al procesar la imagen."
        dispatcher.utter_message(text=result)
        return []

class ActionProcessAudio(Action):
    def name(self):
        return "action_process_audio"

    def run(self, dispatcher, tracker, domain):
        dispatcher.utter_message(text="Procesando tu audio...")
        try:
            audio_url = tracker.latest_message.get("text")
            response = requests.post(AUDIO_API, json={"audio_url": audio_url})
            transcript = response.json().get("transcription", "No pude transcribir el audio.")
        except:
            transcript = "Error al procesar el audio."
        dispatcher.utter_message(text=f"Transcripción: {transcript}")
        return []
