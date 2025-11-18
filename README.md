# Task Management System – FastAPI Project

This project is a Task Management System built using **FastAPI**, **PostgreSQL**, **SQLAlchemy**, and **Alembic**.  
It includes complete CRUD operations, database migrations, health check API, and production-level architecture design.

---

## 🚀 Features

### **1. API Endpoints**
| Endpoint | Method | Description |
|---------|--------|-------------|
| `/tasks/` | POST | Create a new task |
| `/tasks/` | GET | Get all tasks with pagination |
| `/tasks/{task_id}` | PUT | Update task title/status |
| `/tasks/{task_id}` | DELETE | Delete a task |
| `/health` | GET | Health-check for DB connectivity |

---

## 🗂️ **Database Schema (PostgreSQL)**

**Table: tasks**

| Column | Type | Constraints |
|--------|------|-------------|
| id | UUID | Primary Key |
| title | String | Required |
| description | Text | Optional |
| status | Enum | pending / in-progress / completed |
| created_at | Timestamp | Default: NOW() |
| updated_at | Timestamp | Auto-update on modify |

---

## 🛠️ Tech Stack

- FastAPI  
- Python 3.10+  
- PostgreSQL  
- SQLAlchemy ORM  
- Alembic (Migrations)  
- Uvicorn (Server)

---

## 📦 Setup Instructions

### **1. Clone the Repository**
```bash
git clone <your-repo-url>
cd task_manager_fastapi

url-http://127.0.0.1:8000/docs#/
http://127.0.0.1:8000/docs#/default/list_tasks__get
http://127.0.0.1:8000/docs#/default/list_tasks__get
