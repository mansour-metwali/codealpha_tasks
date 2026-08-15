
from flask import Flask, request

app = Flask(__name__)

users = {
    "admin": "admin123",
    "mansour": "123456"
}

@app.route("/")
def home():
    return """
    <h1>CodeAlpha Secure Coding Review</h1>
    <p>Vulnerable Authentication Demo</p>
    <p>Login endpoint: /login?username=...&password=...</p>
    """

@app.route("/login")
def login():
    username = request.args.get("username")
    password = request.args.get("password")

    if username in users and users[username] == password:
        return f"Welcome {username}!"

    return "Invalid username or password", 401


if __name__ == "__main__":
    app.run(debug=True)
