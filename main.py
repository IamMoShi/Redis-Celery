from fastapi import FastAPI
from tasks import heavy_task

app = FastAPI()

@app.post("/process/")
def run_task(x: int, y: int):
    # On envoie la tâche à Celery
    task = heavy_task.delay(x, y)
    return {"task_id": task.id}

@app.get("/result/{task_id}")
def get_result(task_id: str):
    # Récupération du résultat
    task = heavy_task.AsyncResult(task_id)
    if task.state == "PENDING":
        return {"status": "En attente"}
    elif task.state == "SUCCESS":
        return {"status": "Terminé", "result": task.result}
    else:
        return {"status": task.state}
