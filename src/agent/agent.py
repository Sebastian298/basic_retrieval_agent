from langchain.agents import create_agent as create_langchain_agent
from langgraph.graph.state import CompiledStateGraph
from langchain_ollama import ChatOllama

from agent.prompt import SYSTEM_PROMPT
from agent.security.anti_injection import BLOCKED_RESPONSE, validate_input
from agent.tools.fake_store_tools import create_fake_store_tools
from config import Config
from repositories.fake_store_repository import FakeStoreRepository

import re

_GREETING_PATTERN = re.compile(
    r"^\s*("
    r"hola|hey|hi|hello|buenos\s+d[ií]as|buenas\s+tardes|buenas\s+noches"
    r"|buen\s+d[ií]a|saludos|qué\s+tal|que\s+tal|qué\s+onda|que\s+onda"
    r"|cómo\s+estás|como\s+estas|cómo\s+est[aá]s\??"
    r")[!?.,\s]*$",
    re.IGNORECASE,
)

_GREETING_RESPONSE = (
    "¡Hola! 👋 Soy el Fake Store Assistant. "
    "Puedo ayudarte con información sobre productos y categorías de la tienda. "
    "¿En qué te puedo ayudar?"
)


def create_agent(repository: FakeStoreRepository) -> CompiledStateGraph:
    llm = ChatOllama(
        model=Config.llm_model,
        base_url=Config.llm_host,
    )

    tools = create_fake_store_tools(repository)

    return create_langchain_agent(llm, tools, system_prompt=SYSTEM_PROMPT)


def is_greeting(user_input: str) -> bool:
    return _GREETING_PATTERN.search(user_input) is not None


def invoke_agent(agent: CompiledStateGraph, user_input: str) -> str:
    if not validate_input(user_input):
        return BLOCKED_RESPONSE

    if is_greeting(user_input):
        return _GREETING_RESPONSE

    result = agent.invoke({"messages": [("user", user_input)]})
    messages = result["messages"]
    return messages[-1].content
