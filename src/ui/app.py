import sys
from pathlib import Path

# Allow imports from src/ and project root when running via streamlit.
_SRC = Path(__file__).resolve().parents[1]
_ROOT = Path(__file__).resolve().parents[2]
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import streamlit as st

from agent.agent import create_agent, invoke_agent
from repositories.fake_store_repository import FakeStoreRepository
from services.http_service import HttpService

st.set_page_config(page_title="Fake Store Assistant", page_icon="🛒")
st.title("🛒 Fake Store Assistant")


@st.cache_resource
def _build_agent():
    http_service = HttpService()
    repository = FakeStoreRepository(http_service)
    return create_agent(repository)


agent_executor = _build_agent()

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("Escribe tu pregunta aquí...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Pensando..."):
            response = invoke_agent(agent_executor, user_input)
        st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})
