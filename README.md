# URL Shortener (Phase 1)

A minimal URL shortener service built with FastAPI and PostgreSQL.

This is Phase 1 of a progressively evolving system. The goal is to build the smallest working vertical slice of a distributed URL shortening system.

---

## 🚀 Features (Phase 1)

- Create short URLs from long URLs
- Store URLs in PostgreSQL
- Retrieve original URL using short code
- Deterministic Base62 short code generation

---

## 🧠 Architecture

- FastAPI → SQLAlchemy → PostgreSQL

---

## ▶️ How to Run

1. Start Postgres
- docker compose up -d postgres

2. Run API
- uvicorn app.main:app --reload

---

##  🧪 Example Usage

`curl --json '{"original_url": "https://google.com"}' http://127.0.0.1:8000/shorten/`
