# 🤖 Chatbot Rasa + LLM + Multimodal

Este repositorio incluye:
- Rasa NLU/Core para intents y diálogos estructurados.
- LLM (Mistral) como fallback dinámico.
- Microservicios de visión y audio (FastAPI).
- Docker Compose para levantar todo.

## 🚀 Cómo usar

1. Clonar el repo y entrar en la carpeta
2. Entrenar Rasa:
   ```bash
   cd rasa-bot
   rasa train
   ```
3. Levantar todo con Docker:
   ```bash
   cd docker
   docker-compose up --build
   ```
4. Probar endpoints:
   - Rasa: http://localhost:5005
   - LLM: http://localhost:8000/generate
   - Imágenes: http://localhost:8001/describe
   - Audio: http://localhost:8002/transcribe


Rasa (intents, stories, rules, acciones personalizadas).
Microservicios FastAPI para:
LLM (Mistral)
Audio (Whisper)
Imagen (BLIP Captioning)
Docker Compose para levantar todo en contenedores.



👉 Esto hace que:
Si Rasa entiende → responde con intents normales.
Si Rasa no entiende (nlu_fallback) → llama al microservicio LLM para dar respuesta.


config.yml → configuración del pipeline NLU.
domain.yml → intents, respuestas y acciones.
data/nlu.yml → ejemplos de intents.
data/rules.yml → reglas de interacción.
actions/actions.py → 
acción personalizada que llama a un LLM externo vía API REST


Perfecto 🚀 Entonces vamos a extender el repositorio para que tu bot sea multimodal:
Texto (NLU/LLM): ya está configurado.
Imágenes: se agrega un intent para cuando el usuario suba imágenes, y una acción que envía la imagen a un API de visión por computador (ejemplo Hugging Face o tu propio modelo).
Audio: se agrega intent para audio, y acción que lo manda a un servicio de transcripción (ej. Whisper API).


Feature/full

docker-compose up --build
Deberías obtener un JSON con "status": "ok".

2️⃣ Probar un intent de texto (NLU)
curl -X POST http://localhost:5005/webhooks/rest/webhook \
-H "Content-Type: application/json" \
-d '{"sender": "usuario1", "message": "hola"}'


3️⃣ Probar fallback a LLM
curl -X POST http://localhost:5005/webhooks/rest/webhook \
-H "Content-Type: application/json" \
-d '{"sender": "usuario1", "message": "Explica la teoría de cuerdas"}'

Como es un mensaje que no coincide con intents entrenados,
Rasa llamará a la acción action_llm_fallback que enviará la pregunta al microservicio LLM
(llm_service:8000).
Respuesta esperada (ejemplo):
[{"recipient_id":"usuario1","text":"La teoría de cuerdas es un marco teórico..."}]


4️⃣ Probar envío de imagen (simulado con URL)
curl -X POST http://localhost:5005/webhooks/rest/webhook \
-H "Content-Type: application/json" \
-d '{"sender": "usuario1", "message": "https://example.com/miimagen.jpg"}'


Rasa identificará el intent send_image y ejecutará action_process_image
enviando la URL al servicio de visión (image_service:8001).
Respuesta esperada:
[{"recipient_id":"usuario1","text":"Descripción de ejemplo de la imagen."}]

5️⃣ Probar envío de audio (simulado con URL)
curl -X POST http://localhost:5005/webhooks/rest/webhook \
-H "Content-Type: application/json" \
-d '{"sender": "usuario1", "message": "https://example.com/miaudio.mp3"}'


Rasa identificará el intent send_audio y
ejecutará action_process_audio enviando la URL al servicio de audio 
(audio_service:8002).
Respuesta esperada:
[{"recipient_id":"usuario1","text":"Transcripción: Transcripción de ejemplo."}]