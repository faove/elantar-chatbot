from flask import Flask, request, jsonify
from langchain.chat_models import ChatOpenAI
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain
from openai import RateLimitError, AuthenticationError, APIError
import os

# Cargar la API Key desde variable de entorno
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

app = Flask(__name__)

# Crear el modelo y la memoria
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7, gemini_api_key=GEMINI_API_KEY)
memory = ConversationBufferMemory()
conversation = ConversationChain(llm=llm, memory=memory)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True)
    if not data or not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON body"}), 400

    user_message = data.get("message")
    if not user_message or not isinstance(user_message, str):
        return jsonify({"error": "Field 'message' is required and must be a string"}), 400

    try:
        response = conversation.run(user_message)
        return jsonify({"response": response})
    except RateLimitError as e:
        return jsonify({"error": "OpenAI rate limit exceeded", "details": str(e)}), 429
    except AuthenticationError as e:
        return jsonify({"error": "OpenAI authentication failed. Check GEMINI_API_KEY.", "details": str(e)}), 401
    except APIError as e:
        return jsonify({"error": "OpenAI API error", "details": str(e)}), 502
    except Exception as e:
        return jsonify({"error": "Unexpected server error", "details": str(e)}), 500

@app.route("/", methods=["GET"])
def home():
    return "🚀 LangChain Chatbot is running!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
