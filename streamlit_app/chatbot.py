import os

from dotenv import load_dotenv
from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai_compatible import OpenAICompatibleProvider

load_dotenv()

provider = OpenAICompatibleProvider(
    "nvidia",
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=os.getenv("NVIDIA_API_KEY"),
)

model = OpenAIChatModel(
    "nvidia/nemotron-3.5-super-vl-120b-a12b",
    provider=provider,
)

agent = Agent(model)

result = agent.run_sync("Presentera dig kort på svenska.")

print(result.output)