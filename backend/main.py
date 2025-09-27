from fastapi import FastAPI, Body
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import json, os
from .topsis import topsis_score

app = FastAPI()

# Cho phép frontend gọi API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Đường dẫn tới thư mục frontend
frontend_path = os.path.join(os.path.dirname(__file__), "..", "frontend")

# Serve file tĩnh (css, js)
app.mount("/static", StaticFiles(directory=frontend_path), name="static")

@app.get("/")
def serve_index():
    return FileResponse(os.path.join(frontend_path, "index.html"))

@app.get("/api/questions")
def get_questions():
    with open(os.path.join(os.path.dirname(__file__), "data", "questions.json"), "r", encoding="utf-8") as f:
        return json.load(f)

@app.get("/api/jobs")
def get_jobs():
    with open(os.path.join(os.path.dirname(__file__), "data", "jobs.json"), "r", encoding="utf-8") as f:
        return json.load(f)

@app.post("/api/compute")
def compute(data: dict = Body(...)):
    with open(os.path.join(os.path.dirname(__file__), "data", "jobs.json"), "r", encoding="utf-8") as f:
        jobs = json.load(f)
    job_data = next(j for j in jobs if j["position"] == data["job"])
    result = topsis_score(data["answers"], job_data["skills"])
    return {"recommend_top": result}
