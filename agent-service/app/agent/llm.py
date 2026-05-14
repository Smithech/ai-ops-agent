from langchain_openai import ChatOpenAI

from app.core.config import settings


llm = ChatOpenAI(
    api_key=settings.mistral_api_key,
    base_url="https://integrate.api.nvidia.com/v1",
    model=settings.mistral_model,
    temperature=0,
)