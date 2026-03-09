# AI Career Assistant

A full-stack web application that provides personalized AI-powered career guidance for B.Tech Computer Science students in India.

## Features

- **AI-Powered Career Guidance**: Uses LLM APIs to generate tailored career recommendations
- **Student Profile Input**: Collects year of study, CGPA, skills, interests, and target location
- **Structured Career Plans**: Returns 2-3 career paths with specific skills and 3-6 month action plans
- **Modern UI**: Clean Bootstrap 5 interface with mobile responsiveness
- **Data Persistence**: SQLite database to store queries for analytics

## Tech Stack

| Layer | Technology |
|-------|------------|
| Frontend | HTML5, CSS3, Bootstrap 5, Vanilla JavaScript |
| Backend | Python, FastAPI |
| Database | SQLite (via SQLAlchemy) |
| AI/LLM | OpenAI API (or compatible providers like Groq) |
| Deployment | Render / Railway (PaaS) |

## Project Structure

```
ai-career-assistant/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── database.py          # SQLAlchemy setup
│   ├── models.py            # Database models
│   ├── schemas.py           # Pydantic schemas
│   ├── llm_client.py        # LLM API client
│   └── prompts.py           # System & user prompts
├── frontend/
│   ├── index.html           # Main page
│   └── static/
│       ├── css/styles.css   # Custom styles
│       └── js/app.js        # Frontend logic
├── config.example.env       # Example environment variables
├── .gitignore               # Git ignore rules
├── requirements.txt         # Python dependencies
└── README.md                # This file
```

## Quick Start

### Prerequisites

- Python 3.8+
- LLM API Key (OpenAI, Groq, or compatible)

### 1. Clone and Navigate

```bash
cd ai-career-assistant
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

```bash
# Copy the example file
copy config.example.env .env

# Edit .env and add your API key
LLM_API_KEY=your_actual_api_key_here
```

### 5. Run the Backend

```bash
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend API docs: http://localhost:8000/docs

### 6. Serve the Frontend

Option A: Python (simplest)
```bash
cd frontend
python -m http.server 3000
```

Option B: VS Code Live Server extension

Option C: Node.js
```bash
npx serve frontend
```

Frontend: http://localhost:3000

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API info |
| GET | `/health` | Health check |
| POST | `/api/career-plan` | Generate career plan |
| GET | `/api/test-llm` | Test LLM connection |

## Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `LLM_API_KEY` | Yes | - | API key for LLM provider |
| `LLM_BASE_URL` | No | - | Custom base URL (for Groq, etc.) |
| `LLM_MODEL` | No | `gpt-3.5-turbo` | Model name |
| `DATABASE_URL` | No | `sqlite:///./career_assistant.db` | Database URL |
| `HOST` | No | `0.0.0.0` | Server host |
| `PORT` | No | `8000` | Server port |

## Security Notes

- **Never commit `.env` file** - it contains your API key
- `.env` is in `.gitignore` by default
- Use `config.example.env` as a template
- On deployment platforms, set env vars in their dashboard (not in code)

## LLM Provider Options

### OpenAI
```env
LLM_API_KEY=sk-...
LLM_MODEL=gpt-3.5-turbo
```

### Groq (Faster, Cheaper)
```env
LLM_API_KEY=gsk_...
LLM_BASE_URL=https://api.groq.com/openai/v1
LLM_MODEL=mixtral-8x7b-32768
```

Get Groq key: https://console.groq.com/

## Deployment

See Step 7 in project guide for Render/Railway deployment instructions.

## License

MIT License - Feel free to use for your portfolio and learning.
