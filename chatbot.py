from flask import Flask, render_template_string, request
import requests

app = Flask(__name__)

API_KEY = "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"  # replace with your actual Groq key
BASE_URL = "https://api.groq.com/openai/v1/chat/completions"

# Basic HTML template with chat history
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Morris Chatbot powered by OSM GLOBAL LTD</title>
    <!-- ✅ Bootstrap CSS -->
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css">
    <style>
        body { background-color: #f8f9fa; }
        .chat-box { max-width: 600px; margin: 40px auto; }
        .message { margin: 10px 0; padding: 10px; border-radius: 8px; }
        .user { background-color: #d1e7dd; text-align: right; }
        .assistant { background-color: #fefefe; border: 1px solid #dee2e6; }
    </style>
</head>
<body>
    <div class="chat-box">
        <h2 class="text-center mb-4">Morris Chatbot🦄 powered by OSM GLOBAL LTD</h2>
        <form method="POST" class="d-flex mb-3">
            <input type="text" name="message" class="form-control me-2" placeholder="Type your message..." required>
            <button type="submit" class="btn btn-primary">Send</button>
        </form>
        <div>
            {% for role, content in chat %}
                <div class="message {{ role }}">
                    <strong>{{ role.capitalize() }}:</strong> {{ content }}
                </div>
            {% endfor %}
        </div>
    </div>
</body>
</html>
"""

# Store chat history in memory
chat_history = [{"role": "system", "content": "You are a helpful chatbot."}]

def chat_with_groq():
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "llama-3.3-70b-versatile",  # ✅ correct Groq model
        "messages": chat_history,
        "max_tokens": 200
    }
    response = requests.post(BASE_URL, headers=headers, json=payload)

    try:
        data = response.json()
    except Exception as e:
        return f"Failed to parse response: {e}"

    print("Groq API response:", data)  # debug output

    if "choices" in data:
        return data["choices"][0]["message"]["content"]
    elif "error" in data:
        return f"Groq API error: {data['error']}"
    else:
        return f"Unexpected response: {data}"

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        user_message = request.form["message"]
        chat_history.append({"role": "user", "content": user_message})
        bot_reply = chat_with_groq()
        chat_history.append({"role": "assistant", "content": bot_reply})
    # Display chat without the system message
    display_chat = [(msg["role"], msg["content"]) for msg in chat_history if msg["role"] != "system"]
    return render_template_string(HTML_TEMPLATE, chat=display_chat)

if __name__ == "__main__":
    app.run(debug=True)