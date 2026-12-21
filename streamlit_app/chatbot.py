import os
import duckdb

from dotenv import load_dotenv
from pydantic import BaseModel
from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai_compatible import OpenAICompatibleProvider
from pathlib import Path

load_dotenv()

DB_PATH = Path(__file__).resolve().parents[1] / "data" / "job_market.duckdb"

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

agent = Agent(
    model,
    output_type=ChatbotResponse,
    instructions=(
        "Answer general questions using your own knowledge. "
        "Use the get_job_ads_count tool when the user asks about "
        "the number of job ads in the project database."
    ),
)


@agent.tool_plain
def get_job_ads_count(use_database: str = "") -> int:
    """Get the total number of job advertisements in the project database."""

    con = duckdb.connect(str(DB_PATH), read_only=True)

    try:
        result = con.execute(
            "SELECT COUNT(*) FROM fact_job_ads"
        ).fetchone()
        return result[0]
    finally:
        con.close()


result = agent.run_sync("How many job advertisements are in my project database?")

print("Ämne:", result.output.topic)
print("Svar:", result.output.answer)