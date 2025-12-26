# 🚀 LangGraph Full-Stack Agentic Workflow

A **step-by-step implementation of Agentic AI workflows** using **LangGraph**, integrated into a **FastAPI backend** and a **React + Vite + Tailwind frontend**.

This project demonstrates how **stateless agents**, **explicit control flow**, and **deterministic orchestration** can be built and scaled from scratch.

---

## 🧠 What This Project Shows

✅ How to design **stateless agents**  
✅ How to orchestrate agents using **LangGraph**  
✅ How to model **loops, validation, and termination**  
✅ How to integrate LangGraph into a **production FastAPI backend**  
✅ How to connect a **React frontend** to a LangGraph-powered API  
✅ How to persist results using **SQLite**

This is **not just a demo** — it is a **clean architectural reference**.

---

## 🏗️ Project Structure

project-root/
├── step0_test_agent.py
├── step1_agents.py
├── step2_sequential_graph.py
├── step3_compound_interest_graph.py
│
├── backend/
│ ├── main.py
│ ├── graph.py
│ ├── database.py
│ ├── models.py
│ └── requirements.txt
│
├── frontend/
│ └── (React + Vite + Tailwind CSS)
│
├── .gitignore
└── README.md

yaml
Copy code

---

## 🪜 Step-by-Step Breakdown

### 🔹 Step 0 — Test Agent
📄 `step0_test_agent.py`

- Verifies LangGraph setup
- Validates input structure
- Demonstrates basic stateless agent behavior

---

### 🔹 Step 1 — Agent Definitions
📄 `step1_agents.py`

Defines **stateless agents**, each with a single responsibility:

- **Percentage Agent** – computes interest
- **Arithmetic Agent** – updates balance & year
- **Audit Agent** – validates state and controls execution

Each agent:
- Has **no internal memory**
- Operates only on explicit state
- Returns updated state or routing decisions

---

### 🔹 Step 2 — Sequential LangGraph
📄 `step2_sequential_graph.py`

- Builds a **sequential workflow**
- Connects agents using LangGraph nodes & edges
- Demonstrates explicit orchestration

---

### 🔹 Step 3 — Looping Compound Interest Graph
📄 `step3_compound_interest_graph.py`

- Adds **conditional edges**
- Implements looping until termination condition
- Demonstrates why LangGraph is superior to manual loops

---

## ⚙️ Backend (FastAPI)

📁 `backend/`

- Production-ready FastAPI backend
- Integrates LangGraph workflow
- Persists results using SQLite
- Exposes REST APIs

### API Endpoints

| Method | Endpoint | Description |
|------|--------|------------|
| POST | `/calculate` | Run LangGraph workflow |
| GET  | `/history`   | Fetch stored results |

---

## 🎨 Frontend (React + Vite + Tailwind)

📁 `frontend/`

- Clean UI for user input
- Displays yearly calculation logs
- Shows persisted calculation history
- Communicates with FastAPI backend

---

## 🚀 How to Run Locally

### 1️⃣ Backend Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate   # Windows
pip install -r requirements.txt
uvicorn main:app --reload
Backend runs at:

cpp
Copy code
http://127.0.0.1:8000
Swagger UI:

arduino
Copy code
http://127.0.0.1:8000/docs
2️⃣ Frontend Setup
bash
Copy code
cd frontend
npm install
npm run dev
Frontend runs at:

arduino
Copy code
http://localhost:5173
🧩 Why LangGraph (Instead of LangChain)?
LangChain focuses on LLM composition

LangGraph focuses on control flow & orchestration

This project required:

Explicit state transitions

Loops & termination conditions

Validation gates

Deterministic execution

👉 LangGraph was the correct architectural choice

🧠 Key Concepts Demonstrated
Stateless agents

Shared explicit state

Conditional routing

Deterministic workflows

Separation of concerns

Production integration

📌 Notes for Evaluators / Interviewers
Step files show incremental problem solving

Backend shows production integration

Frontend shows end-to-end usability

No hidden logic or magic abstractions

This repository is designed to be easy to evaluate and easy to explain.

🙌 Author
Triparno Chakrabarty
