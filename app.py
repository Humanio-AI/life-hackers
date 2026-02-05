import streamlit as st
from openai import OpenAI

# ----------------------------
# Page config
# ----------------------------
st.set_page_config(page_title="Life Hackers Chatbot", page_icon="💡", layout="centered")

st.title("💡 Life Hackers Chatbot")
st.caption("Ask for quick, practical life hacks. (Powered by AI)")

# ----------------------------
# OpenAI client
# ----------------------------
# You will set OPENAI_API_KEY in Streamlit Secrets later
client = OpenAI(api_key=st.secrets.get("OPENAI_API_KEY", ""))

if not client.api_key:
    st.warning("OPENAI_API_KEY is not set yet. Add it in Streamlit → App → Settings → Secrets.")
    st.stop()

# ----------------------------
# Session state
# ----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "You are a helpful assistant that gives clear, safe, practical life hacks. Keep answers concise and actionable."}
    ]

# ----------------------------
# Suggested prompts (optional)
# ----------------------------
with st.expander("Try a few examples"):
    cols = st.columns(2)
    examples = [
        "Give me 5 life hacks for saving time in the morning.",
        "How do I remove a coffee stain from a white shirt?",
        "What’s a simple meal prep plan for 3 days?",
        "How can I organise cables at my desk cheaply?",
    ]
    for i, ex in enumerate(examples):
        if cols[i % 2].button(ex, use_container_width=True):
            st.session_state["prefill"] = ex

# ----------------------------
# Render chat
# ----------------------------
for msg in st.session_state.messages:
    if msg["role"] in ("user", "assistant"):
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

# ----------------------------
# Chat input
# ----------------------------
default_text = st.session_state.pop("prefill", "")
prompt = st.chat_input("Ask a life-hack question…")
if default_text and not prompt:
    prompt = default_text

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=st.session_state.messages,
                    temperature=0.6,
                )
                answer = response.choices[0].message.content
            except Exception as e:
                answer = f"Sorry — I hit an error: `{e}`"

        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})

# ----------------------------
# Sidebar controls
# ----------------------------
with st.sidebar:
    st.header("Controls")
    if st.button("🧹 Clear chat", use_container_width=True):
        st.session_state.messages = [
            {"role": "system", "content": "You are a helpful assistant that gives clear, safe, practical life hacks. Keep answers concise and actionable."}
        ]
        st.rerun()
