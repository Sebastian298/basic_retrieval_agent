
from agent.agent import create_agent, invoke_agent
from repositories.fake_store_repository import FakeStoreRepository
from services.http_service import HttpService


def main() -> None:
    http_service = HttpService()
    repository = FakeStoreRepository(http_service)
    agent_executor = create_agent(repository)

    print("🛒 Fake Store Assistant")
    print("Escribe 'salir' para terminar.\n")

    while True:
        user_input = input("Tú: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ("salir", "exit", "quit"):
            print("¡Hasta luego!")
            break

        response = invoke_agent(agent_executor, user_input)
        print(f"\nAsistente: {response}\n")


if __name__ == "__main__":
    main()