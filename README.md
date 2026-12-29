# Gemini AI Assistant

A multi-turn Streamlit chatbot powered by Google's Gemini API through the official `google-genai` SDK.

## Architecture

- `app.py` provides the Streamlit interface, persona system instructions, chat state, and Gemini API integration.
- `test_key.py` performs a standalone API-key and model connectivity check.
- `.env` stores the Gemini API key locally and is excluded from Git.
- `st.session_state.messages` stores full `role` and `parts` conversation history for each browser session.

## Setup

```powershell
cd "C:\Users\kunda\Documents\AI CHATBOT"
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Create or confirm `.env` in the project root:

```text
GEMINI_API_KEY=your_api_key_here
```

## Verification

```powershell
python test_key.py
```

## Run the App

```powershell
streamlit run app.py
```

Then open the local URL displayed by Streamlit.
