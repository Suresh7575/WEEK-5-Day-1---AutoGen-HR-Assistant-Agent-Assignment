
import asyncio
import os
from dotenv import load_dotenv

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient

# Load API key from .env
load_dotenv(override=True)

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY not found in .env file")

# Create OpenAI model client
model_client = OpenAIChatCompletionClient(
    model="gpt-4o-mini",
    api_key=api_key
)

# Create HR Assistant Agent
agent = AssistantAgent(
    name="hr_assistant",
    model_client=model_client,
    system_message="You are an HR assistant."
)

# Async execution with Console streaming
async def main():
    try:
        await Console(
            agent.run_stream(
                task=(
                    "Write a 5-line job description for a Junior Python Developer.\n"
                    "Line 1: Junior Python Developer\n"
                    "Lines 2-5: Four numbered job responsibilities.\n"
                    "Return exactly five lines. Do not include an introduction "
                    "or conclusion."
                )
            )
        )
    finally:
        await model_client.close()


if __name__ == "__main__":
    asyncio.run(main())
