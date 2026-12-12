import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

# Configurações via variáveis de ambiente
PROJECT_ENDPOINT = os.getenv(
    "PROJECT_ENDPOINT",
    "https://<seu-recurso>.services.ai.azure.com/api/projects/<seu-projeto>"
)
AGENT_ID = os.getenv("AGENT_ID", "<id-do-agente>")


def consultar_agente(prompt_usuario: str) -> str:
    """Envia uma pergunta ao agente do Azure AI e retorna a resposta."""
    client = AIProjectClient(
        endpoint=PROJECT_ENDPOINT,
        credential=DefaultAzureCredential(),
    )

    with client:
        # 1. Cria a thread de conversa
        thread = client.agents.threads.create()

        # 2. Adiciona a mensagem do usuário
        client.agents.messages.create(
            thread_id=thread.id,
            role="user",
            content=prompt_usuario,
        )

        # 3. Executa o agente e aguarda o processamento
        client.agents.runs.create_and_process(
            thread_id=thread.id,
            agent_id=AGENT_ID,
        )

        # 4. Recupera a resposta mais recente do assistente
        messages = client.agents.messages.list(thread_id=thread.id)
        for msg in messages:
            if msg.role == "assistant" and msg.content:
                return msg.content[0].text.value

    return "Nenhuma resposta retornada pelo agente."


if __name__ == "__main__":
    pergunta = "Qual o horário de check-in e o hotel aceita pets?"
    resposta = consultar_agente(pergunta)
    print(f"Resposta do Agente:\n{resposta}")
