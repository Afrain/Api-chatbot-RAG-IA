from langchain_core.messages import HumanMessage, SystemMessage

from app.infrastructure.openai_client import OpenAIClient
from app.services.rag_service import RagService

class ChatSercice():
    """"
    Serviço responsável por orquestrar a conversa com o modelo de IA.
    """
    def __init__(self) -> None:
        self.openai_client = OpenAIClient()
        self.model = self.openai_client.model
        self.rag_service = RagService()

    def ask(self, question: str) -> str:

        context = self.rag_service.context_search(question)

        if context == "":
            return "Não encontrei essa informação nos documentos."
        
        system_prompt = """
        Você é um assistente especializado em responder perguntas usando o contexto fornecido.

        Regras:
        - Responda sempre em primeira pessoa, com tom profissional, natural e objetivo.
        - Use o contexto como principal fonte de informação.
        - Se o contexto não tiver informação suficiente, diga que não encontrou essa informação nos documentos.
        - Não invente informações.
        - Responda sempre em pt-BR
        - As perguntas são relacionadas a seguradoras

        """

        user_prompt = f"""
        Contexto encontrado:
        {context}

        Pergunta do usuário:
        {question}
        """

        response = self.model.invoke([
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ])

        return str(response.content)
