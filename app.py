from flask import Flask, request, jsonify

app = Flask(__name__)

users = []

@app.route("/")
def home():
    return "Сайт работает 🚀"

@app.route("/api/user", methods=["POST"])
def get_user():
    data = request.json
    users.append(data)
    print(data)
    return {"status": "ok"}

@app.route("/users")
def users_page():
    return str(users)

app.run(host="0.0.0.0", port=10000)