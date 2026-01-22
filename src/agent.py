import json
from openai import OpenAI,AsyncOpenAI
from agents import Agent,OpenAIChatCompletionsModel,Runner
from src.prompt import DASHBOARD_AGENT_INSTRUCTIONS
import os
from dotenv import load_dotenv

load_dotenv(override=True)


ollama_client =AsyncOpenAI(base_url=os.getenv("OLLAMA_BASE_URL"), api_key=os.getenv("OLLAMA_API_KEY"))
model_name = os.getenv("MODEL_NAME")
qwen_model = OpenAIChatCompletionsModel(model=model_name, openai_client=ollama_client)

dashboard_agent = Agent(
    name="DashboardGeneratorAgent",
    instructions=DASHBOARD_AGENT_INSTRUCTIONS,
    model=qwen_model
)

async def generate_dashboard(json_data: dict, user_prompt: str) -> str:
    message = f"""
JSON Data:
{json.dumps(json_data, indent=2)}

User Prompt:
{user_prompt}
"""
    result = await Runner.run(dashboard_agent, message)
    return result.final_output