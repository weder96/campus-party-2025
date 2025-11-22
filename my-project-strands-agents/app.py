from strands import Agent
from strands_tools import calculator

# Strands uses Amazon Bedrock and Claude 4 Sonnet by default when no model is specified.
system_prompt = "You are a helpful assistant who knows how to perform calculations."

agent = Agent(
    system_prompt=system_prompt,
    tools=[calculator]
)

result = agent("What time is it in Goiânia?")
print(result)
