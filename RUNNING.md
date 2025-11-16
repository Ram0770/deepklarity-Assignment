# 🎉 AI Wiki Quiz Generator - Project Deployed

## ✅ Status: **RUNNING**

Your project is now **fully set up and running** locally!

---

## 🌐 Access Points

| Component | URL |
|-----------|-----|
| **Frontend (React)** | http://localhost:5173 |
| **Backend API** | http://localhost:8001 |
| **API Docs (Swagger)** | http://localhost:8001/docs |

---

## 🚀 How to Run

### **Quick Start (One Command - Windows)**
```powershell
# Just double-click this file from your project root:
start_all.bat
```

This will open two terminals:
1. **Backend** (FastAPI on port 8001)
2. **Frontend** (Vite React on port 5173)

### **Manual Start**

**Terminal 1 - Backend:**
```powershell
cd "c:\Users\HP\Desktop\DeepClarity Assignment\ai-quiz-generator\backend"
"C:/Users/HP/Desktop/DeepClarity Assignment/ai-quiz-generator/backend/venv/Scripts/python.exe" -m uvicorn main:app --port 8001
```

**Terminal 2 - Frontend:**
```powershell
cd "c:\Users\HP\Desktop\DeepClarity Assignment\ai-quiz-generator\frontend"
npm install
npm run dev
```

---

## 📋 What's Included

✅ **Backend (Python/FastAPI)**
- Wikipedia article scraper (BeautifulSoup)
- LLM integration (LangChain + Gemini)
- SQLite database (auto-created)
- REST API endpoints:
  - `POST /generate_quiz` — Generate a new quiz
  - `GET /history` — View all quizzes
  - `GET /quiz/{id}` — View a specific quiz

✅ **Frontend (React/Vite)**
- Two-tab UI: Generate & History
- Real-time form input
- Loading states
- Modal for viewing quiz details

✅ **Containerization**
- `docker-compose.yml` for production deployment
- Multi-stage Dockerfiles for optimized images
- PostgreSQL integration ready

✅ **CI/CD**
- GitHub Actions workflow (`.github/workflows/backend-ci.yml`)

---

## 🧪 Test the Application

1. **Generate a Quiz:**
   - Open frontend: http://localhost:5173
   - Enter any Wikipedia URL (e.g., `https://en.wikipedia.org/wiki/Python_(programming_language)`)
   - Click "Generate"
   - View the quiz with questions, choices, and correct answers

2. **View History:**
   - Click the "History" tab
   - See all previously generated quizzes
   - Click "Details" to view any quiz

3. **API Testing:**
   - Visit http://localhost:8001/docs for interactive Swagger UI
   - Test endpoints directly

---

## 🔑 Configuration

### Add Gemini API Key (Optional)

1. Open `backend/.env`
2. Replace `GEMINI_API_KEY=` with your actual key from https://ai.google.dev
3. Restart backend

**Without an API key:** The app uses a dummy quiz generator (safe for dev/testing).

---

## 📦 Deployment Options

### **Option 1: Render (Recommended)**
- Deploy backend + frontend + managed Postgres in minutes
- Free tier available
- See `QUICKSTART.md` for detailed steps

### **Option 2: Docker on a Server**
```bash
docker-compose up -d
```
Runs entire stack (Postgres, FastAPI, Frontend) on any server

### **Option 3: Split Deployment**
- Frontend on Vercel/Netlify
- Backend on Render/Heroku/Cloud Run

---

## 📁 Project Location

```
c:\Users\HP\Desktop\DeepClarity Assignment\ai-quiz-generator\
```

---

## 🛠 Quick Fixes

**Port already in use?**
```powershell
netstat -ano | findstr :8001
taskkill /PID <PID> /F
```

**Dependencies missing?**
```powershell
# Backend
"C:/Users/HP/Desktop/DeepClarity Assignment/ai-quiz-generator/backend/venv/Scripts/pip.exe" install -r requirements.txt

# Frontend
cd frontend
npm install
```

**Frontend can't connect to backend?**
- Check `frontend/src/services/api.js` → `API_ORIGIN` should be `http://localhost:8001`
- Verify backend is running on port 8001

---

## 📚 Key Files

| File | Purpose |
|------|---------|
| `backend/main.py` | FastAPI endpoints |
| `backend/llm_quiz_generator.py` | LLM chain & prompt |
| `backend/scraper.py` | Wikipedia scraper |
| `frontend/src/App.jsx` | React main component |
| `frontend/src/services/api.js` | API calls |
| `docker-compose.yml` | Production stack |
| `start_all.bat` | One-click starter |

---

## 🎯 Next Steps

1. **Test locally** → Visit http://localhost:5173
2. **Add Gemini API key** → Enable real LLM quiz generation
3. **Customize prompt** → Edit `backend/llm_quiz_generator.py` (template variable)
4. **Add authentication** → Extend backend with user login
5. **Deploy to production** → Use Docker Compose or Render
6. **Polish UI** → Add Tailwind CSS styling

---

## 📞 Support

If you encounter issues:
1. Check `QUICKSTART.md` for common troubleshooting
2. Verify all ports are available (8001, 5173)
3. Ensure Python 3.11+ and Node.js are installed
4. Check that both backend and frontend terminals show "running" status

---

**🎓 Enjoy your AI Quiz Generator!**

Visit: **http://localhost:5173** to start generating quizzes now.
