import chromadb
import os

class TaskVectorStore:
    def __init__(self, persist_dir: str = "data/chroma_db"):
        os.makedirs(persist_dir, exist_ok=True)
        self.client = chromadb.PersistentClient(path=persist_dir)
        self.collection = self.client.get_or_create_collection(
            name="tasks",
            metadata={"hnsw:space": "cosine"}
        )

    def add_task(self, task_id: int, task_data: dict):
        document = f"{task_data['summary']} {task_data['category']} {task_data['priority']}"
        self.collection.upsert(
            documents=[document],
            metadatas=[{
                "task_id": str(task_id),
                "category": task_data["category"],
                "priority": task_data["priority"],
                "summary": task_data["summary"]
            }],
            ids=[str(task_id)]
        )

    def search(self, query: str, n_results: int = 5) -> list:
        try:
            results = self.collection.query(
                query_texts=[query],
                n_results=min(n_results, self.collection.count())
            )
            tasks = []
            if results and results["metadatas"]:
                for i, meta in enumerate(results["metadatas"][0]):
                    tasks.append({
                        "task_id": meta["task_id"],
                        "summary": meta["summary"],
                        "category": meta["category"],
                        "priority": meta["priority"],
                        "similarity": 1 - results["distances"][0][i]
                    })
            return tasks
        except Exception:
            return []

    def delete_task(self, task_id: int):
        try:
            self.collection.delete(ids=[str(task_id)])
        except Exception:
            pass