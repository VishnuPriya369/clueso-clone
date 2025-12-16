# Clueso.io Clone

A full-stack clone of [Clueso.io](https://clueso.io) built with **Django REST Framework** for the backend and **React.js** for the frontend. This project replicates Clueso's core features including user authentication, dashboard, feedback collection, and AI-powered insights.

---

## 🔹 Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [Folder Structure](#folder-structure)
- [Demo](#demo)
- [Contributing](#contributing)
- [License](#license)

---

## 🔹 Project Overview

Clueso.io is a product feedback and insights platform. This clone implements the following core functionalities:

- User onboarding and authentication (JWT-based)
- Dashboard to view user activity
- Feedback submission and retrieval
- AI-powered summary endpoint (mocked)
- Full integration between frontend and backend

This project demonstrates full-stack development, API integration, and understanding of product workflows.

---

## 🔹 Features

1. **User Authentication**
   - Signup, login, and JWT-based session management
2. **Dashboard**
   - Displays user activity and key metrics
3. **Feedback Collection**
   - Users can submit and retrieve feedback
4. **AI-Powered Insights**
   - Provides a summary of user feedback
5. **API Integration**
   - Frontend communicates with backend using REST APIs

---

## 🔹 Tech Stack

**Frontend:**  
- React.js  
- Axios  
- React Router

**Backend:**  
- Django 5  
- Django REST Framework  
- JWT Authentication

**Database:**  
- SQLite (default, can be changed to PostgreSQL)

---

## 🔹 Installation

### Prerequisites
- Python 3.13+
- Node.js 20+
- Git

### Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv
source venv/Scripts/activate  # Windows
# OR
source venv/bin/activate      # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py makemigrations
python manage.py migrate

# Run server
python manage.py runserver


### Frontend

# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Start React app
npm start


The frontend will run on http://localhost:3000
and backend on http://localhost:8000


