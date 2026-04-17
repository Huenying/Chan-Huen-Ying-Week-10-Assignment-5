# AI Competitive Intelligence Dashboard

## System Overview

### Problem
Business users often need fast, structured competitor intelligence but do not have time to manually collect and synthesize information.

### Workflow
1. User enters a competitor name in the dashboard.
2. User selects industry and desired insight depth.
3. Streamlit app sends inputs to an AI agent function.
4. Agent calls the DeepSeek API and generates a markdown report.
5. Dashboard displays the report with success/error feedback.

### Key Components
- `app.py`: Streamlit UI layer (input, validation, loading state, output rendering).
- `agent.py`: AI integration layer (prompt construction, DeepSeek client call, markdown response).
- `.env`: Secret/config storage for API credentials.
- `requirement.txt`: Python dependencies used by the app.

## How to Run the App

1. Open terminal in this project folder.
2. Create/activate virtual environment:
   - PowerShell: `python -m venv .venv` then `.\.venv\Scripts\Activate.ps1`
3. Install dependencies:
   - `pip install -r requirement.txt`
4. Configure API key in `.env`:
   - `DEEPSEEK_API_KEY=your_real_key_here`
   - `DEEPSEEK_API_BASE_URL=https://api.deepseek.com/v1`
5. Run Streamlit:
   - `streamlit run app.py`

## Features Implemented
- Streamlit dashboard with page config, title, description, and wide layout.
- Sidebar configuration:
  - Industry selector.
  - Number-of-insights slider.
- Main input and action:
  - Company name text input.
  - Primary analyze button.
- UX and reliability:
  - Empty-input validation.
  - Loading spinner during AI processing.
  - Success confirmation and markdown report display.
  - Friendly error handling with `.env`/API-key guidance.
- AI report generation in structured sections:
  - Company Overview
  - SWOT Analysis
  - Market Positioning
  - Actionable Recommendations

## Design Decisions
- **Separation of concerns**: UI logic in `app.py`, model/API logic in `agent.py`.
- **Environment-based secrets**: API credentials loaded from `.env` to avoid hardcoding keys.
- **Configurable analysis depth**: Slider allows control of output detail without changing code.
- **Markdown-first output**: Keeps reports readable, professional, and easy to extend.
- **Graceful degradation**: Exceptions are surfaced as clear, actionable user feedback.
