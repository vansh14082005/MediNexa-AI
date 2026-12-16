# MediNexa AI

**Smarter Care. Seamless Experience.**

MediNexa AI is an AI-powered healthcare platform designed to make care simpler, faster and more connected for patients and doctors.

> 🚧 **Status:** Phase 1 complete (project foundation). AI features and healthcare modules are planned for later phases.

---

## Tech Stack

| Layer      | Technology                        |
| ---------- | --------------------------------- |
| Frontend   | React, Vite, Tailwind CSS         |
| Backend    | Python, FastAPI, Uvicorn          |
| Database   | SQLite with SQLAlchemy            |

---

## Project Structure

```
MediNexa-AI/
├── backend/
│   └── app/
│       ├── api/routes/    # API endpoints (health check)
│       ├── core/          # Settings and configuration
│       ├── db/            # Database connection (SQLite)
│       └── main.py        # Backend entry point
├── frontend/
│   └── src/               # React application
├── docs/                  # Project documentation
├── .gitignore
└── README.md
```

---

## Prerequisites

- [Node.js](https://nodejs.org) (LTS version)
- [Python](https://www.python.org) 3.13
- [Git](https://git-scm.com)

---

## Running the Project (Windows PowerShell)

### 1. Start the backend

```powershell
cd backend
py -3.13 -m venv venv
venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

The backend runs at **http://127.0.0.1:8000**

- Health check: http://127.0.0.1:8000/api/health
- Interactive API docs: http://127.0.0.1:8000/docs

### 2. Start the frontend (in a second terminal)

```powershell
cd frontend
npm install
npm run dev
```

The website runs at **http://localhost:5173**

---

## API Endpoints

| Method | Endpoint      | Description                                |
| ------ | ------------- | ------------------------------------------ |
| GET    | `/`           | Welcome message                            |
| GET    | `/api/health` | Backend and database health status         |

---

## Roadmap

- [x] **Phase 1:** Project foundation (frontend, backend, database, health check)
- [ ] **Phase 2:** To be planned

---

© 2026 MediNexa AI. All rights reserved.