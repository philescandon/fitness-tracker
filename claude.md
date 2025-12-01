# Claude.md - Fitness Tracker Project

## Project Overview

A personal fitness and nutrition tracking application that leverages Claude AI for natural language processing of meals and workouts.

## Architecture

- **Backend**: FastAPI (Python) - REST API with SQLite database
- **Frontend**: Streamlit (Python) - Web UI with PWA capabilities
- **AI Integration**: Claude API for parsing natural language inputs and generating insights

## Key Components

| Component | Location | Purpose |
|-----------|----------|---------|
| API Server | `backend/app/main.py` | FastAPI application entry point |
| Claude Service | `backend/app/services/claude_service.py` | AI integration for parsing and insights |
| Database Models | `backend/app/models/` | SQLite schemas and Pydantic models |
| API Routes | `backend/app/routers/` | Meals, workouts, and insights endpoints |
| Web UI | `frontend/app.py` | Streamlit dashboard |

## Configuration

- Requires `ANTHROPIC_API_KEY` in `.env` file
- Backend runs on port 8000
- Frontend runs on port 8501

## Development Commands

```bash
# Backend
cd backend && uvicorn app.main:app --reload

# Frontend
cd frontend && streamlit run app.py
```

## README Review Notes

The README is well-structured and provides:
- Clear feature descriptions
- Complete project structure diagram
- Step-by-step setup instructions for Windows
- API endpoint documentation table
- PWA installation guide for iOS
- Production deployment considerations

### Suggestions for README Improvement

1. **Missing `.env.example`**: The setup references `cp .env.example .env` but only `.env` exists in the project
2. **Cross-platform support**: Only Windows activation command shown (`venv\Scripts\activate`); could add Unix variant (`source venv/bin/activate`)
3. **Prerequisites**: Could list Python version requirements
4. **Testing**: No test instructions or test files present
5. **Data folder**: Mentioned in structure but not present (created automatically is noted, which is good)
