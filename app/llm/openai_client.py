from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from app.config.settings import settings
from app.prompts.prompt_loader import load_system_prompt

class OpenAIClient:
    def __init__(self):
        self.system_prompt = load_system_prompt()
        self.llm = ChatOpenAI( model=settings.OPENAI_MODEL,api_key=settings.OPENAI_API_KEY,max_retries=2,
                              timeout=60,)
        self.prompt = ChatPromptTemplate.from_messages(
            [("system", self.system_prompt),("human","Context:\n{context}\n\nQuestion:\n{question}",),])
        self.chain = self.prompt | self.llm

    def get_llm(self) -> ChatOpenAI:
        return self.llm

    def generate_response(self,question: str,context: str | None = None,) -> str:
        response = self.chain.invoke({"context": context or "No context provided.","question": question,})
        return response.content
