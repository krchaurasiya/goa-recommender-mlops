from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import sys
import os

# Add src to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.recommend import recommend_places

app = FastAPI(title="Goa Recommendation API", version="1.0.0")

# Mount frontend static files
frontend_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'frontend'))
app.mount("/static", StaticFiles(directory=frontend_dir), name="static")

class UserInput(BaseModel):
    category: str
    budget: str
    preference: str = ""

@app.get("/", response_class=FileResponse)
def home():
    return FileResponse(os.path.join(frontend_dir, "index.html"))

@app.post("/recommend")
def recommend(user_input: UserInput):
    recommendations = recommend_places(
        category=user_input.category,
        budget=user_input.budget,
        preference=user_input.preference
    )
    return {"recommended_places": recommendations}
