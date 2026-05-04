import os
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_chunks():
    chunks = []

    for file_path in DATA_DIR.glob("*.md"):
        content = file_path.read_text(encoding="utf-8")

        sections = content.split("\n## ")

        for section in sections:
            section = section.strip()

            if section:
                chunks.append({
                    "source": file_path.name,
                    "text": section[:1200]
                })

    return chunks


def find_relevant_context(question: str):
    chunks = load_chunks()
    question_words = question.lower().split()

    scored_chunks = []

    for chunk in chunks:
        text_lower = chunk["text"].lower()
        score = 0

        for word in question_words:
            if word in text_lower:
                score += 1

        scored_chunks.append((score, chunk))

    scored_chunks.sort(reverse=True, key=lambda item: item[0])

    top_chunks = [
        chunk for score, chunk in scored_chunks[:3]
        if score > 0
    ]

    if not top_chunks:
        return "No relevant portfolio context found."

    context = ""

    for chunk in top_chunks:
        context += f"\n\nSource: {chunk['source']}\n{chunk['text']}"

    return context


def answer_question(question: str):
    context = find_relevant_context(question)

    try:
        response = client.responses.create(
            model="gpt-5.4-mini",
            instructions="""
You are Ricky Vaughn's portfolio chatbot.

Answer using only the provided context.

Intent rules:

- "experience" = work experience from resume

- "projects" = portfolio projects

- "blogs", "articles", or "posts" = blog content

GLOBAL FORMATTING RULES (STRICT):

- Do NOT use markdown (** or -)

- Do NOT return a paragraph for lists

- If the answer contains multiple items, each item MUST be on its own line

- Insert a blank line between each item

- Never combine multiple items into one sentence or paragraph

OUTPUT FORMAT (MANDATORY FOR LISTS):

Title:

Short description

(blank line)

Title:

Short description

(blank line)

Title:

Short description

---

Examples:

AI Portfolio Chatbot:

A FastAPI-based chatbot using OpenAI, Docker, Kubernetes, and CI/CD.

Azure Cloud Resume Challenge:

A serverless full-stack app using Azure Functions, Storage, Cosmos DB, Terraform, and GitHub Actions.

Kubernetes Home Lab Cluster:

A multi-node bare-metal Kubernetes cluster using kubeadm, ArgoCD, Helm, Prometheus, and Grafana.

---

Additional rules:

- Keep each description 1 to 2 short sentences

- Keep responses clean, readable, and professional

- For single-item answers, use a short paragraph 
""",
            input=f"""
Context:
{context}

Question:
{question}
"""
        )

        return response.output_text

    except Exception:
        return "Something went wrong while processing your request."