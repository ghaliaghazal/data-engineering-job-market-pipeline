import os

from dotenv import load_dotenv
from pydantic import BaseModel
from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai_compatible import OpenAICompatibleProvider

load_dotenv()

class ChatbotResponse(BaseModel):
    answer: str
    topic: str


provider = OpenAICompatibleProvider(
    "nvidia",
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=os.getenv("NVIDIA_API_KEY"),
)

model = OpenAIChatModel(
    "nvidia/nemotron-3.5-super-vl-120b-a12b",
    provider=provider,
)

agent = Agent(model, output_type=ChatbotResponse)

result = agent.run_sync("What are the most important skills for a Data Engineer? Answer in Swedish.")

print("Ämne:", result.output.topic)
print("Svar:", result.output.answer)