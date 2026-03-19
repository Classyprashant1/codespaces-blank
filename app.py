from flask import Flask, request, jsonify, render_template
from datetime import datetime
import pytz
from data import documents, schemes
import re

app = Flask(__name__)

def get_greeting():
    india = pytz.timezone('Asia/Kolkata')
    hour = datetime.now(india).hour
    if hour < 12:
        return "🌅 Good Morning"
    elif hour < 17:
        return "☀️ Good Afternoon"
    else:
        return "🌙 Good Evening"

def get_schemes_by_age(age):
    eligible = []
    for scheme in schemes:
        if scheme["min_age"] <= age <= scheme["max_age"]:
            eligible.append(scheme)
    return eligible

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_msg = data["message"].lower().strip()
    name = data.get("name", "Citizen").title()
    age = data.get("age")

    greeting = get_greeting()

    # Document matching with keywords
    doc_keywords = {
        "passport": ["passport"],
        "driving license": ["driving", "license", "dl"],
        "voter id": ["voter", "election"],
        "pan card": ["pan", "income tax"],
        "ration card": ["ration", "pds"]
    }
    
    for doc_name, keywords in doc_keywords.items():
        if any(keyword in user_msg for keyword in keywords):
            docs = documents.get(doc_name, [])
            doc_list = "\n".join([f"📄 {doc}" for doc in docs])
            return jsonify({
                "reply": f"{greeting} {name}! 👋\n\n📋 **Required Documents for {doc_name.title()}**\n\n{doc_list}"
            })

    # Scheme recommendation
    if "scheme" in user_msg or "yojana" in user_msg:
        if age and int(age) > 0:
            eligible = get_schemes_by_age(int(age))
            if eligible:
                response = f"{greeting} {name}! 🎯\n\n**Eligible Schemes for you:**\n\n"
                for scheme in eligible:
                    response += f"🏆 **{scheme['name']}**\n"
                    response += f"📄 Documents: {', '.join(scheme['documents'])}\n"
                    response += f"🔗 Apply: {scheme['apply']}\n"
                    response += f"ℹ️ {scheme['desc']}\n\n"
                return jsonify({"reply": response})
            else:
                return jsonify({
                    "reply": f"{greeting} {name}! No schemes found for age {age}. Try updating your age."
                })
        else:
            return jsonify({
                "reply": f"{greeting} {name}! Please enter your age to get scheme recommendations."
            })

    # Default responses
    default_replies = {
        "help": "I can help with:\n• Passport documents\n• Driving License\n• Voter ID\n• PAN Card\n• Ration Card\n• Government Schemes\n\nJust ask me anything! 😊",
        "clear": "Chat cleared! Ask me about documents or schemes.",
        "age": "Please enter your age in the input field above to get personalized scheme recommendations."
    }

    for key, reply in default_replies.items():
        if key in user_msg:
            return jsonify({"reply": f"{greeting} {name}!\n\n{reply}"})

    return jsonify({
        "reply": f"{greeting} {name}! 🇮🇳\n\nI help with government documents & schemes.\n\n💡 **Try asking:**\n• Passport documents\n• Driving license\n• Voter ID\n• Government schemes"
    })

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)