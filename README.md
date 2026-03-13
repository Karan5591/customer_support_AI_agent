# Customer Support AI Agent

A multi-tool **AI-powered customer support assistant** built with **LangChain 1.0, OpenAI API, FastAPI, and Gradio**. The agent automatically decides which tool to use for a query, including order lookup, product information, refund policies, and FAQ retrieval.

---

## Features

**Multi-tool Agent:** Dynamically selects the right tool to answer user queries.
**RAG-based FAQ Retrieval:** Uses FAISS vector store to search across PDF, DOCX, and TXT documents.
**FastAPI Backend:** Serves the AI agent as a production-ready API.
**Gradio UI:** Interactive web interface for testing queries.
**Efficient Embedding Management:** Avoids redundant OpenAI API calls to reduce cost.
**Extensible Design:** Easily add new tools like Shipping Estimator or Product Recommendation.

---

## Tech Stack

* **Language & LLM:** Python, OpenAI API
* **Agent & Tool Management:** LangChain 1.0
* **Vector Search:** FAISS, OpenAIEmbeddings
* **Backend:** FastAPI
* **UI:** Gradio
* **Document Support:** PDF, DOCX, TXT

---

## Project Structure

```
customer-support-ai-agent/
│
├── gradio_ui.py                 # Gradio UI
├── requirements.txt
├── .env                   # OpenAI API key
│
├── api/
│   └── main.py            # FastAPI backend
│
├── agents/
│   └── support_agent.py   # LangChain agent
│
├── tools/
│   ├── order_lookup.py
│   ├── refund_policy.py
│   ├── product_info.py
│   └── faq_tool.py
│
├── rag/
│   └── vectorstore.py     # Vectorstore creation / loading
│
└── data/
    ├── orders.json
    ├── products.json
    └── faq.txt
```

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/customer-support-ai-agent.git
cd customer-support-ai-agent
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
# Windows
venv\Scripts\activate
```

3. Install dependencies:

------------------

## Usage

### Start the FastAPI backend

```bash
uvicorn api.main:app --reload
```

### Start the Gradio UI

```bash
python gradio_ui.py
```

### Example Queries

* `Where is my order 1001?` → uses **Order Lookup Tool**
* `Tell me about iPhone 15` → uses **Product Info Tool**
* `Can I return an item?` → uses **Refund Policy Tool**
* `Do you offer international shipping?` → uses **FAQ RAG Tool**

---

## How It Works

1. **User query** is sent from Gradio UI to FastAPI backend.
2. **LangChain agent** decides which tool is appropriate.
3. Tool is called (order lookup, product info, refund policy, or FAQ RAG search).
4. Tool returns answer → Agent formats response → Gradio displays it.

**Vectorstore Optimization:**

* First run: embeddings are generated and saved to FAISS.
* Subsequent runs: FAISS loads precomputed vectors, avoiding extra OpenAI API calls.

---

## Extending the Agent

* Add new tools by creating a Python function with `@tool` decorator.
* Add the new tool to the `tools` list in `support_agent.py`.
* The agent will automatically learn to use it when relevant.
