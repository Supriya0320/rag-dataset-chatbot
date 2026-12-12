"""Step 9: Streamlit chat interface. Run: python -m streamlit run app.py"""
import os

import streamlit as st

from src.chatbot import RAGChatbot

DATASET = "data/college_faq.csv"

st.set_page_config(page_title="RAG Dataset Chatbot", page_icon="🎓")
st.title("🎓 College FAQ Chatbot")
st.caption("Answers come only from the supplied dataset (RAG: FAISS + Sentence Transformers + LLM).")

# On Streamlit Cloud, copy the secret into the environment (no secrets file locally)
try:
    if "GROQ_API_KEY" in st.secrets:
        os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
except Exception:
    pass


@st.cache_resource(show_spinner="Loading dataset and building index...")
def get_bot():
    return RAGChatbot(DATASET)


bot = get_bot()

with st.sidebar:
    st.header("Settings")
    options = ["Ollama (local)", "Hugging Face", "Groq"]
    default_index = 2 if os.getenv("GROQ_API_KEY") else 0
    provider = st.selectbox("LLM provider", options, index=default_index)

    if provider == "Ollama (local)":
        os.environ["LLM_PROVIDER"] = "ollama"
        os.environ["OLLAMA_MODEL"] = st.text_input("Ollama model", "llama3.2:3b").strip()
    elif provider == "Hugging Face":
        os.environ["LLM_PROVIDER"] = "huggingface"
        tok = st.text_input("Hugging Face token", type="password")
        if tok.strip():
            os.environ["HF_TOKEN"] = tok.strip()
        os.environ["HF_MODEL"] = st.text_input("Hugging Face model", "openai/gpt-oss-20b").strip()
    else:
        os.environ["LLM_PROVIDER"] = "groq"
        key = st.text_input("Groq API key (optional if set in secrets)", type="password")
        if key.strip():
            os.environ["GROQ_API_KEY"] = key.strip()

    k = st.slider("Top-k records", 1, 5, 3)
    threshold = st.slider("Similarity threshold", 0.0, 0.9, 0.35, 0.05)
    show_sources = st.checkbox("Show retrieved sources", True)
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []


def render_sources(sources):
    with st.expander("Retrieved sources"):
        for s in sources:
            st.markdown(f"**Record {s['id']}** (score {s['score']:.2f})  \n{s['text']}")


for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])
        if show_sources and m.get("sources"):
            render_sources(m["sources"])

if q := st.chat_input("Ask a question about the college..."):
    st.session_state.messages.append({"role": "user", "content": q})
    with st.chat_message("user"):
        st.markdown(q)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                res = bot.ask(q, k=k, threshold=threshold)
            except Exception as e:
                res = {"answer": f"Something went wrong: {e}", "sources": []}
        if res.get("error"):
            st.error(res["answer"])
        else:
            st.markdown(res["answer"])
        if show_sources and res["sources"]:
            render_sources(res["sources"])
    st.session_state.messages.append(
        {"role": "assistant", "content": res["answer"], "sources": res["sources"]}
    )