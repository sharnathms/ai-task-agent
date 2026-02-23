# 🤖 AI-Based Task Manager Agent

An intelligent task management agent built with **LangChain**, **Groq (LLaMA 3.3)**, and **ChromaDB**.

## 📹 Video Walkthrough
[Watch on YouTube](#) <!-- Add your YouTube link here -->

## 🚀 Features
- ✅ Natural language task input
- ✅ AI-powered categorization (Work, Personal, Health, Finance, Education)
- ✅ Automatic priority assignment (High, Medium, Low)
- ✅ Deadline extraction from natural language
- ✅ Semantic task search using ChromaDB
- ✅ Conversational AI chat interface
- ✅ RESTful API with FastAPI

## 🏗️ Project Structure
```
ai-task-agent/
├── src/
│   └── agent.py
├── models/
│   └── llm_setup.py
├── utils/
│   ├── database.py
│   └── vector_store.py
├── data/
├── main.py
├── requirements.txt
└── README.md
```

## ⚙️ Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/ai-task-agent.git
cd ai-task-agent
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Create a `.env` file:
```
GROQ_API_KEY=your_groq_api_key_here
```
Get free Groq API key: https://console.groq.com

### 4. Run the Application
```bash
python main.py
```
API available at: **http://localhost:8000**
API docs at: **http://localhost:8000/docs**

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/tasks/add` | Add task (natural language) |
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/search?query=` | Search tasks |
| PUT | `/tasks/{id}/status` | Update status |
| DELETE | `/tasks/{id}` | Delete task |
| POST | `/chat` | Chat with AI |

## 🧠 Architecture
```
User Input → FastAPI → LangChain Agent → Groq LLM
                                    ↙        ↘
                               SQLite DB   ChromaDB
```

## 🏆 Tech Stack
- **LangChain** - Agent framework
- **Groq (LLaMA 3.3 70B)** - LLM
- **ChromaDB** - Vector store
- **SQLite** - Database
- **FastAPI** - REST API