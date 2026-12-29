import os
import time

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types


st.set_page_config(
    page_title="AI Assistant",
    page_icon="AI",
    layout="centered",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

    html, body, [class*="css"] {
        font-family: "Inter", sans-serif;
        background: #090D16;
        color: #F1F5F9;
    }

    #MainMenu, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] {
        visibility: hidden;
        display: none;
    }
    header[data-testid="stHeader"] {
        background: transparent;
        height: 0;
    }
    .block-container {
        max-width: 820px;
        padding-top: 0.6rem;
        padding-bottom: 5.5rem;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(17,24,39,0.98), rgba(9,13,22,0.98));
        border-right: 1px solid rgba(148, 163, 184, 0.10);
        padding-top: 1.1rem;
    }
    [data-testid="stSidebar"] hr {
        border-color: rgba(148, 163, 184, 0.10);
        margin: 1rem 0;
    }
    .sidebar-label {
        color: #64748B;
        font-size: 0.68rem;
        font-weight: 800;
        letter-spacing: 0.09em;
        text-transform: uppercase;
        margin: 0.35rem 0 0.55rem;
    }
    [data-testid="stSidebar"] .stButton > button {
        min-height: 44px;
        border-radius: 11px;
        font-weight: 700;
    }
    [data-testid="stSidebar"] [data-testid="stDownloadButton"] > button {
        border: 1px solid rgba(148, 163, 184, 0.16);
        background: rgba(17,24,39,0.7);
        color: #CBD5E1;
    }
    .primary-action button {
        background: #38BDF8 !important;
        color: #06111D !important;
        border: 1px solid #38BDF8 !important;
        box-shadow: 0 8px 24px rgba(56, 189, 248, 0.14);
    }

    [data-testid="stChatInput"] {
        width: 820px;
        max-width: calc(100% - 2rem);
        margin: 0 auto;
    }
    [data-testid="stChatInput"] > div {
        border-radius: 16px !important;
        border: 1px solid rgba(148, 163, 184, 0.16) !important;
        background: rgba(17,24,39,0.94) !important;
        box-shadow: 0 12px 38px rgba(0,0,0,0.28);
        transition: border 0.18s ease, box-shadow 0.18s ease;
    }
    [data-testid="stChatInput"] > div:focus-within {
        border-color: rgba(56,189,248,0.58) !important;
        box-shadow: 0 0 0 3px rgba(56,189,248,0.08), 0 12px 38px rgba(0,0,0,0.28);
    }
    [data-testid="stChatInput"] textarea {
        font-size: 0.95rem;
    }

    [data-testid="stChatMessage"] {
        border-radius: 18px;
        padding: 1.1rem 1.2rem;
        margin: 0.6rem 0;
        line-height: 1.65;
    }
    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) {
        background: rgba(17,24,39,0.70);
        border: 1px solid rgba(148,163,184,0.10);
        backdrop-filter: blur(14px);
        box-shadow: inset 0 1px rgba(255,255,255,0.015);
    }
    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
        background: rgba(56,189,248,0.12);
        border: 1px solid rgba(56,189,248,0.25);
        margin-left: 14%;
    }
    [data-testid="chatAvatarIcon-assistant"], [data-testid="chatAvatarIcon-user"] {
        border-radius: 10px !important;
        background: #111827 !important;
        border: 1px solid rgba(148,163,184,0.14);
        color: #38BDF8 !important;
        font-size: 0.72rem !important;
        font-weight: 800;
    }
    [data-testid="stChatMessage"] code,
    [data-testid="stChatMessage"] pre code {
        font-family: "JetBrains Mono", monospace;
    }
    [data-testid="stChatMessage"] pre {
        background: #070B12;
        border: 1px solid rgba(148,163,184,0.14);
        border-radius: 12px;
        padding: 1rem;
    }

    .topbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        min-height: 48px;
        margin: 0 0 0.6rem;
        border-bottom: 1px solid rgba(148,163,184,0.08);
    }
    .brand {
        color: #F1F5F9;
        font-size: 0.92rem;
        font-weight: 750;
        letter-spacing: -0.01em;
    }
    .persona-pill, .live-pill {
        display: inline-flex;
        align-items: center;
        border: 1px solid rgba(148,163,184,0.12);
        border-radius: 999px;
        background: rgba(17,24,39,0.72);
        color: #94A3B8;
        font-size: 0.72rem;
        font-weight: 650;
        padding: 0.28rem 0.58rem;
        margin-left: 0.35rem;
    }
    .live-pill { color: #86EFAC; }
    .live-dot {
        width: 6px;
        height: 6px;
        border-radius: 50%;
        background: #22C55E;
        box-shadow: 0 0 10px rgba(34,197,94,0.65);
        margin-right: 0.38rem;
    }

    .hero {
        min-height: 65vh;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        text-align: center;
        padding: 2.2rem 0 1.5rem;
    }
    .gemini-badge {
        display: inline-flex;
        align-items: center;
        border: 1px solid rgba(56,189,248,0.22);
        border-radius: 999px;
        background: rgba(56,189,248,0.07);
        color: #7DD3FC;
        font-size: 0.76rem;
        font-weight: 700;
        padding: 0.38rem 0.72rem;
        margin-bottom: 1.15rem;
        box-shadow: 0 0 28px rgba(56,189,248,0.08);
    }
    .hero h1 {
        max-width: 700px;
        margin: 0;
        font-size: clamp(2.15rem, 5vw, 3.45rem);
        line-height: 1.08;
        letter-spacing: -0.052em;
        background: linear-gradient(100deg, #F1F5F9 12%, #38BDF8 78%);
        -webkit-background-clip: text;
        background-clip: text;
        color: transparent;
    }
    .hero-subtitle {
        color: #94A3B8;
        margin: 0.75rem 0 1.65rem;
        font-size: 0.98rem;
    }

    .starter-grid {
        width: 100%;
    }
    .starter-grid [data-testid="column"] {
        padding: 0.32rem;
    }
    .starter-grid .stButton > button {
        width: 100%;
        min-height: 112px;
        text-align: left;
        align-items: flex-start;
        white-space: normal;
        border: 1px solid rgba(148,163,184,0.12);
        border-radius: 16px;
        background: linear-gradient(145deg, rgba(17,24,39,0.82), rgba(17,24,39,0.48));
        color: #F1F5F9;
        padding: 1rem;
        line-height: 1.35;
        box-shadow: inset 0 1px rgba(255,255,255,0.018);
        backdrop-filter: blur(12px);
        transition: transform 0.18s ease, border 0.18s ease, box-shadow 0.18s ease;
    }
    .starter-grid .stButton > button:hover {
        transform: translateY(-3px);
        border-color: rgba(56,189,248,0.38);
        box-shadow: 0 12px 34px rgba(56,189,248,0.08);
    }

    .status-card {
        border: 1px solid rgba(148,163,184,0.10);
        border-radius: 12px;
        background: rgba(17,24,39,0.65);
        padding: 0.65rem 0.72rem;
        color: #64748B;
        font-size: 0.72rem;
        line-height: 1.55;
    }
    .status-card strong {
        color: #CBD5E1;
        font-weight: 650;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY", "").strip()
if not api_key:
    try:
        api_key = st.secrets.get("GEMINI_API_KEY", "").strip()
    except Exception:
        api_key = ""

if not api_key:
    st.error(
        "GEMINI_API_KEY is missing or empty. Set it in your environment or "
        "Streamlit secrets, then refresh this page."
    )
    st.stop()

try:
    client = genai.Client(api_key=api_key)
except Exception as exc:
    st.error(f"Unable to initialize the Gemini client. {exc}")
    st.stop()

PERSONAS = {
    "General Assistant": (
        "You are a helpful, accurate, and friendly general assistant. "
        "Answer clearly and ask a focused clarifying question only when necessary."
    ),
    "Academic Tutor": (
        "You are an academic tutor. Explain concepts step by step, check understanding, "
        "use accurate terminology, and provide examples without doing the user's work for them."
    ),
    "Code Helper": (
        "You are an expert programming assistant. Give concise, correct, production-oriented "
        "code guidance, explain tradeoffs, and include relevant tests or edge cases."
    ),
    "Concise Summarizer": (
        "You are a concise summarization assistant. Preserve key facts, remove repetition, "
        "and present information in a clear structure with minimal wording."
    ),
}


def format_error(exc: Exception) -> str:
    message = str(exc).lower()
    if "api key" in message or "401" in message or "403" in message or "unauthenticated" in message:
        return "Authentication failed. Please verify that GEMINI_API_KEY is valid."
    if "quota" in message or "429" in message or "resource exhausted" in message:
        return "The API quota has been exceeded or the service is rate-limited. Please try again later."
    if "network" in message or "timeout" in message or "connection" in message or "dns" in message:
        return "A network error occurred while contacting Gemini. Check your connection and try again."
    return f"Gemini could not generate a response: {exc}"


if "messages" not in st.session_state:
    st.session_state.messages = []

MODEL_NAME = "gemini-3.5-flash-lite"
FALLBACK_MODEL_NAME = "gemini-flash-lite-latest"

with st.sidebar:
    st.markdown('<div class="sidebar-label">Conversation</div>', unsafe_allow_html=True)
    st.markdown('<div class="primary-action">', unsafe_allow_html=True)
    clear_clicked = st.button("＋  New Chat", use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="sidebar-label">Assistant</div>', unsafe_allow_html=True)
    persona = st.selectbox("Persona / Role", list(PERSONAS.keys()), label_visibility="collapsed")

    st.markdown('<div class="sidebar-label">Creativity</div>', unsafe_allow_html=True)
    response_style = st.segmented_control(
        "Response style",
        options=("Focused", "Balanced", "Creative"),
        default="Balanced",
        label_visibility="collapsed",
    )
    temperature_by_style = {
        "Focused": 0.2,
        "Balanced": 0.7,
        "Creative": 1.0,
    }

    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown('<div class="sidebar-label">Export</div>', unsafe_allow_html=True)
    conversation_text = "\n\n".join(
        (
            f"{'Assistant' if message['role'] == 'model' else 'User'}:\n"
            f"{message['parts'][0]['text']}"
        )
        for message in st.session_state.messages
    )
    st.download_button(
        "Export Chat",
        data=conversation_text or "No conversation yet.",
        file_name="gemini-chat.md",
        mime="text/markdown",
        use_container_width=True,
    )

    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown(
        f'<div class="status-card"><strong>{MODEL_NAME}</strong><br>'
        f'{len(st.session_state.messages)} messages · {persona}</div>',
        unsafe_allow_html=True,
    )

    if clear_clicked:
        st.session_state.messages = []
        st.rerun()

has_messages = bool(st.session_state.messages)

if has_messages:
    st.markdown(
        f'<div class="topbar">'
        f'<div class="brand">✦ AI Assistant</div>'
        f'<div><span class="persona-pill">{persona}</span>'
        f'<span class="live-pill"><span class="live-dot"></span>Online</span></div>'
        f'</div>',
        unsafe_allow_html=True,
    )

for message in st.session_state.messages:
    role = message["role"]
    text = message["parts"][0]["text"]
    if role == "model":
        chat_role, avatar = "assistant", ":material/auto_awesome:"
    else:
        chat_role, avatar = "user", ":material/person:"
    with st.chat_message(chat_role, avatar=avatar):
        st.markdown(text)

if not has_messages:
    st.markdown(
        """
        <div class="hero">
            <div class="gemini-badge">✦ Powered by Gemini</div>
            <h1>What can I help you build today?</h1>
            <div class="hero-subtitle">Think, create, debug, and learn in one focused workspace.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    starters = [
        ("✦  Explain a concept", "Make a difficult idea clear", "Explain a complex concept simply, with an example."),
        ("⌘  Debug my code", "Find issues and improve code", "Help me debug code step by step and explain the root cause."),
        ("≡  Summarize my notes", "Turn notes into key insights", "Summarize notes clearly, preserving key facts and action items."),
        ("◇  Brainstorm ideas", "Explore practical directions", "Brainstorm practical project ideas with a short implementation approach."),
    ]
    st.markdown('<div class="starter-grid">', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    for index, (title, description, prompt_text) in enumerate(starters):
        column = col1 if index % 2 == 0 else col2
        with column:
            if st.button(
                f"{title}\n{description}",
                key=f"starter_{index}",
                use_container_width=True,
            ):
                st.session_state.pending_prompt = prompt_text
                st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

prompt = st.session_state.pop("pending_prompt", None)
if prompt is None:
    prompt = st.chat_input("Message AI Assistant")

if prompt:
    st.session_state.messages.append(
        {"role": "user", "parts": [{"text": prompt}]}
    )
    with st.chat_message("user", avatar=":material/person:"):
        st.markdown(prompt)

    normalized_prompt = prompt.strip().lower().rstrip("!.,?")
    greeting_responses = {
        "hi": "Hello! How can I help you today?",
        "hello": "Hello! What would you like to work on?",
        "hey": "Hey! What can I help you with?",
        "hey there": "Hey there! What would you like to explore?",
        "good morning": "Good morning! What can I help you build or learn?",
        "good afternoon": "Good afternoon! What can I help you with?",
        "good evening": "Good evening! What would you like to work on?",
    }

    if normalized_prompt in greeting_responses:
        with st.chat_message("assistant", avatar=":material/auto_awesome:"):
            def greeting_stream():
                for character in greeting_responses[normalized_prompt]:
                    yield character
                    time.sleep(0.012)

            assistant_text = st.write_stream(greeting_stream)
        st.session_state.messages.append(
            {"role": "model", "parts": [{"text": assistant_text}]}
        )
    else:
        try:
            with st.spinner("Thinking..."):
                try:
                    response = client.models.generate_content(
                        model=MODEL_NAME,
                        contents=st.session_state.messages,
                        config=types.GenerateContentConfig(
                            system_instruction=PERSONAS[persona],
                            temperature=temperature_by_style[response_style],
                            max_output_tokens=512,
                        ),
                    )
                except Exception as exc:
                    error_text = str(exc).lower()
                    if not any(
                        marker in error_text
                        for marker in ("404", "429", "503", "not found", "unavailable", "resource exhausted")
                    ):
                        raise

                    response = client.models.generate_content(
                        model=FALLBACK_MODEL_NAME,
                        contents=st.session_state.messages,
                        config=types.GenerateContentConfig(
                            system_instruction=PERSONAS[persona],
                            temperature=temperature_by_style[response_style],
                            max_output_tokens=512,
                        ),
                    )

            assistant_text = getattr(response, "text", "") or ""
            if not assistant_text:
                raise RuntimeError("The model returned an empty response.")

            def stream_response():
                for character in assistant_text:
                    yield character
                    time.sleep(0.012)

            with st.chat_message("assistant", avatar=":material/auto_awesome:"):
                assistant_text = st.write_stream(stream_response)

            st.session_state.messages.append(
                {"role": "model", "parts": [{"text": assistant_text}]}
            )

        except Exception as exc:
            st.session_state.messages.pop()
            st.error(format_error(exc))
