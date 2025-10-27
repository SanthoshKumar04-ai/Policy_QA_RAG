# src/app_streamlit.py
import sys
import os

# ✅ Ensure project root is accessible
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from src.rag_pipeline import answer_query

# 🎨 Streamlit Page Configuration
st.set_page_config(
    page_title="Policy Q&A Agent",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# 🌈 Modern CSS Design — elegant, futuristic, and production ready
st.markdown(
    """
    <style>
        /* Base Theme */
        html, body, [class*="stApp"] {
            background-color: #0f172a;
            font-family: "Segoe UI", "Roboto", sans-serif;
            color: #f8fafc;
        }

        /* Title & Subtitle */
        .title {
            text-align: center;
            font-size: 2.6rem;
            font-weight: 800;
            color: #38bdf8;
            letter-spacing: 0.5px;
            margin-bottom: 0.3rem;
        }
        .subtitle {
            text-align: center;
            font-size: 1.1rem;
            color: #cbd5e1;
            margin-bottom: 2.5rem;
        }

        /* Input Field */
        .stTextInput > div > div > input {
            background-color: #1e293b !important;
            color: #f8fafc !important;
            border: 2px solid #38bdf8 !important;
            border-radius: 12px;
            padding: 10px;
            font-size: 1rem;
            box-shadow: 0 0 8px rgba(56,189,248,0.4);
        }

        /* Button Styling */
        div.stButton > button {
            background: linear-gradient(90deg, #0ea5e9, #38bdf8);
            color: white;
            border: none;
            border-radius: 10px;
            font-size: 1.05rem;
            font-weight: 600;
            padding: 0.7rem 1.8rem;
            transition: 0.3s ease;
            box-shadow: 0 4px 12px rgba(14,165,233,0.3);
        }
        div.stButton > button:hover {
            transform: scale(1.06);
            background: linear-gradient(90deg, #38bdf8, #0ea5e9);
            box-shadow: 0 6px 16px rgba(56,189,248,0.5);
        }

        /* Answer Box */
        .answer-box {
            background: rgba(30, 41, 59, 0.9);
            border-left: 6px solid #38bdf8;
            border-radius: 12px;
            padding: 1.5rem;
            margin-top: 1.8rem;
            box-shadow: 0 4px 15px rgba(56,189,248,0.3);
            color: #f1f5f9;
            animation: fadeIn 0.6s ease-in-out;
        }

        /* Spinner & Subtle Glow */
        .stSpinner > div > div {
            border-top-color: #38bdf8 !important;
        }

        /* Subtle Animation */
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }

        /* Footer */
        .footer {
            text-align: center;
            margin-top: 3rem;
            color: #64748b;
            font-size: 0.9rem;
        }
        .footer a {
            color: #38bdf8;
            text-decoration: none;
        }
        .footer a:hover {
            text-decoration: underline;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# 🏷️ Header Section
st.markdown('<div class="title">🤖 Policy Q&A Agent</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Ask any insurance-related question — your intelligent assistant retrieves answers from policy documents using RAG.</div>',
    unsafe_allow_html=True,
)

# ✍️ Input Section
st.markdown("### 💬 Ask Your Question")
user_question = st.text_input(
    "",
    placeholder="e.g., What is the claim settlement process for health insurance?",
)

# 🚀 Ask Button
if st.button("🔍 Ask Agent"):
    if user_question.strip():
        with st.spinner("🧠 Retrieving relevant policy context and generating answer..."):
            try:
                answer = answer_query(user_question)
                st.markdown('<div class="answer-box">', unsafe_allow_html=True)
                st.markdown("### ✅ Answer:")
                st.write(answer)
                st.markdown("</div>", unsafe_allow_html=True)
            except Exception as e:
                st.error(f"⚠️ Error: {e}")
    else:
        st.warning("Please enter a question before asking the agent.")

# 👣 Footer
st.markdown(
    """
    <div class="footer">
        ⚡ Powered by <strong>Retrieval-Augmented Generation (RAG)</strong> | 
        Developed by <a href="#">Policy AI Labs</a>
    </div>
    """,
    unsafe_allow_html=True,
)
