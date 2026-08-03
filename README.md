# AI System Design – Project 1: AI Chat Service

A production-inspired AI Chat Service built to learn **AI System Design** from first principles.

This project is **not** a feature-complete chatbot. Instead, it focuses on designing a clean, extensible architecture that can serve as the foundation for more advanced AI systems such as RAG applications, AI agents, and multi-agent systems.

---

# Objective

The goal of this project is to understand how modern AI chat applications are architected rather than simply making API calls to an LLM.

The project emphasizes:

- Clean Architecture
- Separation of Concerns
- Provider Abstraction
- Conversation Management
- Context Management
- Dependency Injection (Composition Root)
- Production-inspired project structure

---

# Architecture

```text
                Client
                   │
                   ▼
             FastAPI API
                   │
                   ▼
              ChatService
          ┌────────┴────────┐
          ▼                 ▼
ConversationStore     ContextManager
          │
          ▼
   In-Memory Storage
          │
          ▼
          LLMClient
               │
               ▼
          Groq Provider
               │
               ▼
            Groq API
```

---

# Features

- AI chat using Groq's OpenAI-compatible API
- Provider abstraction through an `LLMClient` interface
- Clean service-oriented architecture
- In-memory conversation management
- Sliding window context management
- Environment-based configuration
- Async implementation using FastAPI

---

# Tech Stack

- Python
- FastAPI
- Pydantic
- OpenAI Python SDK (connected to Groq)
- Groq API
- HTTP Async Architecture

---

# Project Structure

```text
app/
│
├── api/
│   └── chat.py
│
├── context/
│   └── context_manager.py
│
├── conversation/
│   ├── models.py
│   └── store.py
│
├── core/
│   └── config.py
│
├── llm/
│   ├── client.py
│   ├── models.py
│   └── providers/
│       └── groq.py
│
├── schemas/
│   └── chat.py
│
├── services/
│   └── chat_service.py
│
└── main.py
```

---

# AI System Design Concepts Covered

## LLM Abstraction

Designed a provider-independent interface so different LLM providers can be swapped with minimal code changes.

---

## Provider Pattern

Separated provider-specific implementation from application logic.

Current Provider:

- Groq

Future providers can include:

- OpenAI
- xAI
- Anthropic
- Gemini

---

## Composition Root

All application dependencies are created and wired together in a single location (`main.py`) before serving requests.

---

## Conversation Management

Implemented conversation history using an in-memory conversation store.

Each conversation is identified using a unique `conversation_id`.

---

## Context Management

Implemented a sliding-window context strategy to avoid sending the entire conversation to the LLM on every request.

---

## Clean Separation of Responsibilities

| Component | Responsibility |
|----------|----------------|
| API | Handle HTTP requests/responses |
| ChatService | Coordinate chat workflow |
| ConversationStore | Store and retrieve conversations |
| ContextManager | Select messages sent to the LLM |
| LLMClient | Provider abstraction |
| GroqProvider | Communicate with Groq API |

---

# What I Learned

- Why LLMs are stateless
- How chat history is managed by the application
- Why provider abstraction improves maintainability
- How dependency injection keeps components loosely coupled
- Why context management is necessary for scalable AI applications
- How to structure an AI backend using production-inspired architecture

---

# Current Limitations

This project intentionally keeps the implementation simple.

It does **not** include:

- Database persistence
- Streaming responses
- Token-aware context management
- Conversation summarization
- Authentication
- Rate limiting
- Logging
- Observability
- Retry mechanisms
- Tool calling
- RAG
- AI agents

These topics are covered in later projects in the learning journey.

---

# Future Improvements

- PostgreSQL-backed conversation storage
- Redis caching
- Token-aware context window
- Automatic conversation summarization
- Streaming responses (SSE)
- Structured logging
- Retry and timeout handling
- Metrics and monitoring
- Multiple provider support
- Model routing

---

# Learning Roadmap

This repository is part of a larger AI System Design learning journey.

- ✅ Project 1 – AI Chat Service
- ⏳ Project 2 – AI Document Assistant (RAG)
- ⏳ Project 3 – AI Tool-Using Assistant
- ⏳ Project 4 – AI Research Agent
- ⏳ Project 5 – Multi-Agent Research Team
- ⏳ Project 6 – Production AI Platform

Each project introduces new architectural concepts while building on the foundations established in previous projects.

---

# Running the Project

## Install dependencies

```bash
pip install -r requirements.txt
```

## Configure environment

Create a `.env` file:

```env
LLM_API_KEY=your_groq_api_key
LLM_BASE_URL=https://api.groq.com/openai/v1
LLM_MODEL=llama-3.3-70b-versatile
```

## Start the server

```bash
uvicorn app.main:app --reload
```

Visit:

```
http://127.0.0.1:8000/docs
```

---

# License

This project is built for educational purposes as part of an AI System Design learning journey.
