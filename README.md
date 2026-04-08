![GitHub stars](https://img.shields.io/github/stars/22AD040/neuroflow-ai-multibrain-system?style=social)
![GitHub forks](https://img.shields.io/github/forks/22AD040/neuroflow-ai-multibrain-system?style=social)
![GitHub repo size](https://img.shields.io/github/repo-size/22AD040/neuroflow-ai-multibrain-system)

---

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)
![LangGraph](https://img.shields.io/badge/LangGraph-AI-green)
![Gemini](https://img.shields.io/badge/Gemini-2.5--Flash-brightgreen)
![Multi-Agent](https://img.shields.io/badge/Multi--Agent-System-orange)
![License](https://img.shields.io/badge/License-MIT-brightgreen)

---

# 🚀 NeuroFlow AI – Multi-Agent Intelligent System

> 🧠 A powerful **LangGraph-based Multi-Agent AI System** that routes queries to specialized agents (Code, Math, Reasoning, Weather) using **Gemini 2.5 Flash + Tools + Streamlit**

---

## 🧠 Overview

**NeuroFlow AI** is an intelligent multi-agent system that:

* 🔀 Routes queries using a custom **Router Agent**
* 🤖 Uses specialized agents for different tasks
* ⚙️ Integrates tools (calculator, weather, python execution)
* 🧠 Uses LLM (Gemini) for reasoning
* 💡 Displays structured outputs in UI

---

## ⚙️ Architecture

```
User Input
   ↓
Router Agent (LangGraph)
   ↓
 ┌───────────────┬───────────────┬───────────────┬───────────────┐
 │ Code Agent    │ Math Agent    │ Reasoning     │ Weather       │
 │               │               │ Agent         │ Agent         │
 └───────────────┴───────────────┴───────────────┴───────────────┘
   ↓
Tools / LLM Execution
   ↓
Final Structured Output (Streamlit UI)
```

---

## ✨ Features

### 🤖 Multi-Agent System

* Intelligent routing using LangGraph
* Modular agent architecture
* Scalable design

---

### 💻 Code Agent

* Generates code in:

  * Python
  * Java
  * C++
* Clean formatted output

---

### 🧮 Math Agent

* Solves equations step-by-step
* Supports:

  * Arithmetic
  * Algebra (e.g., `2x + 5 = 15`)
* Uses **SymPy**

---

### 🧠 Reasoning Agent

* Powered by Gemini 2.5 Flash
* Explains concepts clearly
* Structured responses

---

### 🌦 Weather Agent

* Real-time weather data
* Displays:

  * 🌡 Temperature
  * 💧 Humidity
  * 🌥 Condition

---

## 🧠 Agents Used

* Router Agent (Custom – LangGraph)
* Code Agent
* Math Agent
* Reasoning Agent
* Weather Agent

---

## 🛠 Tools Used

* Python Execution Tool
* Calculator Tool (SymPy)
* Weather API Tool
* Search Tool (DuckDuckGo)

---

## 📸 Application Screenshots

### 🏠 Home / Auto Mode

![Home](assets/home.png)

---

### ▶️  Auto Mode

![Auto](assets/auto.png)

---

### 💻 Code Generation

![Code](assets/code.png)

---

### 🧮 Math Solver

![Math](assets/math.png)

---

### 🧠 Reasoning Agent

![Reasoning](assets/reasoning.png)

---

### 🌦 Weather Output

![Weather](assets/weather.png)

---

## 🧠 Tech Stack

| Technology       | Purpose             |
| ---------------- | ------------------- |
| Python           | Backend             |
| Streamlit        | UI                  |
| LangGraph        | Agent orchestration |
| Gemini 2.5 Flash | LLM                 |
| SymPy            | Math solving        |
| Requests         | API calls           |

---

## 📁 Project Structure

```
neuroflow-multiagent-ai/
│
├── app.py
├── agents/
│   ├── router_agent.py
│   ├── code_agent.py
│   ├── math_agent.py
│   ├── reasoning_agent.py
│
├── tools/
│   ├── calculator_tool.py
│   ├── weather_tool.py
│   ├── python_tool.py
│   ├── search_tool.py
│
├── core/
│   ├── graph.py
│   ├── config.py
│
├── .env
├── .gitignore
├── requirements.txt
├── README.md
├── LICENSE
```

---

## ⚙️ Installation

### 1️⃣ Clone Repo

```bash
git clone https://github.com/22AD040/neuroflow-ai-multibrain-system.git
cd neuroflow-multiagent-ai
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Setup

Create `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
WEATHER_API_KEY=your_api_key_here
```

---

## ▶️ Run Locally

```bash
streamlit run app.py
```

---

## 🔒 Security

* 🔐 API keys stored in `.env`
* ❌ No hardcoded secrets
* ✅ Safe local execution

---

## 🎯 Use Cases

* Multi-Agent AI Assistant
* Code Generator
* Math Solver
* Concept Explainer
* Weather Assistant
* AI Project Demo

---

## 🚀 Future Improvements

* Chat UI (like ChatGPT)
* Tool chaining (LangGraph advanced)
* File upload + RAG
* Better UI/UX

---

## 👩‍💻 Author

**Ratchita B**
AI & Data Science Student 🚀

---

## ⭐ Support

If you like this project:

👉 Star ⭐ the repo
👉 Share with others

---

## 📜 License

MIT License



