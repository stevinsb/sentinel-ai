# ⚡ SentinelAI — AI-Powered Infrastructure Monitoring

> An autonomous AIOps platform that monitors your infrastructure, detects anomalies using machine learning, and uses a local LLM to automatically analyze incidents and suggest fixes — with real-time Telegram alerts.

![Dashboard](https://img.shields.io/badge/Dashboard-React-6366f1?style=flat-square)
![Backend](https://img.shields.io/badge/Backend-FastAPI-009688?style=flat-square)
![AI](https://img.shields.io/badge/AI-Llama_3.2-purple?style=flat-square)
![Database](https://img.shields.io/badge/Database-PostgreSQL-336791?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## What it does

Most monitoring tools show you dashboards and alert you when something breaks. SentinelAI goes further — it **thinks** about what went wrong and tells you how to fix it, automatically.

**Traditional monitoring:**
```
CPU spike detected → Alert sent → Engineer wakes up → Investigates manually → 1-2 hours to fix
```

**SentinelAI:**
```
CPU spike detected → AI analyzes root cause → Suggests 3 fixes → Telegram alert sent → 2 minutes to resolve
```

---

## Features

- **Live system monitoring** — CPU, RAM, disk tracked every 5 seconds using psutil
- **ML anomaly detection** — Isolation Forest algorithm detects unusual patterns automatically
- **AI root cause analysis** — Local Llama 3.2 LLM reasons about every incident like a senior DevOps engineer
- **Automated fix suggestions** — 3 ranked solutions generated per incident
- **Real-time dashboard** — React frontend with live charts and incident management
- **Instant Telegram alerts** — Full AI analysis delivered to your phone within seconds
- **JWT authentication** — Secure login system for the dashboard
- **Incident history** — All incidents stored in PostgreSQL with full AI analysis

---

## Tech stack

| Layer | Technology |
|-------|-----------|
| Frontend | React, Recharts, React Router |
| Backend | FastAPI, SQLAlchemy, Uvicorn |
| Database | PostgreSQL |
| AI / LLM | Ollama + Llama 3.2 (runs locally, free) |
| ML | scikit-learn Isolation Forest |
| Monitoring | psutil |
| Notifications | Telegram Bot API |
| Auth | JWT (python-jose + bcrypt) |

---

## Architecture

```
Your System (CPU/RAM/Disk)
        ↓
  Monitoring Agent (psutil)
        ↓
  FastAPI Backend
    ↙         ↘
PostgreSQL    Anomaly Detector
              (Isolation Forest)
                    ↓
             Incident Created
                    ↓
            AI Pipeline (Ollama)
           ↙              ↘
   Root Cause Agent    Solution Agent
           ↘              ↙
         Notification Agent
          ↙            ↘
  React Dashboard    Telegram Alert
```

---

## Getting started

### Prerequisites

- Python 3.11+
- Node.js 18+
- PostgreSQL 17
- [Ollama](https://ollama.com) with Llama 3.2

### Installation

**1. Clone the repository**
```bash
git clone https://github.com/yourusername/sentinel-ai.git
cd sentinel-ai
```

**2. Set up Python environment**
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
pip install -r requirements.txt
```

**3. Set up environment variables**
```bash
cp .env.example .env
# Edit .env with your database credentials and Telegram bot token
```

**4. Set up the database**
- Install PostgreSQL and create a database named `sentinelai`
- Update `DATABASE_URL` in your `.env` file

**5. Pull the AI model**
```bash
ollama pull llama3.2
```

**6. Install frontend dependencies**
```bash
cd frontend
npm install
```

### Running the project

Open 3 terminals:

**Terminal 1 — Backend**
```bash
cd backend
uvicorn main:app --reload
```

**Terminal 2 — Monitor agent**
```bash
python monitoring_agent/monitor.py
```

**Terminal 3 — Frontend**
```bash
cd frontend
npm run dev
```

Open `http://localhost:5173` and log in.

---

## How the AI works

When the anomaly detector flags unusual metrics, the AI pipeline runs automatically in the background:

1. **Root Cause Agent** — feeds the metrics and recent logs into Llama 3.2 and asks it to reason about the most likely cause
2. **Solution Agent** — takes the root cause analysis and generates 3 concrete fix suggestions with confidence ratings
3. **Notification Agent** — formats the full analysis and sends it to Telegram instantly

All AI runs locally using Ollama — no API keys, no internet required, completely free.

---

## Project structure

```
sentinel-ai/
├── backend/
│   ├── agents/
│   │   ├── root_cause_agent.py    ← LLM root cause analysis
│   │   ├── solution_agent.py      ← Fix suggestion generator
│   │   ├── notification_agent.py  ← Telegram alerts
│   │   └── orchestrator.py        ← Pipeline coordinator
│   ├── routers/
│   │   ├── metrics.py             ← Metrics API endpoints
│   │   └── incidents.py           ← Incidents API endpoints
│   ├── main.py                    ← FastAPI app + auth endpoints
│   ├── models.py                  ← Database models
│   ├── schemas.py                 ← Pydantic schemas
│   ├── database.py                ← DB connection
│   ├── auth.py                    ← JWT authentication
│   └── anomaly_detector.py        ← Isolation Forest detector
├── monitoring_agent/
│   ├── monitor.py                 ← System metrics collector
│   └── app.log                    ← Sample log file
├── frontend/
│   └── src/
│       ├── pages/
│       │   ├── Login.jsx
│       │   ├── Dashboard.jsx
│       │   └── Incidents.jsx
│       └── components/
│           ├── Navbar.jsx
│           └── MetricsChart.jsx
├── .env.example
├── requirements.txt
└── README.md
```

---

## What makes this different

Most monitoring tools are:
- Rule-based (`if cpu > 90% → alert`)
- Dashboard-heavy (you still have to figure out what went wrong)
- Expensive (Datadog starts at $15/host/month)

SentinelAI is:
- **AI-native** — reasoning, not just thresholds
- **Autonomous** — investigates incidents without human intervention
- **Free** — runs entirely on your own machine

This is the direction the industry is moving toward. Companies like Datadog and Dynatrace are building AI features on top of their existing platforms. SentinelAI is built AI-first from the ground up.

---

## Roadmap

- [ ] Auto-healing — automatically restart services when issues are detected
- [ ] Multi-server support — monitor multiple machines from one dashboard
- [ ] Kubernetes integration — monitor pod health and auto-scale
- [ ] PDF incident reports — professional RCA documents
- [ ] Predictive alerts — warn before incidents happen using trend analysis
- [ ] Agent memory — remember past incidents and learn from them

---

## Resume points

> Built an autonomous AIOps platform using Python, FastAPI, and React that monitors infrastructure metrics, detects anomalies using Isolation Forest ML, and uses a local Llama 3.2 LLM to automatically generate root cause analysis and fix suggestions for every detected incident.

> Designed and implemented a multi-agent AI pipeline (root cause agent, solution agent, notification agent) using LangChain and Ollama that processes incidents in the background without blocking the API, delivering full AI analysis to Telegram within 30 seconds of detection.

> Built a JWT-authenticated REST API with FastAPI and PostgreSQL that ingests 5-second system metric snapshots, runs real-time anomaly detection, and serves a React dashboard with live recharts visualization.

---

## Author

**Stevin Santhosh Baby**

Built as a portfolio project demonstrating AI engineering, DevOps, and full-stack development skills.

---

## License

MIT License — free to use, modify and distribute.
