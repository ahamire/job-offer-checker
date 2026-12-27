from fastapi import FastAPI
from main import find_skills,SKILLS

app = FastAPI()

@app.get("/check")
def check(text: str):
    return {"skills": find_skills(text)}