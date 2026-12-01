# AutoGen HR Assistant Agent

A beginner-friendly AI agent built with Microsoft's AutoGen framework and OpenAI. The agent acts as an HR assistant and generates a five-line job description for a Junior Python Developer. The response is displayed using AutoGen's streaming `Console` interface.

## Project Overview

This assignment demonstrates how to:

- Create an `AssistantAgent` using AutoGen.
- Configure an OpenAI model client with `OpenAIChatCompletionClient`.
- Set the agent's system message to exactly `You are an HR assistant.`
- Send a task to the agent and stream its response using `Console`.
- Run asynchronous Python code with `asyncio`.
- Load the OpenAI API key securely from a `.env` file.
- Close the model client after execution.

## Technologies Used

- Python 3.12
- Microsoft AutoGen AgentChat
- AutoGen OpenAI extension
- OpenAI GPT-4o-mini
- python-dotenv
- asyncio

## Project Structure

```text
WEEK 5 - Day 1 - AutoGen HR Assistant Agent Assignment/
│
├── hr_agent.py       # Main AutoGen agent application
├── .env              # OpenAI API key (keep private)
├── .gitignore        # Files excluded from Git
└── README.md         # Project documentation