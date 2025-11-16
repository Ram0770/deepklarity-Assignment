from typing import List, Optional
from pydantic import BaseModel, Field

class QuizChoice(BaseModel):
    text: str

class QuizQuestion(BaseModel):
    question: str
    choices: List[str]
    correct_choice: int = Field(..., ge=0)
    explanation: Optional[str] = None

class QuizOutput(BaseModel):
    title: str
    summary: str
    article_url: str
    num_questions: int
    questions: List[QuizQuestion]
    keywords: Optional[List[str]] = None
