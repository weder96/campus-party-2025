from bedrock_agentcore.runtime import BedrockAgentCoreApp
from strands import Agent
from strands_tools import calculator

app = BedrockAgentCoreApp()

@app.entrypoint
def invoke(payload, context): 
    agent = Agent( 
        system_prompt="You are a useful assistant who knows how to perform calculations.", 
        tools=[calculator] 
    ) 

    prompt = payload.get("prompt", "Hello") 
    result = agent(prompt) 

    return { 
        "response": result.message.get('content', [{}])[0].get('text', str(result)) 
    }

if __name__ == "__main__": 
    app.run()


    