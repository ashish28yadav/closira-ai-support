# Closira AI Support Workflow

Video link: https://drive.google.com/drive/folders/1QPsRbXPM1Cqe8-5_81Yf9RztrZ3s5Ug6?usp=sharing

An AI-powered customer support workflow built for SMB communication automation using Python and OpenAI APIs.

This project demonstrates:

* SOP-grounded FAQ answering
* Lead qualification
* Escalation detection
* Conversation summarization
* Hallucination prevention
* AI workflow orchestration

---

# Features

## 1. FAQ Answering

Answers customer questions strictly from SOP data.

## 2. Lead Qualification

Collects:

* business type
* team size
* current communication tools

## 3. Escalation Detection

Escalates conversations for:

* complaints
* medical questions
* angry sentiment
* human support requests
* pricing negotiation

## 4. Conversation Summary

Generates structured summaries including:

* customer intent
* lead details
* escalation status
* SOP gaps
* recommended next actions

---

# Project Structure

```plaintext
closira-ai-support/
│
├── app.py
├── README.md
├── prompt_design.md
├── requirements.txt
├── .env
│
├── data/
│   └── sop.json
│
├── prompts/
│   └── system_prompt.txt
│
├── workflow/
│   ├── faq_agent.py
│   ├── qualification_agent.py
│   ├── escalation_agent.py
│   ├── summary_agent.py
│   └── session_manager.py
│
├── utils/
│   ├── sop_loader.py
│   └── logger.py
│
├── logs/
│   └── escalation_logs.txt
│
└── test_transcripts/
```

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone <your_repo_link>
cd closira-ai-support
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Add Environment Variable

Create a `.env` file:

```env
OPENAI_API_KEY=your_openai_api_key
```

---

## 5. Run Application

```bash
python app.py
```

---

# Technologies Used

* Python
* OpenAI API
* GPT-based language model
* dotenv

---

# Workflow Architecture

The workflow is divided into four stages:

1. FAQ Answering
2. Lead Qualification
3. Escalation Detection
4. Conversation Summary Generation

This modular architecture improves:

* maintainability
* workflow orchestration
* scalability
* production readiness

---

# Hallucination Prevention

The workflow reduces hallucinations using:

* SOP-grounded responses
* deterministic temperature setting (`temperature=0`)
* strict system prompt instructions
* escalation fallback for unsupported queries

The AI is explicitly instructed:

* not to guess
* not to invent information
* to escalate uncertain situations

---

# Escalation Logic

The workflow escalates conversations for:

* complaints
* medical questions
* angry sentiment
* pricing negotiation
* explicit human support requests

Escalations are:

* logged to file
* categorized with escalation reasons
* safely handed off to human support

---

# Known Limitations

* CLI-only interface
* No persistent database
* Rule-based escalation detection
* No vector database or retrieval pipeline

---

# Future Improvements

* Add vector search for SOP retrieval
* Add frontend chat UI
* Add CRM integration
* Add confidence scoring
* Add multi-channel support (WhatsApp/email)

---

# Demo Scenarios Covered

* In-SOP question answering
* Out-of-scope detection
* Medical escalation
* Complaint escalation
* Lead qualification workflow
* Structured conversation summary

---
