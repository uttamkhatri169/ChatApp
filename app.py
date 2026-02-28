from flask import Flask, render_template, request, redirect, url_for
from flask_socketio import SocketIO, emit
from werkzeug.security import generate_password_hash, check_password_hash
from collections import deque
from datetime import datetime
import uuid
import os

app = Flask(__name__)
socketio = SocketIO(app, async_mode="threading")

PORT = 5001

# In-Memory Storage
users = {}  # username -> user_data
messages = deque(maxlen=100) # List of message objects

@app.route("/")
def home():
    return redirect("/login")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"].lower()
        if username in users:
            return render_template("signup.html", error="Username already exists")
        
        users[username] = {
            "user_id": str(uuid.uuid4()),
            "username": username,
            "display_name": request.form["display_name"],
            "password_hash": generate_password_hash(request.form["password"])
        }
        return redirect("/login")

    return render_template("signup.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"].lower()
        user = users.get(username)

        if user and check_password_hash(user["password_hash"], request.form["password"]):
            return render_template(
                "chat.html",
                user_id=user["user_id"],
                display_name=user["display_name"],
                messages=list(messages)
            )

        return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")

# ───────── SOCKET.IO ─────────

active_users = {}   # sid -> user

@socketio.on("connect")
def on_connect():
    print("🔌 Connected:", request.sid)

@socketio.on("register_user")
def register_user(data):
    active_users[request.sid] = {
        "user_id": data["user_id"],
        "display_name": data["display_name"]
    }
    print("👤 Registered:", data["display_name"])

@socketio.on("disconnect")
def on_disconnect():
    user = active_users.pop(request.sid, None)
    if user:
        print("❌ Disconnected:", user["display_name"])

@socketio.on("send_message")
def send_message(data):
    user = active_users.get(request.sid)
    if not user:
        return

    msg = {
        "sender_id": user["user_id"],
        "sender_name": user["display_name"],
        "content": data["content"],
        "created_at": datetime.utcnow().isoformat()
    }

    messages.append(msg)
    emit("new_message", msg, broadcast=True)

# ───────── RUN ─────────

if __name__ == "__main__":
    print(f"🚀 Server running on http://127.0.0.1:{PORT} (Offline Mode)")
    socketio.run(app, host="0.0.0.0", port=PORT, allow_unsafe_werkzeug=True)
