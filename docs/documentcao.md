# Documentação Técnica — Hotel Info Agent

## 1. Arquitetura e Fluxo (Percepção – Raciocínio – Ação)

O **Hotel Info Agent** utiliza **RAG (Retrieval-Augmented Generation)** no **Azure AI Foundry**, respondendo exclusivamente com base nos 5 documentos oficiais do hotel indexados na base de conhecimento.

1. **Percepção:** O cliente Python captura a pergunta do hóspede e envia para uma *thread* no Azure AI Foundry.
2. **Raciocínio:** O agente aplica as regras de sistema (*instructions*), consulta os documentos oficiais no *Vector Store* e gera a resposta no modelo LLM.
3. **Ação:** O sistema retorna o JSON com a resposta fundamentada e a citação do arquivo consultado.

---

## 2. Documentação da API e Exemplos JSON

Um **endpoint** é o endereço web seguro (URL) onde a aplicação envia requisições e recebe respostas do agente na nuvem.

- **Endpoint Base:** `https://<seu-recurso>.services.ai.azure.com/api/projects/<seu-projeto>`
- **Rotas:** `POST /threads`, `POST /threads/{thread_id}/messages`, `POST /threads/{thread_id}/runs` e `GET /threads/{thread_id}/messages`.

### Exemplo de Requisição (JSON)
```json
{
  "role": "user",
  "content": "Qual o horário de check-in e o hotel aceita pets?"
}
