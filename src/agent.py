from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from utils.database import TaskDatabase
from utils.vector_store import TaskVectorStore
import os
from dotenv import load_dotenv

load_dotenv()

class TaskManagerAgent:
    def __init__(self):
        self.llm = ChatGroq(
            model="llama-3.3-70b-versatile",
            groq_api_key=os.getenv("GROQ_API_KEY"),
            temperature=0.3
        )
        self.db = TaskDatabase()
        self.vector_store = TaskVectorStore()
        self.memory = []

    def categorize_and_prioritize(self, task_text: str) -> dict:
        system_prompt = """You are an AI Task Manager. Given a task description, respond ONLY in this exact format:
CATEGORY: <one of: Work, Personal, Health, Finance, Education, Other>
PRIORITY: <one of: High, Medium, Low>
DEADLINE: <extracted deadline or 'Not specified'>
SUMMARY: <one line clean task summary>"""

        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"Task: {task_text}")
        ]
        response = self.llm.invoke(messages)
        return self._parse_response(response.content, task_text)

    def _parse_response(self, response: str, original: str) -> dict:
        result = {
            "original": original,
            "category": "Other",
            "priority": "Medium",
            "deadline": "Not specified",
            "summary": original
        }
        for line in response.strip().split("\n"):
            if line.startswith("CATEGORY:"):
                result["category"] = line.split(":", 1)[1].strip()
            elif line.startswith("PRIORITY:"):
                result["priority"] = line.split(":", 1)[1].strip()
            elif line.startswith("DEADLINE:"):
                result["deadline"] = line.split(":", 1)[1].strip()
            elif line.startswith("SUMMARY:"):
                result["summary"] = line.split(":", 1)[1].strip()
        return result

    def add_task(self, task_text: str) -> dict:
        task_data = self.categorize_and_prioritize(task_text)
        task_id = self.db.add_task(task_data)
        task_data["id"] = task_id
        self.vector_store.add_task(task_id, task_data)
        self.memory.append({"action": "added", "task": task_data})
        return task_data

    def get_all_tasks(self) -> list:
        return self.db.get_all_tasks()

    def search_tasks(self, query: str) -> list:
        return self.vector_store.search(query)

    def update_task_status(self, task_id: int, status: str) -> bool:
        return self.db.update_status(task_id, status)

    def delete_task(self, task_id: int) -> bool:
        return self.db.delete_task(task_id)

    def chat(self, user_message: str) -> str:
        self.memory.append({"role": "user", "message": user_message})
        context = "Current tasks in system:\n"
        tasks = self.get_all_tasks()
        for t in tasks[:10]:
            context += f"- [{t['priority']}] {t['summary']} (Status: {t['status']})\n"

        system_prompt = f"""You are a helpful AI Task Manager assistant.
{context}
Help the user manage their tasks. Be concise and helpful."""

        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_message)
        ]
        response = self.llm.invoke(messages)
        self.memory.append({"role": "assistant", "message": response.content})
        return response.content