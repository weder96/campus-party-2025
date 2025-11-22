The Silent Revolution: How AI Stopped Talking and Started Acting
The True Story of AI Agents and Why 2023 Changed Everything

You probably think the AI ​​revolution was ChatGPT in late 2022. But that was just the "spark." ChatGPT gave us an AI that understood and responded with impressive fluency.

The real explosion, Agentic AI, began quietly in 2023. It was the moment when AI stopped being a "passive oracle" and became an "autonomous worker."

The Evolution: The Three Eras of Agents
To understand the "now," we need to look at the "before."

Era 1: The Automaton (1950 - 2010)

What it was: The "classic" agent. A program based on rigid rules (IF-THEN-ELSE).

Definition: A system that perceives its environment and acts upon it.

Examples: Your home thermostat (perceives the temperature, acts by turning on the heater). The enemy in a video game (perceives the player, acts by patrolling or attacking).

Limitation: Totally dependent on programmed rules. It lacked "common sense" and couldn't handle anything outside its script.

Era 2: The Perceptive (2010 - 2022)

What it was: The rise of Deep Learning. The focus shifted from action to perception and classification.

Examples: Siri and Alexa (understood your voice), Google Photos (recognized faces), Tesla (identified traffic signs).

Limitation: They were passive "listeners." They could understand your command, but their ability to perform complex tasks was limited to a few predefined API integrations. You asked for a song, it played it.

Era 3: The Executor - Agetic AI (2023 - Present)

The "Big Bang" (Early 2023): The "Eureka" moment was this: "What if we use an LLM (like Claude, GPT-4, Llama) not to write the response, but to write the action plan?"

The Change: The LLM became the reasoning "brain" that the Classic Agent of Era 1 lacked.

How it Works (The Agetic Loop):

Objective: The user gives a complex goal (e.g., "Monitor Twitter for negative mentions of my brand and send me a summary on Slack").

Reasoning (LLM): "Okay, for this I need to: 1) Access the Twitter API. 2) Filter by negative sentiment. 3) Summarize the results. 4) Use the Slack API to send it."

Action (Tools): The agent executes the first step (calls the Twitter API).

Note: It "reads" the result (e.g., "I received 50 tweets").

Reasoning (LLM): "Now I will filter and summarize."

(The loop continues until the objective is completed).

The modern AI Agent is the fusion of the flexible reasoning of an LLM (Era 3) with the acting capabilities of a robot (Era 1).

🚀 Demo: Your First Agent (Open Source) with AWS Bedrock and LangChain
Let's build a simple agent that can act using tools. We will use the most common open-source stack for this: LangChain (the agent framework) and Amazon Bedrock (the brain/LLM).

Our Goal: To create an agent that knows how to answer about the weather, something that the LLM doesn't know by default (because it doesn't have real-time internet access).

Step 1: The Environment (What you need)
First, we install the necessary libraries:

Bash

pip install langchain boto3 langchain_community

Step 2: The "Tool" (The Actuator)
We define a Python function that the agent can "use". LangChain facilitates this with a "decorator" (@tool).

Python

import json
from langchain.agents import tool

# This is our "tool" that retrieves the weather.

# In a real case, it would call an API like OpenWeatherMap.

# Here, we will simulate the response.

@tool
def get_weather_forecast(location: str) -> str:

""
Use this tool to get the weather forecast for a specific location.
Returns the weather in JSON.

""
print(f"--- [Calling the Tool: get_weather_forecast for {location}] ---")

if "são paulo" in location.lower():

return json.dumps({"location": "São Paulo", "temp": "25°C", "condition": "Sunny"})

elif "rio de janeiro" in location.lower():

return json.dumps({"location": "Rio de Janeiro", "temp": "32°C", "condition": "Sun with clouds"})

else:

return json.dumps({"error": "Location not found"})

# List of tools that our agent can use
tools = [get_weather_forecast]
Step 3: The "Brain" (The LLM on Bedrock)
We connect to Amazon Bedrock to use a powerful model (like Claude 4) as the reasoning engine for our agent.

Python

from langchain_community.chat_models import BedrockChat

# Initializes the agent's "Brain"
# Using the Claude 4 (Sonnet) model available on Bedrock
llm = BedrockChat(

model_id="anthropic.claude-v4-sonnet-20240620-v1_0", # ID of the Claude 4 model (hypothetical 2025)

region_name="us-east-1"

)
Step 4: The "Agent" (The Orchestrator)
Now, we "assemble" the agent, giving it the brain (LLM) and the tools. We use a standard LangChain agent constructor.

Python

from langchain.agents import AgentExecutor, create_react_agent
from langchain import hub

f
# Baixa um "prompt" padrão do hub do LangChain que ensina o LLM a ser um agente (o famoso "ReAct")
prompt = hub.pull("hwchase17/react")

# Cria o agente
agent = create_react_agent(llm, tools, prompt)

# O "Executor" é quem realmente roda o loop do agente
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
verbose=True é crucial: ele nos mostrará o raciocínio do agente.

Passo 5: Execução! (O Loop Agético em Ação)
Agora, fazemos a pergunta.

Python

print("--- [Iniciando a Execução do Agente] ---")

# O usuário faz uma pergunta
response = agent_executor.invoke({
    "input": "Qual é a previsão do tempo para o Rio de Janeiro amanhã?"
})

print("--- [Resposta Final do Agente] ---")
print(response["output"])
O que Acontece por Trás das Câmeras (Saída verbose=True)
Ao executar o código acima, você verá algo assim no seu console. Este é o "Loop Agético" (ReAct: Reason + Act):

> Entrando na cadeia AgentExecutor...

[Agente] Raciocínio: O usuário está perguntando a previsão do tempo para o 'Rio de Janeiro'. Eu tenho uma ferramenta chamada `get_weather_forecast` que parece perfeita para isso.
[Agente] Ação:
{
  "tool": "get_weather_forecast",
  "tool_input": "Rio de Janeiro"
}

--- [Chamando a Ferramenta: get_weather_forecast para Rio de Janeiro] ---

[Agente] Observação: {"location": "Rio de Janeiro", "temp": "32°C", "condition": "Sol com nuvens"}

[Agente] Raciocínio: A ferramenta retornou os dados com sucesso. A temperatura é 32°C e a condição é "Sol com nuvens". Agora posso formular a resposta final para o usuário.
[Agente] Ação:
{
  "tool": "Final Answer",
  "tool_input": "A previsão do tempo para o Rio de Janeiro amanhã é de 32°C, com sol entre nuvens."
}

> Cadeia finalizada.

--- [Resposta Final do Agente] ---
A previsão do tempo para o Rio de Janeiro amanhã é de 32°C, com sol entre nuvens.
Esta é a IA Agética: o LLM não inventou a resposta; ele raciocinou, escolheu uma ferramenta, executou-a, observou o resultado e, então, formulou a resposta. Ele agiu como um orquestrador autônomo.