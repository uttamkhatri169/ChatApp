# 💬 Real-Time Chat Application

A lightweight, real-time group chat application built with **Flask** and **Socket.IO**. Users can sign up, log in, and instantly exchange messages in a shared chatroom — no database required (in-memory storage).

---

## 🚀 Features

- 🔐 **User Authentication** — Sign up & log in with hashed passwords (via Werkzeug)
- ⚡ **Real-Time Messaging** — Instant message delivery powered by Socket.IO
- 👥 **Active User Tracking** — Tracks who is currently online via WebSocket sessions
- 📜 **Message History** — Last 100 messages are retained in memory for new joiners
- 🧠 **Stateless & Offline** — Fully in-memory; no external database required

---

## 🗂️ Project Structure

```
chat_application/
├── app.py                  # Main Flask + Socket.IO server
├── requirements.txt        # Python dependencies
├── static/
│   ├── style.css           # App styling
│   ├── chat.js             # Client-side Socket.IO logic
│   └── socket.io.js        # Socket.IO client library (local copy)
└── templates/
    ├── login.html          # Login page
    ├── signup.html         # Sign-up page
    └── chat.html           # Main chatroom UI
```

---

## ⚙️ Setup & Installation

### 1. Clone the Repository

```bash
git clone https://github.com/TarunPh25/chat_application.git
cd chat_application
```

### 2. Create a Virtual Environment (Recommended)

```bash
python3 -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

The server will start at **[http://127.0.0.1:5001](http://127.0.0.1:5001)**

---

## 🛠️ Tech Stack

| Layer       | Technology              |
|-------------|-------------------------|
| Backend     | Python, Flask           |
| WebSockets  | Flask-SocketIO          |
| Security    | Werkzeug (password hash)|
| Frontend    | HTML, CSS, JavaScript   |
| Transport   | Socket.IO               |

---

## 📌 Notes

- **In-memory only**: All users and messages are lost when the server restarts. For persistence, integrate a database like SQLite, PostgreSQL, or Redis.
- **No authentication sessions**: After logging in, the browser holds the user state. Refreshing the page will require re-login.
- The server runs on port **5001** by default (configurable in `app.py`).

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
