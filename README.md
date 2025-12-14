# Sweet Shop Management System 🍬

A full-stack **Sweet Shop Management System** built using **FastAPI (Python)** for the backend and **React (Vite)** for the frontend.  
This project was developed as a technical assessment to demonstrate REST API design, database management, authentication, testing, and frontend integration using a minimal and clean technology stack.

---

## 🚀 Features

### Authentication
- User registration
- User login
- JWT-based authentication
- Protected API endpoints

### Sweet Management
- Add new sweets
- View all available sweets
- Search sweets by name, category, or price range
- Purchase sweets (automatically decreases stock)
- Quantity-aware purchase (disabled when stock is zero)

### Testing
- Automated backend testing using **pytest**
- Authentication and sweets APIs fully tested
- All tests passing successfully

---

## 🛠 Tech Stack

### Backend
- Python 3.12
- FastAPI
- SQLAlchemy
- SQLite
- JWT Authentication (PyJWT)
- pytest

### Frontend
- React (Vite)
- JavaScript
- Fetch API
- Plain CSS

---

## 📁 Project Structure

sweet-shop/
│
├── app/ # FastAPI backend
│ ├── main.py
│ ├── database.py
│ ├── models.py
│ ├── schemas.py
│ ├── auth.py
│ ├── dependencies.py
│ └── routers/
│ ├── auth.py
│ └── sweets.py
│
├── frontend/ # React frontend (Vite)
│
├── tests/ # pytest test cases
│ ├── test_auth.py
│ └── test_sweets.py
│
├── requirements.txt
├── README.md
└── sweetshop.db



---

## ⚙️ Setup Instructions

### Prerequisites
- Python 3.10+
- Node.js 18+
- Git

---

## 🔧 Backend Setup

```bash
cd sweet-shop
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt


Start the backend server:

python -m uvicorn app.main:app --reload

Backend will be available at:

http://127.0.0.1:8000
http://127.0.0.1:8000/docs

🎨 Frontend Setup

Open a new terminal:

cd frontend
npm install
npm run dev


Frontend will be available at:

http://localhost:5173

🔐 Test Login Credentials
Email: testuser@test.com
Password: test123


(You can also create a new user via /api/auth/register.)

🧪 Running Tests
.\venv\Scripts\activate
python -m pytest -v


All tests should pass successfully.

🤖 My AI Usage

AI tools were used responsibly during the development of this project to enhance productivity and debugging efficiency.

Tools Used

ChatGPT

How AI Was Used

Designing project structure and API flow

Generating initial FastAPI boilerplate

Debugging dependency, environment, and integration issues

Assisting with test case creation and refinement

Guiding frontend–backend integration

Reflection

AI significantly improved development speed and problem-solving efficiency. All final architectural decisions, implementations, and fixes were manually reviewed and applied to ensure correctness and originality.

👤 Author

Harshit Aggarwal

