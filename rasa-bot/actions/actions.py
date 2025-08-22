from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
import requests

class ActionLLMResponse(Action):
    def name(self):
        return "action_llm_response"

    def run(self, dispatcher, tracker, domain):
        user_message = tracker.latest_message.get("text")
        response = requests.post(
            "http://llm_service:8000/generate",
            json={"prompt": user_message}
        ).json()
        dispatcher.utter_message(text=response["answer"])
        return []
