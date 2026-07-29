from langchain_core.messages import HumanMessage, SystemMessage
from langchain_ollama import ChatOllama

from app.config.settings import settings
from app.prompts.prompt_loader import load_system_prompt


class OllamaClient:

    def __init__(self):
        self.llm = self._create_llm()
        self.system_prompt = load_system_prompt()

    def _create_llm(self) -> ChatOllama:
        """
        Create and configure the Ollama LLM.
        """
        return ChatOllama(
            model=settings.OLLAMA_MODEL,
            temperature=settings.TEMPERATURE,
        )

    def generate_response(self, question: str, context: str | None = None) -> str:
        """
        Generate a response from the LLM.
        """

        messages = [
            SystemMessage(content=self.system_prompt)
        ]

        if context:
            messages.append(
                SystemMessage(
                    content=f"Context:\n{context}"
                )
            )

        messages.append(
            HumanMessage(content=question)
        )

        response = self.llm.invoke(messages)

        return response.content