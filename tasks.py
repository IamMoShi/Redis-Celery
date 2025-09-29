from celery import Celery
import time

# Configuration de Celery avec Redis comme broker et backend
celery_app = Celery(
    "worker",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)

@celery_app.task
def heavy_task(x, y):
    """Une tâche lourde qui simule du calcul"""
    time.sleep(20)  # simulation traitement long
    return x + y
