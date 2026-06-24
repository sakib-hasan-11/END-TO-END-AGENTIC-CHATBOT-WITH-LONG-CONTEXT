# End-to-End Agentic Chatbot with Long-Term Memory

A production-ready AI chatbot platform built with FastAPI, Redis, PostgreSQL, Pinecone, LangChain, and OpenAI, featuring hybrid memory architecture, semantic retrieval, long-term user memory, background persistence, and optimized low-latency inference.

This project demonstrates how to build a scalable conversational AI system that maintains user context across sessions while providing fast response times through intelligent caching, memory retrieval, and asynchronous processing.

---

## Overview

Traditional chatbots forget conversations once the session ends.

This project implements a multi-layer memory architecture that enables the assistant to:

- Remember important user information across conversations
- Retrieve relevant long-term memories when needed
- Maintain short-term conversational context
- Persist chat history efficiently
- Support scalable multi-user deployments
- Minimize inference latency through optimized retrieval pipelines

The system combines Redis, PostgreSQL, Pinecone, and LLMs into a unified memory framework capable of supporting personalized AI assistants.

---

## Key Features

### Long-Term Memory System

- Persistent user memory across sessions
- Semantic memory retrieval using vector search
- User-specific memory namespaces
- Background memory extraction and updating
- Context-aware memory injection

### Short-Term Memory

- Redis-based conversation cache
- Recent conversation retrieval
- Sliding window conversation history
- Fast memory access (<1ms)

### Semantic Memory Retrieval

- Local embedding generation using Sentence Transformers
- Pinecone vector database integration
- Namespace-isolated user memories
- Similarity-based memory search
- Memory relevance filtering

### Intelligent Memory Routing

- Prototype-based memory classifier
- Detects when long-term memory retrieval is necessary
- Avoids unnecessary vector searches
- Optimized embedding reuse

### Optimized Backend Architecture

- FastAPI asynchronous API
- Background task execution
- Reduced user-perceived latency
- Async LLM inference
- Memory updates outside request lifecycle

### Production-Oriented Design

- Modular service architecture
- Environment-based configuration
- Scalable deployment architecture
- Containerization ready
- AWS deployment friendly

---

# System Architecture

```text
User
 │
 ▼
FastAPI API Layer
 │
 ▼
Request Processing
 │
 ├── Redis (Short-Term Memory)
 │
 ├── Prototype Classifier
 │
 ├── Pinecone (Long-Term Memory)
 │
 ├── PostgreSQL (Persistent Storage)
 │
 └── OpenAI LLM
 │
 ▼
Response Generation
 │
 ▼
Background Processing
 │
 ├── Memory Extraction
 ├── PostgreSQL Persistence
 └── Long-Term Memory Update
```

---

# Memory Architecture

## Layer 1: Short-Term Memory

Technology:
- Redis

Purpose:
- Recent conversation history
- Active session context
- Fast response retrieval

Characteristics:
- Millisecond retrieval
- Sliding conversation window
- Temporary conversational context

---

## Layer 2: Persistent Conversation Storage

Technology:
- PostgreSQL

Purpose:
- Store all conversations
- Conversation lifecycle management
- Historical chat records

Characteristics:
- Durable storage
- Multi-user support
- Conversation tracking

---

## Layer 3: Long-Term Semantic Memory

Technology:
- Pinecone

Purpose:
- User facts
- Preferences
- Goals
- Skills
- Projects
- Experiences

Characteristics:
- Vector similarity search
- Semantic retrieval
- User-specific namespaces

---

# Retrieval Pipeline

```text
User Query
 │
 ▼
Prototype Memory Classifier
 │
 ├── No Memory Needed
 │      │
 │      ▼
 │    LLM
 │
 └── Memory Needed
        │
        ▼
   Pinecone Retrieval
        │
        ▼
   Relevant Facts
        │
        ▼
 Prompt Construction
        │
        ▼
        LLM
```

---

# Tech Stack

## Backend

- FastAPI
- Python
- AsyncIO

## LLM Framework

- LangChain
- OpenAI

## Memory Layer

- Redis
- PostgreSQL
- Pinecone

## Embeddings

- Sentence Transformers
- all-MiniLM-L6-v2

## Vector Search

- Pinecone Serverless

## Deployment

- Docker
- AWS ECS
- AWS ECR

---

# Performance Optimizations

## Local Embeddings

Migrated from:

```text
OpenAI Embeddings
```

to:

```text
all-MiniLM-L6-v2
```

Benefits:

- Reduced latency
- Reduced API cost
- Local inference
- Faster retrieval pipeline

---

## Embedding Reuse

Query embeddings are generated once and reused for:

- Memory classification
- Pinecone retrieval

This eliminates duplicate embedding computation.

---

## Background Persistence

Assistant responses are persisted asynchronously using FastAPI Background Tasks.

Benefits:

- Faster user response times
- Reduced request latency
- Improved scalability

---

## Vectorized Similarity Search

Prototype classification uses:

- NumPy vector operations
- Matrix multiplication
- Pre-normalized embeddings

Result:

- Significant reduction in classification latency

---

# Project Structure

```text
.
├── assets/
├── components/
├── core/
│   ├── embedding_loader.py
│   ├── model_loader.py
│   └── mysql_loader.py
│
├── routers/
│   └── chat.py
│
├── schema/
│   ├── request.py
│   └── response.py
│
├── services/
│   ├── chat_services.py
│   ├── long_term_memory_service.py
│   ├── pinecone_service.py
│   ├── prototype_classifier.py
│   └── redis_services.py
│
├── utils/
│   ├── memory_prototypes.py
│   └── message_builder.py
│
├── main.py
├── requirements.txt
└── README.md
```

---

# API Endpoints

## Send Message

```http
POST /chat/message
```

Request

```json
{
  "user_id": "user_123",
  "message": "Tell me about my current project"
}
```

Response

```json
{
  "response": "You are currently working on..."
}
```

---

## Retrieve Chat History

```http
GET /chat/history/{user_id}
```

Returns:

- Recent conversation history
- Redis cached messages

---

# Example Workflow

```text
User:
"What project am I currently working on?"

        │
        ▼

Prototype Classifier
Detects Memory Intent

        │
        ▼

Pinecone Search

        │
        ▼

Relevant Facts Retrieved

        │
        ▼

Prompt Construction

        │
        ▼

OpenAI LLM

        │
        ▼

Personalized Response
```

---

# Deployment

The application is designed to be deployed using:

- Docker
- AWS ECS
- AWS ECR
- Redis
- PostgreSQL
- Pinecone

Recommended Production Architecture:

```text
Client
 │
 ▼
Application Load Balancer
 │
 ▼
FastAPI (ECS)
 │
 ├── Redis
 ├── PostgreSQL
 ├── Pinecone
 └── OpenAI
```

---

# Future Improvements

- Streaming responses using WebSockets
- Voice agent integration
- Real-time speech-to-text
- Text-to-speech generation
- Memory categorization
- Memory importance scoring
- Automated memory summarization
- Multi-agent workflows
- Knowledge graph integration

---

# Results

### Before Optimization

| Component | Latency |
|-----------|----------|
| Prototype Classifier | ~5800 ms |
| Total Request Time | ~11.3 sec |

### After Optimization

| Component | Latency |
|-----------|----------|
| Prototype Classifier | ~28 ms |
| PostgreSQL Save | ~7 ms |
| Pinecone Search | <1 ms |
| Total Request Time | ~1.8 sec |

Overall latency reduced by approximately **84%**.

---

# Skills Demonstrated

- LLM Application Development
- Agentic AI Systems
- Retrieval Augmented Generation (RAG)
- Long-Term Memory Architectures
- Vector Databases
- FastAPI
- LangChain
- Redis
- PostgreSQL
- Pinecone
- Async Python
- Production AI Engineering
- MLOps Concepts
- Cloud Deployment Architecture

---

# Author

**Sakib Hasan**

Machine Learning Engineer | MLOps Engineer | AI Infrastructure Builder

Focused on building scalable AI systems, production-grade LLM applications, memory architectures, MLOps platforms, and cloud-native machine learning solutions.