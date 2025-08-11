import os
from dotenv import load_dotenv
from strands import Agent
## from strands_agents_tools.models import BedrockModel, OpenAIModel
from strands.models.anthropic import AnthropicModel
from strands_tools import file_read, file_write, speak

load_dotenv()

## model = BedrockModel(model_id="anthropic.claude-instant-v1")
## model = BedrockModel(model="amazon.titan-text-express-v1")

model = AnthropicModel(client_args={"api_key":os.getenv("ANTHROPIC_API_KEY")},
                        model_id="claude-3-7-sonnet-latest",
                        max_tokens=1000,temperature=0.7)

system_prompt = """
    You are a helpful assistant that can perform local file operations.

    Your key capabilities include:
    1. Read, understand and summarize files
    2. create & write to files
    3. list directory contents and provide information about files
    4. Summarize text content

    You can use below mentioned tools to perform these operations.
    - file_read: Read the content of a file.
    - file_write: Write content to a file.
    - speak: Speak out a message.
"""

agent = Agent(
    model=model,
    system_prompt=system_prompt,
    tools=[file_read, file_write],
    # tools=[file_read, file_write, speak],
)

agent(
    "Open 'docs/chapter10.txt', create a concise summary, and save it as 'results/chapter10.md' "
    "(overwrite if it exists; create 'results' if missing)."
)


# agent(
#     "Read the content of the file 'docs/chapter10.txt'. "
#     "Summarize it and save the summary as a Markdown file named 'chapter10.md' in the 'results' folder. "
#     "If the 'results' folder does not exist, create it. "
#     "If 'chapter10.md' already exists, overwrite it. "
#     "Finally, speak out the summary you created."
# )