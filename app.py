import streamlit as st
from agent import ask_agent

# 1. Page Configuration
st.set_page_config(
    page_title="Ayyoon AI Assistant",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="expanded"
)

# 2. Custom CSS for Sleek, Compact & Sharp UI
st.markdown("""
    <style>
    /* Hide default Streamlit top header & footer */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Main App Background & Tighter Container */
    .stApp {
        background-color: #09090b;
        color: #fafafa;
    }
    .block-container {
        padding-top: 2rem;
        padding-bottom: 4rem;
        max-width: 780px;
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #111113;
        border-right: 1px solid #27272a;
    }

    /* Sleek, Compact Hero Banner */
    .hero-box {
        background: linear-gradient(145deg, #16161b 0%, #101014 100%);
        padding: 1.25rem 1.5rem;
        border-radius: 12px;
        border: 1px solid #2e2e36;
        border-left: 4px solid #6366f1;
        margin-bottom: 1.25rem;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.35);
    }
    .hero-title {
        font-size: 1.55rem;
        font-weight: 700;
        letter-spacing: -0.02em;
        color: #f4f4f5;
        margin-bottom: 0.25rem;
    }
    .hero-accent {
        background: linear-gradient(90deg, #818cf8, #c084fc);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .hero-subtitle {
        color: #a1a1aa;
        font-size: 0.92rem;
        margin: 0;
    }

    /* Compact Starter Prompt & Sidebar Buttons */
    div.stButton > button {
        width: 100%;
        background-color: #15151a;
        color: #e4e4e7;
        border-radius: 8px;
        border: 1px solid #2e2e36;
        padding: 0.45rem 0.75rem;
        font-size: 0.85rem;
        min-height: 38px;
        text-align: left;
        transition: all 0.18s ease;
    }
    div.stButton > button:hover {
        background-color: #1e1e26;
        border-color: #6366f1;
        color: #ffffff;
        transform: translateY(-1px);
    }

    /* Clean, Compact Chat Message Containers */
    div[data-testid="stChatMessage"] {
        background-color: #131317;
        border: 1px solid #26262e;
        border-radius: 10px;
        padding: 0.75rem 1rem;
        margin-bottom: 0.6rem;
    }
    </style>
""", unsafe_allow_html=True)

# 3. Initialize Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

# 4. Website Sidebar
with st.sidebar:
    st.markdown("## 🤖 Ayyoon AI")
    st.caption("Multilingual Smart Assistant")
    st.divider()

    if st.button("➕ Start New Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("### ✨ Capabilities")
    st.markdown("""
    - 🌤️ **Live Weather** updates
    - 🔍 **Web Search** & latest news
    - 🌍 **Multilingual** (English, Urdu, Roman Urdu, Pashto & more)
    """)

    st.divider()
    st.caption("Built with LangChain & Gemini • By Ayyoon")

# 5. Compact Hero Header
st.markdown("""
    <div class="hero-box">
        <div class="hero-title">🤖 <span class="hero-accent">Ayyoon AI</span> Assistant</div>
        <p class="hero-subtitle">An AI-powered multilingual assistant delivering real-time web intelligence and instant answers.</p>
    </div>
""", unsafe_allow_html=True)

# 6. Starter Suggestion Pills
selected_prompt = None
if len(st.session_state.messages) == 0:
    st.caption("💡 TRY ASKING")
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("🌤️ Weather in Abbottabad"):
            selected_prompt = "What is the weather in Abbottabad right now?"
    with col2:
        if st.button("📰 Latest AI news"):
            selected_prompt = "What are the latest AI news today?"
    with col3:
        if st.button("🇵🇰 Urdu me taaruf"):
            selected_prompt = "Urdu me apna mukhtasir taaruf karwao"

# 7. Render Chat History
for msg in st.session_state.messages:
    avatar = "🧑‍💻" if msg["role"] == "user" else "🤖"
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])

# 8. Handle User Input
user_input = st.chat_input("Type your message in English, Urdu, Pashto...")
prompt = selected_prompt or user_input

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(prompt)

    with st.chat_message("assistant", avatar="🤖"):
        status_box = st.status("Thinking...", expanded=True)
        answer = ask_agent(
            prompt,
            chat_history=st.session_state.messages,
            status_callback=lambda msg: status_box.write(msg)
        )
        status_box.update(label="Done", state="complete", expanded=False)
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
    if selected_prompt:
        st.rerun()
