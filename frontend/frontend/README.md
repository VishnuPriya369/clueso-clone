# Clueso Clone – Authentication System

A full-stack authentication system built using **Django REST Framework (JWT)** and **React (Vite)**.

## 🚀 Features
- User login with JWT authentication
- Access & refresh token generation
- Token stored in localStorage
- Protected dashboard route
- Logout functionality
- Secure API access using Bearer tokens

## 🛠 Tech Stack
**Backend**
- Django
- Django REST Framework
- Simple JWT

**Frontend**
- React (Vite)
- Axios
- React Router

## ⚙️ Setup Instructions

### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver


### Frontend
cd frontend
npm install
npm run dev

Backend runs at: http://127.0.0.1:8000
Frontend runs at: http://localhost:5173


🔐 Authentication Flow
User logs in from frontend

Backend returns access & refresh tokens

Access token is stored in localStorage

Protected routes check token presence

Logout clears token and redirects to login


📌 Conclusion

This project demonstrates secure frontend–backend authentication using JWT and protected routes, similar to real-world SaaS application.