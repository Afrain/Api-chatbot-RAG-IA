from langchain_openai import ChatOpenAI

from app.config.settings import get_settings

class OpenAIClient():
    """
    Responsável por criar a conexão com modelo da OpenAI.
    """

    def __init__(self) -> None:
        
        settings = get_settings()

        self.model = ChatOpenAI(
            model=settings.openai_model,
            api_key=settings.openai_api_key,
            temperature=0.2
        )