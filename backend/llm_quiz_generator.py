import os
import json
from typing import Dict
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_google_genai import ChatGoogleGenerativeAI
from models import QuizOutput

load_dotenv()
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

class LLMQuizGenerator:
    def __init__(self, api_key=None):
        self.api_key = api_key or GEMINI_API_KEY
        self.use_dummy = not bool(self.api_key)
        if not self.use_dummy:
            self.llm = ChatGoogleGenerativeAI(api_key=self.api_key, model='gemini-2.0-flash-exp', temperature=0.7)

        self.prompt_template = PromptTemplate(
            input_variables=['article_text', 'title', 'num_questions'],
            template=(
                "You will be given the following article:\n\n{title}\n\n{article_text}\n\n"
                "Create a quiz with {num_questions} multiple-choice questions. "
                "Return a JSON object with keys: title, summary, article_url (optional), "
                "num_questions, keywords (list), questions (list of question objects).\n\n"
                "Each question object must be: question (string), choices (array of strings), correct_choice (index starting at 0), explanation (string).\n"
            )
        )

        self.parser = JsonOutputParser(pydantic_object=QuizOutput)

    def generate_quiz(self, title: str, article_text: str, num_questions: int = 6) -> Dict:
        if self.use_dummy:
            return self._dummy_quiz(title, article_text, num_questions)

        prompt = self.prompt_template.format(article_text=article_text, title=title, num_questions=num_questions)
        chain = self.prompt_template | self.llm | self.parser
        out = chain.invoke({'article_text': article_text, 'title': title, 'num_questions': num_questions})

        validated = QuizOutput(**out) if isinstance(out, dict) else out
        return validated.dict()

    def _dummy_quiz(self, title, article_text, num_questions) -> Dict:
        first_sentences = article_text.split('\n')[:min(6, len(article_text.split('\n')))]
        questions = []
        for i in range(num_questions):
            q = {
                'question': f"What is a fact about '{title}'? (test {i+1})",
                'choices': ['Fact A', 'Fact B', 'Fact C', 'Fact D'],
                'correct_choice': 0,
                'explanation': 'This is a dummy answer used for local testing.'
            }
            questions.append(q)

        out = {
            'title': title,
            'summary': article_text[:512],
            'article_url': '',
            'num_questions': len(questions),
            'questions': questions,
            'keywords': []
        }
        return out
