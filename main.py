# - * - coding: utf-8 - * -
from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider
import tools
import os
from dotenv import load_dotenv


load_dotenv()
deepseek_provider = OpenAIProvider(api_key=os.getenv("DEEPSEEK_API_KEY"),
                          base_url="https://api.deepseek.com/v1")

model = OpenAIChatModel(
    "deepseek-chat",
    provider=deepseek_provider)

agent = Agent(model=model,
              system_prompt='You are a Windows platform scripting master, capable of flexibly combining cmd and Python script commands to meet user needs. But do not return information other than what is requested.',
              tools=[tools.read_file, tools.list_files, tools.rename_file])


def main():
    history: list = []
    while True:
        user_input: str = input("input: ")
        resp = agent.run_sync(user_input, message_history=history)
        history = resp.all_messages()
        print(resp.output)

if __name__ == "__main__":
    main()