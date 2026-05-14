# AI Ops Agent for Operational Support Automation

AI-powered operational support agent built with:

- Python
- LangChain
- FastAPI
- Mistral Nemotron (NVIDIA)
- SQLite
- Docker Compose

This project demonstrates how an LLM-powered agent can orchestrate operational workflows using tool-calling, internal APIs, conversational memory, and structured backend architecture.


# Features

- AI Agent orchestration with LangChain
- Dynamic tool calling
- Operational workflow automation
- Internal mock systems integration
- Conversational memory
- Persistent SQLite storage
- Structured logging
- Dockerized architecture
- Recruiter-friendly clean architecture


# Architecture

```text
                    ┌─────────────────┐
                    │     Client      │
                    └────────┬────────┘
                             │
                             ▼
                  ┌────────────────────┐
                  │   Agent Service    │
                  │ FastAPI + LangChain│
                  └────────┬───────────┘
                           │
                   Tool Calling Layer
                           │
         ┌─────────────────┼─────────────────┐
         │                 │                 │
         ▼                 ▼                 ▼
 ┌─────────────┐   ┌─────────────┐   ┌─────────────┐
 │ Orders API  │   │ Tickets API │   │ Incidents   │
 └─────────────┘   └─────────────┘   └─────────────┘

                 ┌──────────────────┐
                 │ SQLite Persistence│
                 └──────────────────┘
```


# System Design

The project contains only 2 services:

## 1. Agent Service

Responsible for:

- LLM orchestration
- Tool selection
- Conversational reasoning
- Memory handling
- Response generation

Tech:

- FastAPI
- LangChain
- Mistral Nemotron
- SQLite


## 2. Mock Internal API

Simulates operational systems:

- Orders system
- Ticket system
- Incident system

Endpoints:

- `GET /orders/{id}`
- `GET /tickets/{id}`
- `POST /tickets/escalate`
- `GET /incidents/today`


# Tech Stack

| Layer | Technology |
|---|---|
| Backend API | FastAPI |
| AI Orchestration | LangChain |
| LLM | Mistral Nemotron |
| Database | SQLite |
| ORM | SQLAlchemy |
| HTTP Client | httpx |
| Logging | structlog |
| Containerization | Docker |
| Dependency Management | uv |


# Project Structure

```text
ai-ops-agent/
│
├── agent-service/
│   ├── app/
│   │   ├── agent/
│   │   ├── api/
│   │   ├── core/
│   │   ├── db/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   │
│   ├── tests/
│   ├── Dockerfile
│   ├── pyproject.toml
│   └── .env
│
├── mock-api/
│   ├── app/
│   │   ├── db/
│   │   ├── routes/
│   │   ├── schemas/
│   │   └── main.py
│   │
│   ├── Dockerfile
│   ├── pyproject.toml
│   └── .env
│
├── shared/
│   └── data/
│
├── docker-compose.yml
├── Makefile
└── README.md
```


# AI Agent Capabilities

The agent can:

- Understand operational requests in natural language
- Dynamically select tools
- Query internal APIs
- Execute operational actions
- Maintain conversational context
- Generate operational responses


# Example Requests

## Order Status

```text
What is the status of order 1001?
```

Example response:

```json
{
  "success": true,
  "answer": "Order 1001 is currently in transit with an estimated arrival time of 15 minutes."
}
```

## Ticket Escalation

```text
Escalate ticket 501 to payments
```


## Operational Incidents

```text
Show today's incidents
```


## Conversational Memory

```text
User:
"What is the status of order 1001?"

User:
"And escalate its related ticket"
```

The agent maintains contextual memory across requests.


# Conversational Memory

The system implements:

## Short-Term Memory

Recent conversation history is injected into the LLM context window.


## Persistent Memory

Conversation history is persisted in SQLite using:

```text
conversation_memory
```

Stored fields:

- session_id
- role
- message
- timestamp


# Structured Logging

The system uses structured JSON logging with `structlog`.

Example:

```json
{
  "event": "tool_called",
  "tool": "get_order_status",
  "order_id": 1001,
  "level": "info"
}
```


# Run Locally

## Requirements

- Docker
- Docker Compose

## Start Services

```bash
make up
```

Or:

```bash
docker compose up --build
```


# API Endpoints

## Agent Service

### Chat Endpoint

```http
POST /chat
```

Example:

```bash
curl -X POST http://localhost:8000/chat \
-H "Content-Type: application/json" \
-d '{
  "session_id": "demo-session",
  "message": "What is the status of order 1001?"
}'
```


## Mock Internal APIs

### Get Order

```http
GET /orders/{id}
```


### Get Ticket

```http
GET /tickets/{id}
```


### Escalate Ticket

```http
POST /tickets/escalate
```


### Get Incidents

```http
GET /incidents/today
```


# Testing

Run tests with:

```bash
make test
```

Or:

```bash
pytest
```


# Development Commands

## Start Containers

```bash
make up
```


## Stop Containers

```bash
make down
```


## View Logs

```bash
make logs
```


## Run Formatter

```bash
make format
```


## Run Linter

```bash
make lint
```