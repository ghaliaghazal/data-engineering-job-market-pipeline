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
        "You are a helpful Data Engineering assistant. "
        "Answer general questions using your own knowledge. "
        "For questions about the project database, use the "
        "query_job_market_database tool. "
        "The database contains these tables: "
        "dim_date, dim_employer, dim_employment_type and fact_job_ads. "
        "Use SQL to retrieve the information needed. "
        "You can inspect table columns through information_schema. "
        "Never invent project data. "
        "If the question is unrelated to the project, answer using "
        "your general knowledge."
    ),
)


@agent.tool_plain
def query_job_market_database(sql_query: str) -> str:
    """Query the project database using SQL SELECT statements."""

    if not sql_query.strip().lower().startswith(("select", "with")):
        return "Only SELECT queries are allowed."

    con = duckdb.connect(str(DB_PATH), read_only=True)

    try:
        result = con.execute(sql_query)
        rows = result.fetchmany(50)
        columns = [column[0] for column in result.description]

        return str([dict(zip(columns, row)) for row in rows])

    except Exception as error:
        return f"Database query error: {error}"

    finally:
        con.close()