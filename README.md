# 🔬 Multi-Agent AI Research Assistant

Multi-Agent AI Research Assistant automates the process of web research, content analysis, fact verification, and report generation using Large Language Models (LLMs).

The system leverages multiple AI agents working together in a LangGraph workflow to collect information from the web, summarize key findings, verify information, and generate structured research reports.
---
# Live Demo
https://multi-agent-ai-research-assistant-iznyufsftys9izqq78cvds.streamlit.app/

---

## 🚀 Features

* 🌐 Web Research using Tavily Search
* 📝 AI-Powered Summarization
* ✅ Fact Verification Agent
* 📚 Automated Research Report Generation
* 🤖 Multi-Agent Workflow using LangGraph
* 🎨 Interactive Streamlit Interface
* ⚡ Fast Inference with Groq LLMs

---

## 🏗️ System Architecture

User Query
↓
Search Agent
↓
Summarization Agent
↓
Fact Check Agent
↓
Report Generation Agent
↓
Final Research Report

---

## 🛠️ Tech Stack

### Frontend

* Streamlit

### Backend

* Python

### AI Frameworks

* LangGraph
* LangChain

### LLM Provider

* Groq (Llama Models)

### Search Engine

* Tavily Search API

### Utilities

* Python Dotenv

---


## ⚙️ Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key

TAVILY_API_KEY=your_api_key
```

Run the application:

```bash
streamlit run app.py
```
---

## 🎯 Use Cases

* Academic Research
* Market Research
* Technology Trend Analysis
* Industry Insights
* Literature Review Assistance
* Knowledge Discovery

---

## 🔮 Future Enhancements

Planned improvements for future versions:

* 📄 PDF Report Export
* 📊 Research Analytics Dashboard
* 📥 Downloadable Research Reports
* 🌐 Multi-Language Research Support

---

## 👩‍💻 Author

Prachi Munjewar

Built with ❤️ using LangGraph, Groq, Tavily Search, and Streamlit.
