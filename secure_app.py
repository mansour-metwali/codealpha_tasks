
from flask import Flask, request
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Passwords are stored as secure hashes, not plaintext.
users = {
    "admin": generate_password_hash("admin123"),
    "mansour": generate_password_hash("123456")
}

@app.route("/")
def home():
    return """
    <h1>CodeAlpha Secure Coding Review</h1>
    <p>Secure Authentication Demo</p>
    <p>Use the login form with a POST request.</p>
    """

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")

    if username in users and check_password_hash(users[username], password):
        return f"Welcome {username}!"

    return "Invalid username or password", 401


if __name__ == "__main__":
    app.run(debug=False)
