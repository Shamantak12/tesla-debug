import os
from celery import Celery

from main import run_crew
from db import update_analysis


REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

app = Celery("analyzer_worker", broker=REDIS_URL, backend=REDIS_URL)


@app.task(name="tasks.process_analysis")
def process_analysis(analysis_id: int, query: str, file_path: str) -> str:
    try:
        update_analysis(analysis_id, status="running")
        result = str(run_crew(query=query, file_path=file_path))
        update_analysis(analysis_id, status="completed", result=result)
        return result
    except Exception as exc:
        update_analysis(analysis_id, status="failed", result=str(exc))
        raise



