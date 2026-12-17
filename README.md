# PlacementAI 2.0 – AI-Powered Placement Preparation System

PlacementAI is a Flask-based web application designed to help students prepare for campus placements through aptitude practice, Python and SQL exercises, interview preparation, mock interviews, and progress tracking.

Version 2.0 introduces a LangGraph-based AI workflow for resume skill analysis, job-role skill gap identification, and personalized study planning.

## Features

### Placement Preparation
- **User Authentication:** Student registration, login, logout, and role-based access.
- **Aptitude Practice:** Timed quizzes covering quantitative, logical, and verbal aptitude, with saved results and answer reviews.
- **SQL Practice Lab:** Practice SQL SELECT queries against a separate read-only database with automatic answer checking.
- **Python Practice:** Output prediction, fill-in-the-blank, and multiple-choice questions.
- **Interview Preparation:** Technical and HR questions with key concepts, sample answers, and personal answer management.
- **AI Mock Interview:** Topic-based mock interviews with feedback on correctness, clarity, and completeness, sample answers, and optional follow-up questions.
- **Progress Tracking:** Subject-wise accuracy, quiz trends, practice history, incorrect answers, and interview history.
- **Admin Dashboard:** Manage aptitude and interview question banks.

### PlacementAI 2.0 – AI Workflow
- **Resume Analysis:** Extracts technical skills from resume text.
- **Skill Gap Analysis:** Compares extracted skills with the requirements of a selected job role.
- **Personalized Study Planner:** Generates a study plan based on identified skill gaps and available study time.
- **LangGraph Orchestration:** Connects the resume analyzer, skill gap agent, and study planner into a sequential workflow.

Note: The new AI workflow is currently implemented and tested as a backend pipeline. It is not yet presented as a fully integrated student-facing feature.

## Technology Stack

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS, JavaScript, Bootstrap
- **Database:** SQLite
- **AI Workflow:** LangGraph, LangChain Core, Pydantic
- **Testing:** Pytest

## Project Structure

```text
AI Placement/
├── app/
│   ├── ai_engine/
│   │   ├── orchestrator.py
│   │   ├── resume_analyzer.py
│   │   ├── skill_gap_agent.py
│   │   ├── state.py
│   │   └── study_planner.py
│   ├── templates/
│   ├── static/
│   ├── auth.py
│   ├── aptitude.py
│   ├── sql_lab.py
│   ├── python_lab.py
│   ├── interview.py
│   ├── progress.py
│   ├── admin.py
│   └── llm.py
├── tests/
├── instance/
├── config.py
├── run.py
└── requirements.txt
```

## Setup on Windows

Requires Python 3.11 or newer.

```powershell
git clone https://github.com/taqdeesshaikh29/placement-ai.git
cd placement-ai

python -m venv venv
venv\Scripts\Activate.ps1

pip install -r requirements.txt
Copy-Item .env.example .env
```

If virtual environment activation is blocked:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## Configuration

Configure environment variables in `.env`.

| Variable | Purpose |
|---|---|
| SECRET_KEY | Application session security |
| APP_ENV | Development or production environment |
| LLM_API_KEY | Optional API key for AI mock interviews |
| LLM_PROVIDER | Anthropic or OpenAI-compatible provider |
| LLM_MODEL | Optional model override |
| LLM_BASE_URL | Optional API endpoint override |

Never commit your actual `.env` file or API keys.

When no AI API key is configured, the mock interview uses a clearly labelled fallback mode.

## Run the Application

```powershell
python run.py
```

Open http://127.0.0.1:5000 in your browser.

## Run Tests

```powershell
python -m pytest -v
```

The test suite includes application functionality, authorization, mock interview behaviour, and AI workflow tests.

## Future Enhancements

- Integrate the new AI workflow into the student dashboard.
- Add resume upload and analysis through the application interface.
- Expand supported job roles and skill requirements.
- Enhance personalized placement preparation.