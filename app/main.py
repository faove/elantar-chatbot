from flask import Flask, request, jsonify
from google import genai
import os

# Cargar la API Key desde variable de entorno
# El SDK de Google GenAI buscará automáticamente en GOOGLE_API_KEY o GEMINI_API_KEY
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

app = Flask(__name__)

# Inicializar el cliente de Gemini
client = genai.Client(api_key=GEMINI_API_KEY) if GEMINI_API_KEY else None

# Crear la sesión de chat para mantener la conversación
# Usamos un diccionario global simple para la sesión por ahora.
# NOTA: En una aplicación real, usarías una base de datos o memoria cacheada
# para manejar la conversación por usuario (e.g., usando un ID de sesión).
# Aquí, solo mantenemos una única conversación global.
chat_session = client.chats.create(model="gemini-2.5-flash") if client else None

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True)
    if not data or not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON body"}), 400

    user_message = data.get("message")
    if not user_message or not isinstance(user_message, str):
        return jsonify({"error": "Field 'message' is required and must be a string"}), 400

    if not client or not chat_session:
        return jsonify({"error": "GEMINI_API_KEY not configured"}), 401

    try:
        response = chat_session.send_message(user_message)
        return jsonify({"response": response.text})
    except Exception as e:
        return jsonify({"error": "Gemini error", "details": str(e)}), 502

@app.route("/", methods=["GET"])
def home():
    return "🚀 Gemini Chatbot is running!"

if __name__ == "__main__":
    # Asegúrate de que la clave API esté configurada antes de ejecutar
    if not GEMINI_API_KEY:
        print("\nWARNING: GEMINI_API_KEY not found in environment variables.")
        print("Set GEMINI_API_KEY to your Google AI Studio key.")

    app.run(host="0.0.0.0", port=5000)