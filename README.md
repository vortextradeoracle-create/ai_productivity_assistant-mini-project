# AI Productivity Assistant API

A FastAPI-based AI backend that integrates Groq LLM with authentication, file storage, and structured API endpoints.

---

# Setup

pip install -r requirements.txt

---

# Run

uvicorn api:app --reload

Server will run at:
http://127.0.0.1:8000

---

# Authentication

Authorization:
Bearer mysecrettoken

---

# Endpoints

## GET /

Returns API health status.

Response:
{
  "status": "running",
  "message": "AI Productivity Assistant API"
}

---

## POST /generate

Generates AI response using Groq model.

Request:
{
  "task": "Write a short poem on AI"
}

Headers:
Authorization: Bearer mysecrettoken

Response:
{
  "task": "Write a short poem on AI",
  "response": "AI generated output..."
}

---

## GET /outputs

Returns last saved AI output.

Response:
{
  "saved_output": "Last generated AI response"
}

---

# Features

- FastAPI backend
- Groq LLM integration
- Bearer token authentication
- Input validation
- File storage system
- Error handling