# Dynamic Sandbox Builder

**An interactive full-stack simulation playground** that lets users define dynamic systems, adjust parameters in real-time, and visualize evolving outcomes through custom-built visual elements.  

Built for the **Nuel AI – Lead AI Engineer** technical assignment.

---

## Demo Overview

**Concept:**  
Users can create and save “sandbox” simulations where parameters like *influence rate*, *decay rate*, and *connectivity* interact dynamically.  

The system combines:
- **FastAPI backend** for persistence and data handling  
- **Next.js 14 + TypeScript** frontend for visualization  
- **Custom Canvas engine** for real-time animation + analytics  
- **SQLite + SQLAlchemy** for simple, local persistence  

---

## Architecture

dynamic-sandbox/
├── backend/
│ ├── main.py # FastAPI entrypoint
│ ├── database.py # SQLAlchemy setup
│ ├── models.py # Scenario ORM model
│ ├── schemas.py # Pydantic schema
│ └── routes/
│ └── scenarios.py # Scenario CRUD endpoints
│
├── frontend/
│ ├── src/
│ │ ├── app/
│ │ │ ├── page.tsx # Dashboard view
│ │ │ └── simulate/
│ │ │ └── [id]/
│ │ │ ├── page.tsx # Server wrapper
│ │ │ └── SimulationClient.tsx # Visualization logic
│ │ └── lib/api.ts # API utilities
│ ├── public/
│ └── tailwind.config.ts
└── README.md


---

## ⚙️ Tech Stack

| Layer | Technology | Purpose |
|-------|-------------|----------|
| Backend | **FastAPI** | REST API & persistence |
| Database | **SQLite + SQLAlchemy** | Lightweight local DB |
| Frontend | **Next.js 14 (App Router)** | Reactive UI |
| Styling | **TailwindCSS** | Responsive design |
| Visualization | **HTML5 Canvas API** | Custom chart & animation |
| Runtime | **Python 3.13 + pnpm** | Monorepo setup |

---

## Features

### 1. Parameterized Simulation
Each scenario defines:
- `influence_rate` → controls how strongly nodes affect neighbors  
- `decay_rate` → determines how quickly influence fades  
- `connectivity` → sets graph density  

### 2. Scenario Management
Create, list, and reload saved simulations via FastAPI API.

### 3. Real-time Visualization
A **Canvas-based network simulation**:
- Nodes = agents  
- Edges = connections  
- Color = intensity of influence  

### 4. Dynamic Analytics
A second Canvas draws a **line chart** of average influence over time, including live stats:
- Average  
- Minimum  
- Maximum  

### 5. Reactive Controls
Sliders instantly update running simulation parameters — no restart needed.

---

## Setup Guide

### Backend

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn backend.main:app --reload --port 5000
```

### Frontend
```bash
cd frontend
pnpm install
pnpm dev
```

Ensure your .env.local has:

NEXT_PUBLIC_API_URL=http://127.0.0.1:5000
