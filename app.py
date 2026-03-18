
import streamlit as st
from rag_pipeline import rag

st.set_page_config(
    page_title="Arogya Suraksha AI",
    page_icon="A",  # ← Browser tab favicon
    layout="centered"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500&display=swap');

* { font-family: 'Inter', sans-serif; }
.stApp { background: #ffffff; }
#MainMenu, footer, header { visibility: hidden; }
.block-container { max-width: 720px; padding-top: 3rem; padding-bottom: 6rem; }

.top-header { text-align: center; margin-bottom: 2rem; }
.top-icon { font-size: 2.2rem; margin-bottom: 0.4rem; }
.top-title { font-size: 1.4rem; font-weight: 500; color: #111827; margin: 0; }
.top-hindi { font-size: 1rem; color: #8B1A1A; font-weight: 400; margin-top: 0.2rem; }
.top-sub { font-size: 0.83rem; color: #6b7280; margin-top: 0.3rem; }
.irdai-badge {
    display: inline-block;
    background: #f0fdf4;
    border: 1px solid #86efac;
    border-radius: 20px;
    padding: 0.2rem 0.8rem;
    font-size: 0.7rem;
    color: #166534;
    margin-top: 0.5rem;
}

.disclaimer {
    background: #fefce8;
    border: 1px solid #fde68a;
    border-radius: 8px;
    padding: 0.55rem 1rem;
    font-size: 0.76rem;
    color: #92400e;
    margin-bottom: 1.8rem;
    text-align: center;
}

.chips-label {
    font-size: 0.73rem;
    color: #9ca3af;
    margin-bottom: 0.5rem;
    text-align: center;
}

.user-bubble { display: flex; justify-content: flex-end; margin: 0.8rem 0 0.4rem 0; }
.user-bubble-inner {
    background: #1a1a1a;
    color: white;
    border-radius: 18px 18px 4px 18px;
    padding: 0.7rem 1rem;
    max-width: 75%;
    font-size: 0.88rem;
    line-height: 1.5;
}

.bot-bubble { display: flex; align-items: flex-start; gap: 0.6rem; margin: 0.4rem 0 0.8rem 0; }
.bot-avatar {
    width: 30px; height: 30px;
    background: #f0fdf4;
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-size: 0.9rem;
    flex-shrink: 0;
    margin-top: 2px;
    border: 1px solid #86efac;
}
.bot-bubble-inner {
    background: #f9fafb;
    border: 1px solid #e5e7eb;
    border-radius: 4px 18px 18px 18px;
    padding: 0.7rem 1rem;
    max-width: 82%;
    font-size: 0.88rem;
    line-height: 1.65;
    color: #111827;
}

.stButton > button {
    background: #f9fafb !important;
    color: #374151 !important;
    border: 1px solid #e5e7eb !important;
    border-radius: 20px !important;
    font-size: 0.76rem !important;
    padding: 0.35rem 0.85rem !important;
    font-weight: 400 !important;
    transition: all 0.15s !important;
}
.stButton > button:hover {
    background: #f0fdf4 !important;
    border-color: #86efac !important;
    color: #166534 !important;
}

.stChatInput > div {
    border: 1px solid #e5e7eb !important;
    border-radius: 12px !important;
    background: #ffffff !important;
    box-shadow: 0 1px 3px rgba(0,0,0,0.05) !important;
}
.stChatInput > div:focus-within { border-color: #166534 !important; }

.footer {
    text-align: center;
    color: #9ca3af;
    font-size: 0.72rem;
    margin-top: 1rem;
    padding: 0.5rem 0;
}
</style>
""", unsafe_allow_html=True)

# Header — 🌿 as logo
st.markdown("""
<div class="top-header">
    <div class="top-icon">🌿</div>
    <h1 class="top-title">Arogya Suraksha AI</h1>
    <p class="top-hindi">आरोग्य सुरक्षा बीमा सहायक</p>
    <p class="top-sub">Ask anything about your health insurance policy in India</p>
    <span class="irdai-badge">✓ IRDAI Registered • Reg. No. 158</span>
</div>
<div class="disclaimer">
    ⚠️ For informational purposes only — always consult a doctor or IRDAI-registered insurance advisor
</div>
""", unsafe_allow_html=True)

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "quick" not in st.session_state:
    st.session_state.quick = ""

# Chips
if not st.session_state.messages:
    st.markdown('<div class="chips-label">आप पूछ सकते हैं · Try asking</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("🤰 Maternity cover"):
            st.session_state.quick = "What is covered under maternity in India?"
        if st.button("🚫 Exclusions"):
            st.session_state.quick = "What is not covered in the policy?"
    with col2:
        if st.button("💳 Cashless claim"):
            st.session_state.quick = "How do I file a cashless claim?"
        if st.button("🎗️ Cancer cover"):
            st.session_state.quick = "Is cancer treatment covered?"
    with col3:
        if st.button("💰 Premium & 80D"):
            st.session_state.quick = "What is the premium and tax benefit under Section 80D?"
        if st.button("🌿 AYUSH cover"):
            st.session_state.quick = "Is Ayurvedic treatment covered under AYUSH?"
    st.markdown("<br>", unsafe_allow_html=True)

# Display history
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"""
        <div class="user-bubble">
            <div class="user-bubble-inner">{msg["content"]}</div>
        </div>""", unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="bot-bubble">
            <div class="bot-avatar">🌿</div>
            <div class="bot-bubble-inner">{msg["content"]}</div>
        </div>""", unsafe_allow_html=True)

# Handle query
def handle_query(prompt):
    st.markdown(f"""
    <div class="user-bubble">
        <div class="user-bubble-inner">{prompt}</div>
    </div>""", unsafe_allow_html=True)
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.spinner("Searching..."):
        response = rag(prompt)

    st.markdown(f"""
    <div class="bot-bubble">
        <div class="bot-avatar">🌿</div>
        <div class="bot-bubble-inner">{response}</div>
    </div>""", unsafe_allow_html=True)
    st.session_state.messages.append({"role": "assistant", "content": response})

# Quick question
if st.session_state.quick:
    q = st.session_state.quick
    st.session_state.quick = ""
    handle_query(q)
    st.rerun()

# Chat input
if prompt := st.chat_input("Apna sawaal poochein / Ask your insurance question..."):
    handle_query(prompt)
    st.rerun()

# Footer
st.markdown("""
<div class="footer">
    🌿 Arogya Suraksha AI • Powered by RAG + LangChain + Pinecone + Groq<br>
    Emergency: 1800-000-111 | IRDAI Helpline: 155255
</div>
""", unsafe_allow_html=True)