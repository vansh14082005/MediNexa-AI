# MediNexa AI: Project Overview

**Tagline:** Smarter Care. Seamless Experience.

## Purpose

MediNexa AI is an AI-powered healthcare platform that aims to make care simpler, faster and more connected for patients and doctors.

## Architecture

```
Browser (React + Tailwind CSS)
        |
        |  HTTP requests (JSON)
        v
FastAPI backend (Python)
        |
        |  SQLAlchemy
        v
SQLite database (medinexa.db)
```

- **Frontend:** the user interface, built with React, Vite and Tailwind CSS.
- **Backend:** the business logic and API, built with Python and FastAPI.
- **Database:** SQLite, accessed through SQLAlchemy. It is a single file, so it needs no extra setup.

## Design Decisions

- **Separated frontend and backend:** each can be developed, tested and deployed independently.
- **Layered backend structure:** `api/` (endpoints), `core/` (settings) and `db/` (database) keep the code organised as the project grows.
- **Central configuration:** app name, version and database location live in one file (`core/config.py`).
- **Health-check endpoint:** `/api/health` reports whether the backend and database are running.

## Current Status (Phase 1)

- [x] Project folder structure
- [x] React + Vite + Tailwind CSS frontend with branded homepage
- [x] FastAPI backend with health-check API
- [x] SQLite database foundation
- [x] `.gitignore`, `README.md` and documentation

## Planned Work

To be defined in later phases.