# Fitness Tracker

A personal fitness and nutrition tracking app powered by Claude AI.

## Features

- **Natural Language Logging**: Describe meals and workouts in plain English
- **AI-Powered Parsing**: Claude estimates calories, macros, and exercise data
- **Weekly Insights**: Get AI-generated summaries of your progress
- **Ask Questions**: Query your fitness data conversationally

## Project Structure

```
fitness-tracker/
├── backend/
│   ├── app/
│   │   ├── main.py           # FastAPI application
│   │   ├── config.py         # Configuration
│   │   ├── models/           # Database & Pydantic schemas
│   │   ├── routers/          # API endpoints
│   │   └── services/         # Claude AI integration
│   └── requirements.txt
├── frontend/
│   ├── app.py                # Streamlit application
│   └── requirements.txt
├── data/                     # SQLite database (created automatically)
└── .env                      # Your API keys (create from .env.example)
```

## Setup

### 1. Create Environment File

```bash
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
```

### 2. Install Dependencies

```bash
# Backend
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt

# Frontend (new terminal)
cd frontend
pip install -r requirements.txt
```

### 3. Run the Application

**Terminal 1 - Backend API:**
```bash
cd backend
venv\Scripts\activate
uvicorn app.main:app --reload
```

**Terminal 2 - Frontend:**
```bash
cd frontend
streamlit run app.py
```

### 4. Access the App

- Frontend: http://localhost:8501
- API Docs: http://localhost:8000/docs

## PWA Installation (iOS)

1. Open the Streamlit URL in Safari on your iPhone
2. Tap the Share button
3. Select "Add to Home Screen"
4. The app will work like a native app

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/meals` | GET/POST | List or create meals |
| `/api/workouts` | GET/POST | List or create workouts |
| `/api/insights/analyze` | POST | Get AI analysis |
| `/api/insights/weekly-summary` | GET | Weekly report |

## Hosting on Your Website

For production deployment:

1. Run the backend with gunicorn behind nginx
2. Configure HTTPS (required for PWA features)
3. Update `API_BASE_URL` in frontend/app.py to your domain
4. Consider using streamlit-authenticator for user auth
