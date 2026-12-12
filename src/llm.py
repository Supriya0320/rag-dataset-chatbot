"""Step 7: LLM integration (Ollama, Hugging Face or Groq). Keys come from the environment only."""
import json
import os
import urllib.request

from dotenv import load_dotenv

load_dotenv()

FALLBACK = "I could not find this information in the provided dataset."

SYSTEM_PROMPT = f"""You are a question-answering assistant for a dataset.
Answer using only the retrieved context. If the context does not contain the answer, say exactly: "{FALLBACK}"
Do not use general knowledge. Do not assume or invent facts. Keep the answer short and clear."""


class LLMError(Exception):
    pass


def _messages(question, context_docs):
    context = "\n".join(f"[{d['id']}] {d['text']}" for d in context_docs)
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}\n\nAnswer:"},
    ]


def _real(value: str) -> bool:
    return bool(value) and not value.startswith("your_") and not value.startswith("hf_your")


def _ollama(messages) -> str:
    body = json.dumps({
        "model": os.getenv("OLLAMA_MODEL", "llama3.2:3b"),
        "messages": messages,
        "stream": False,
        "options": {"temperature": 0},
    }).encode()
    req = urllib.request.Request(
        os.getenv("OLLAMA_URL", "http://localhost:11434") + "/api/chat",
        data=body, headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            return json.loads(r.read())["message"]["content"].strip()
    except Exception as e:
        raise LLMError(
            f"Ollama request failed: {e}. Is Ollama running and the model pulled "
            f"(ollama pull {os.getenv('OLLAMA_MODEL', 'llama3.2:3b')})?"
        ) from e


def generate_answer(question: str, context_docs: list[dict]) -> str:
    messages = _messages(question, context_docs)
    provider = os.getenv("LLM_PROVIDER", "").lower()
    groq_key = os.getenv("GROQ_API_KEY", "").strip()
    hf_token = os.getenv("HF_TOKEN", "").strip()

    if provider == "ollama":
        return _ollama(messages)

    try:
        if provider == "groq" or (provider == "" and _real(groq_key)):
            from groq import Groq
            resp = Groq(api_key=groq_key).chat.completions.create(
                model=os.getenv("GROQ_MODEL", "llama-3.1-8b-instant"),
                temperature=0, max_tokens=300, messages=messages,
            )
            return resp.choices[0].message.content.strip()

        if provider == "huggingface" or (provider == "" and _real(hf_token)):
            from huggingface_hub import InferenceClient
            resp = InferenceClient(api_key=hf_token).chat_completion(
                model=os.getenv("HF_MODEL", "openai/gpt-oss-20b"),
                temperature=0, max_tokens=300, messages=messages,
            )
            return resp.choices[0].message.content.strip()
    except Exception as e:
        raise LLMError(f"LLM request failed: {e}") from e

    raise LLMError("No LLM configured. Pick a provider in the sidebar.")