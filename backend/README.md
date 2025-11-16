# Backend — AI Wiki Quiz Generator

# Steps to run backend:
1. Create Python venv:

```powershell
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Create `.env` and set GEMINI_API_KEY if you have it and optionally DATABASE_URL.

```.env
GEMINI_API_KEY=YOUR_API_KEY
DATABASE_URL=sqlite:///./quiz_history.db
```

4. Run the FastAPI server:

```powershell
uvicorn backend.main:app --reload --port 8000
```

Notes:
- If GEMINI_API_KEY is not provided, a dummy generator will be used for local testing.
- The database defaults to sqlite file `quiz_history.db` in the backend folder.
