import os
import json
from typing import List
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
from database import SessionLocal, create_db, save_quiz, Quiz
from scraper import scrape_wikipedia, ScrapeException
from llm_quiz_generator import LLMQuizGenerator

load_dotenv()

app = FastAPI(title="AI Wiki Quiz Generator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

create_db()

class GenerateRequest(BaseModel):
    url: str
    num_questions: int = 6

class QuizHistoryItem(BaseModel):
    id: int
    url: str
    title: str
    date_generated: str

llm_generator = LLMQuizGenerator()

@app.post('/generate_quiz')
def generate_quiz(req: GenerateRequest):
    url = req.url
    num_questions = req.num_questions
    if not url:
        raise HTTPException(status_code=400, detail='URL is required')

    try:
        title, cleaned = scrape_wikipedia(url)
    except ScrapeException as e:
        raise HTTPException(status_code=400, detail=str(e))

    try:
        quiz_data = llm_generator.generate_quiz(title=title, article_text=cleaned, num_questions=num_questions)
        quiz_data['article_url'] = url
    except Exception as e:
        raise HTTPException(status_code=500, detail=f'LLM generation failed: {str(e)}')

    session = SessionLocal()
    try:
        db_quiz = save_quiz(session, url=url, title=title, scraped_content=cleaned, quiz_data=quiz_data)
    finally:
        session.close()

    return quiz_data

@app.get('/history', response_model=List[QuizHistoryItem])
def get_history():
    session = SessionLocal()
    try:
        rows = session.query(Quiz).order_by(Quiz.date_generated.desc()).all()
        items = [QuizHistoryItem(id=r.id, url=r.url, title=r.title, date_generated=str(r.date_generated)) for r in rows]
    finally:
        session.close()
    return items

@app.get('/quiz/{quiz_id}')
def get_quiz(quiz_id: int):
    session = SessionLocal()
    try:
        row = session.query(Quiz).filter_by(id=quiz_id).first()
        if not row:
            raise HTTPException(status_code=404, detail='Quiz not found')
        full_quiz_data = json.loads(row.full_quiz_data) if row.full_quiz_data else {}
        result = {
            'id': row.id,
            'url': row.url,
            'title': row.title,
            'date_generated': str(row.date_generated),
            'scraped_content': row.scraped_content,
            'quiz': full_quiz_data
        }
    finally:
        session.close()
    return result

@app.get('/')
def root():
    return { 'status': 'ok', 'message': 'AI Wiki Quiz Generator backend running' }
