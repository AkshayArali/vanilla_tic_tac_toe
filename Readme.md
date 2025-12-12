# 🕹️ Tic-Tac-Toe Web App (Django + React)

A full-stack Tic-Tac-Toe application built with:

- **Django** (backend API, authentication, SQLite database)  
- **React** (frontend UI + game logic)  
- **Docker** (optional containerized environment)

Users can register, log in, play Tic-Tac-Toe, and track **wins** and **losses** through their profile.

---

## ✨ Features

### 🎮 Game
- Classic Tic-Tac-Toe (player = X).
- Game results (win/loss/draw) saved to backend.

### 🔐 Authentication
- User registration  
- Login / logout using Django session auth  
- Session cookies handled via `credentials: "include"`

### 👤 Profiles
- Displays username  
- Shows wins & losses  
- Updates automatically after each finished game

### ⚙️ Backend API Endpoints

| Method | Endpoint            | Description |
|--------|----------------------|-------------|
| POST   | `/api/register/`    | Register a new user |
| POST   | `/api/login/`       | Log in user |
| POST   | `/api/logout/`      | Log out user |
| GET    | `/api/profile/`     | Returns user profile w/ wins & losses |
| POST   | `/api/game-result/` | Submit game outcome |

---

## 📁 Project Structure
tic-tac-toe_react_django/
│
├── backend/
│   ├── config/
│   ├── game/
│   ├── manage.py
│   └── requirements.txt
│
├── frontend/
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── Dockerfile
│
├── docker-compose.yml
└── README.md

---

# 🚀 Running Without Docker

## 1. Backend (Django)

```bash
cd backend
python3 -m venv venv
source venv/bin/activate     # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

