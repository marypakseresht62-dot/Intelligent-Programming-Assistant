import streamlit as st
import dotenv
from agent import build_agent
from chat import chat
from middleware.context import get_context

dotenv.load_dotenv()

st.set_page_config(page_title="Intelligent Programming Assistant", page_icon="🎓")
st.title("🎓 Intelligent Programming Assistant")

agent = build_agent()

if "messages" not in st.session_state:
    st.session_state["messages"] = []

if "thread_id" not in st.session_state:
    st.session_state["thread_id"] = "student_1"

# Sidebar: show student context
with st.sidebar:
    st.header("Student's Profile")
    thread_id = st.session_state["thread_id"]
    ctx = get_context(thread_id)
    st.write(f"**Level: ** {ctx.level}")
    st.write(f"**Technologies** {', '.join(ctx.technologies) or 'Not Defined'}")
    st.write(f"**Covered Topics:** {', '.join(ctx.studied_topics[-5:]) or 'ٔNone'}")

    st.divider()
    st.markdown("**Some sample questions**")
    st.code("Generate a quiz about React Hooks")
    st.code("Generate a FastAPI CRUD example")
    st.code("Create a roadmap for Backend Developer")
    st.code("Review github rep")

# Chat history
for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input
if prompt := st.chat_input("answer your question..."):
    st.session_state["messages"].append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = chat(
                    agent=agent,
                    user_message=prompt,
                    thread_id=st.session_state["thread_id"],
                    message_history=st.session_state["messages"][:-1],
                )
            except Exception as e:
                response = f"⚠️ ERROR: {str(e)}"
        st.markdown(response)

    st.session_state["messages"].append({"role": "assistant", "content": response})
    st.rerun()
