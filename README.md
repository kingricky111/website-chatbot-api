
# AI Portfolio Chatbot
An AI-powered chatbot integrated into a personal portfolio website that answers questions about my resume, projects, and blog posts using Retrieval-Augmented Generation (RAG).
This project demonstrates a production-style architecture using FastAPI, Docker, Kubernetes, and ArgoCD.
---
## Overview
The chatbot allows users to interact with my portfolio by asking natural language questions such as:
- "What Kubernetes experience does Ricky have?"
- "What projects has he built?"
- "What blogs has he written?"
The system retrieves relevant information from local documents and uses an LLM to generate structured, concise responses.

![ChatBot](./assets/chatbot.png)
---
## Architecture


![Architecture Diagram](./assets/architecture.png)

---
## Tech Stack
- **Backend:** FastAPI (Python)
- **LLM:** OpenAI API
- **RAG:** Custom chunk-based retrieval
- **Containerization:** Docker
- **Orchestration:** Kubernetes (kubeadm homelab)
- **GitOps:** ArgoCD
- **Frontend Integration:** Vanilla JS (fetch API)
---
## Features
- AI chatbot embedded directly into portfolio UI
- Retrieval-Augmented Generation (RAG)
- Cost-optimized context selection (chunking vs full documents)
- Kubernetes-native deployment
- Path-based routing via Ingress (`/chatbot-api`)
- Secure API key injection via Kubernetes Secrets
---
## How It Works
1. User submits a question from the website
2. Frontend sends a request to `/chatbot-api/chat`
3. FastAPI backend processes the request
4. RAG layer:
   - Loads markdown documents
   - Splits them into chunks
   - Selects the most relevant sections
5. Selected context is sent to the OpenAI API
6. Model returns a structured response
7. Response is displayed in the UI
---
## Cost Optimization
Initial implementation sent entire documents to the model, resulting in high token usage.
This was optimized by:
- Splitting documents into chunks
- Selecting only the top relevant sections
- Using a smaller model for inference
This significantly reduced per-request cost while maintaining accuracy.
---
## Local Development
### 1. Clone the repo
```bash
git clone https://github.com/your-username/website-chatbot-api.git
cd website-chatbot-api

2. Install dependencies

pip install -r requirements.txt

3. Create .env

OPENAI_API_KEY=your-api-key

4. Run locally

uvicorn app.main:app --reload

5. Test endpoint

curl -X POST http://127.0.0.1:8000/chatbot-api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"What Kubernetes experience does Ricky have?"}'


⸻

```
## Local Development
### 1. Clone the repo

```bash
docker build -t portfolio-chatbot-api .

Run Container

docker run -p 8000:8000 \
  --env-file .env \
  portfolio-chatbot-api

⸻

Build for Kubernetes (Linux AMD64) and Push to Docker Hub

docker buildx build \
  --platform linux/amd64 \
  -t kingricky111/portfolio-chatbot-api:latest \
  --push .

⸻

Verify Container

curl -X POST http://127.0.0.1:8000/chatbot-api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"What Kubernetes experience does Ricky have?"}'


⸻

Kubernetes Deployment

The chatbot is deployed as a separate service in a Kubernetes cluster.

Key Resources

* Deployment (FastAPI container)
* Service (ClusterIP)
* Ingress (path-based routing)
* Secret (OpenAI API key)

Ingress Routing

/               → Portfolio Website
/chatbot-api    → Chatbot API

⸻

Secrets Management

* Current: Kubernetes Secrets (manual)
* Future:
    * SOPS + Azure Key Vault
    * External Secrets Operator

⸻

Future Improvements

* Embeddings + vector database for improved retrieval
* Chat history / stateful conversations
* Rate limiting and authentication
* External secret manager for key rotation

⸻

What This Project Demonstrates

* Kubernetes (Deployments, Services, Ingress)
* Docker containerization
* GitOps workflows with ArgoCD
* API design with FastAPI
* LLM integration
* RAG architecture
* Cost optimization strategies
* Debugging production-like issues

⸻