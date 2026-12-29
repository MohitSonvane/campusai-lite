# 🎓 CampusAI Lite

**CampusAI Lite** is an agentic university information assistant built with **CrewAI**, **Google Gemini**, and **Gradio**. It uses a multi-agent workflow to plan, retrieve, and validate accurate answers to student queries regarding admissions, courses, exams, and campus facilities.

---

## ✨ Features

- **Multi-Agent Architecture:** Coordinates specialized AI agents sequentially to break down queries, fetch data, and verify accuracy before responding.
- **Custom Tool Integration:** Uses a dedicated university information tool (`university_info_tool`) to pull structured campus data.
- **Fast & Lightweight:** Powered by Google's `gemini-3.1-flash-lite` model with tuned iteration limits for responsive answers.
- **Clean Web Interface:** Built with Gradio (`gr.Blocks`) featuring input validation, Markdown-formatted responses, and one-click clearing.

---

## 🧠 Agent Workflow

1. **Planner Agent** – Analyzes the student's question and outlines the exact information needed.
2. **Information Agent** – Queries the custom `university_info_tool` to gather relevant university data.
3. **Validation Agent** – Verifies the retrieved details and formats a clear, accurate final response.

---

## 🛠️ Tech Stack

- **Language:** Python 3.12+
- **Agent Framework:** [CrewAI](https://www.crewai.com/)
- **LLM:** Google Gemini (`gemini-3.1-flash-lite`)
- **Frontend / UI:** [Gradio](https://www.gradio.app/)

---

## 📁 Project Structure

```text
CampusAI_Lite/
├── src/
│   ├── agents.py      # Agent definitions and LLM configuration
│   ├── crew.py        # CrewAI sequential pipeline setup
│   ├── tasks.py       # Task creation logic for each agent
│   └── tools.py       # Custom university information tool
├── app.py             # Gradio web interface and entry point
├── requirements.txt   # Python dependencies
└── README.md
