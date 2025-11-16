# AI Wiki Quiz Generator - Quick Start

## 🚀 Run Everything

### Option 1: One-Click Startup (Windows batch script)
Double-click `start_all.bat` from the project root. This will:
1. Open a new terminal and start the backend (port 8001)
2. Open another terminal and start the frontend (port 5173)
3. Automatically install npm dependencies

**Then visit:**
- Frontend: http://localhost:5173
- Backend API: http://localhost:8001 (or http://localhost:8001/docs for FastAPI Swagger UI)

### Option 2: Manual Terminal

#### Terminal 1 - Backend
```powershell
cd "c:\Users\HP\Desktop\DeepClarity Assignment\ai-quiz-generator\backend"
"C:/Users/HP/Desktop/DeepClarity Assignment/ai-quiz-generator/backend/venv/Scripts/python.exe" -m uvicorn main:app --port 8001
```

#### Terminal 2 - Frontend
```powershell
cd "c:\Users\HP\Desktop\DeepClarity Assignment\ai-quiz-generator\frontend"
npm install
npm run dev
```

## 📋 Features

1. **Generate Quiz Tab**
   - Enter a Wikipedia URL
   - System scrapes article and generates 6 quiz questions using AI
   - Displays quiz immediately with questions, choices, and correct answers

2. **History Tab**
   - View all previously generated quizzes
   - Click "Details" to view a specific quiz in a modal
   - See URLs, titles, and timestamps

## 🔑 Configuration

### Backend `.env` (in `backend/` folder)
```
GEMINI_API_KEY=YOUR_API_KEY_HERE
DATABASE_URL=sqlite:///./quiz_history.db
```

- If GEMINI_API_KEY is empty, the app uses a dummy quiz generator for local testing.
- Database defaults to SQLite. For production, use Postgres or MySQL.

## 🛑 Troubleshooting

**Port 8000/8001 already in use?**
```powershell
netstat -ano | findstr :8001
taskkill /PID <PID> /F
```

**Frontend can't connect to backend?**
- Ensure backend is running on port 8001
- Check `frontend/src/services/api.js` has correct API_ORIGIN

**npm not found?**
- Install Node.js from https://nodejs.org/ (LTS recommended)

## 📚 API Endpoints

- `POST /generate_quiz` - Generate a new quiz from a Wikipedia URL
- `GET /history` - Get list of all saved quizzes
- `GET /quiz/{id}` - Get details of a specific quiz
- `GET /` - Health check

## 🐳 Docker (Production)

```powershell
docker-compose up --build
```

This starts:
- PostgreSQL database (port 5432)
- Backend FastAPI (port 8000)
- Frontend Nginx (port 3000)

## 📖 Project Structure

```
ai-quiz-generator/
├── backend/                  # Python FastAPI backend
│   ├── main.py              # FastAPI app & endpoints
│   ├── database.py          # SQLAlchemy DB setup
│   ├── scraper.py           # Wikipedia scraper
│   ├── llm_quiz_generator.py  # LLM integration
│   ├── models.py            # Pydantic schemas
│   ├── requirements.txt      # Python deps
│   └── venv/                # Virtual environment
│
├── frontend/                 # React/Vite frontend
│   ├── src/
│   │   ├── App.jsx
│   │   ├── components/      # UI components
│   │   ├── tabs/            # Generate & History tabs
│   │   └── services/        # API calls
│   ├── package.json
│   └── index.html
│
├── docker-compose.yml       # Docker stack
├── start_all.bat            # One-click starter (Windows)
└── README.md                # This file
```

---

**Backend:** http://localhost:8001
**Frontend:** http://localhost:5173

Enjoy generating quizzes! 🎓
