# 🏦 BankCX Agent

AI-Powered Banking Customer Experience Assistant built using Agentic AI, RAG, Qwen2-7B-Instruct, vLLM, and Streamlit.

---

# 📌 Overview

## Problem Statement

Traditional banking support systems rely heavily on call centers, ticketing systems, and rule-based chatbots, resulting in:

* Long customer wait times
* Poor personalization
* High operational costs
* Limited contextual understanding

BankCX Agent provides an AI-powered conversational banking assistant capable of understanding customer queries and delivering personalized responses.

---

# 🚀 Features

* Customer Profile Lookup
* Transaction Search
* Complaint Tracking
* Failed Transaction Resolution
* Banking Policy Assistance
* Conversational Memory
* Multi-Agent Workflow
* RAG-based Knowledge Retrieval
* Secure Customer Access Validation
* Streamlit UI

---

# 🏗️ Architecture

```text
Customer
    │
    ▼
Streamlit UI
    │
    ▼
BankCX Agent
    │
 ┌─────────────────────┐
 │ Intent Agent        │
 │ Resolution Agent    │
 │ Summary Agent       │
 │ Next Best Action    │
 │ General Agent       │
 └─────────────────────┘
    │
    ▼
 Tools Layer
 ├── Customer Tool
 ├── Transaction Tool
 ├── Complaint Tool
 └── RAG Tool
    │
    ▼
Qwen2-7B-Instruct
(vLLM)
```

---

# 📂 Project Structure

```text
bankcx_agent/
│
├── app.py
│
├── agents/
│   ├── intent_agent.py
│   ├── resolution_agent.py
│   ├── summary_agent.py
│   ├── next_best_action_agent.py
│   └── general_agent.py
│
├── tools/
│   ├── transaction_tool.py
│   ├── complaint_tool.py
│   ├── customer_tool.py
│   └── rag_tool.py
│
├── data/
│   ├── customers.csv
│   ├── transactions.csv
│   ├── complaints.csv
│   └── failure_reasons.csv
│
├── policies/
│   ├── upi_failed_transaction.txt
│   ├── pending_transaction.txt
│   ├── refund_policy.txt
│   ├── dispute_resolution_policy.txt
│   └── escalation_policy.txt
│
├── rag/
│   ├── chroma_db/
│   ├── embeddings.py
│   └── vector_store.py
│
├── llm/
│   ├── vllm_client.py
│   └── prompts.py
│
├── config/
│   └── settings.py
│
├── utils/
│   ├── constants.py
│   ├── logger.py
│   └── helpers.py
│
├── notebooks/
│   └── data_generation.ipynb
│
├── requirements.txt
├── main.py
└── README.md
```

---

# 🛠️ Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

Additional packages:

```bash
pip install streamlit --ignore-installed blinker

pip install "starlette<0.49.0" "protobuf<7.0.0" "numpy<2.3"
```

---

# 🤖 Running the Model

Start Qwen2-7B-Instruct:

```bash
vllm serve Qwen/Qwen2-7B-Instruct --port 8000
```

---

## Alternative Model

DeepSeek-R1-Distill-Qwen-14B

```bash
vllm serve deepseek-ai/DeepSeek-R1-Distill-Qwen-14B \
--served-model-name deepseek-r1-14b \
--dtype bfloat16 \
--gpu-memory-utilization 0.70 \
--max-model-len 8192 \
--trust-remote-code \
--port 8000
```

---

# 🎨 Running Streamlit UI

Install:

```bash
pip install streamlit langchain langchain-openai
```

Run:

```bash
streamlit run main.py \
--server.port 8501 \
--server.headless true \
--server.enableCORS false \
--server.enableXsrfProtection false \
--server.enableWebsocketCompression false
```

---

# 📊 Monitoring GPU

Check GPU usage:

```bash
watch -n 1 rocm-smi
```

Check VRAM:

```bash
rocm-smi --showmeminfo vram
```

GPU Information:

```bash
rocminfo
```

---
---
## 🛠️ Tech Stack

### 🤖 AI
- Qwen2-7B-Instruct
- DeepSeek-R1-14B (Optional)
- ⚡ vLLM
- 🔍 RAG

### 🐍 Backend
- Python
- 🐼 Pandas

### 🎨 Frontend
- Streamlit

### 🚀 Infrastructure
- AMD MI300X
- 💻 ROCm
---
# 🧠 AI Components

## Agents

* Intent Agent
* Resolution Agent
* Summary Agent
* Next Best Action Agent
* General Agent

## RAG

Knowledge Sources:

* Refund Policy
* Failed Transaction Policy
* Escalation Policy
* Dispute Resolution Policy

## Memory

Maintains customer conversation context:

Example:

```text
Show transaction TXN100118

What is its status?

Is there any complaint for this transaction?
```

---

# 📁 Datasets

### Customers

Contains:

* Customer ID
* Name
* Email
* Mobile
* Account Details

### Transactions

Contains:

* Transaction ID
* Amount
* Status
* Receiver
* Channel

### Complaints

Contains:

* Complaint ID
* Status
* Category
* Resolution Notes

---

# 🧪 Example Queries

```text
Show my profile

Show transaction TXN100118

List my transactions

Is there any complaint?

Why did my transaction fail?

What is refund policy?

Create complaint for TXN100118
```

---

# 🔧 Development

Kill Streamlit:

```bash
pkill -9 -f streamlit
```

Kill vLLM:

```bash
pkill -9 -f vllm
```

Verify:

```bash
ps -ef | grep streamlit

ps -ef | grep vllm
```

---

# 📈 Future Enhancements

* Voice Banking Assistant
* Multi-language Support
* Real Banking API Integration
* Fraud Detection Agent
* Human Agent Escalation
* Sentiment Analysis
* Dashboard & Analytics

---

# 🎥 Demo

Demo Video:

```text
<Add Demo Video URL>
```

---

# 💻 Source Code

Repository:

```text
https://github.com/saimohan11/bankcx_agent
```

---

# 👥 Team 3584

### Team Name

BankCX Innovators

### Members

* Sai Mohan Reddy
* Nagamaniteja

---

# 📜 License

This project was developed as part of a TCS AMD Hackathon submission and is intended for educational and demonstration purposes.
