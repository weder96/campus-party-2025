from strands import Agent

def main():
    agent = Agent()
    #{'model_id': 'us.anthropic.claude-sonnet-4-20250514-v1:0', 'include_tool_result_status': 'auto'}
    print(agent.model.config)

    while True:                                                                                                                                                                                                                                                                                                                                                                                              
        user_input = input("'quit' para sair: \n >>")
                                                                                                                                                                                                        
        if user_input.lower() in ['quit', 'exit', 'sair']:                                                                                                                                              
            print("Closing...")                                                                                                                                                                      
            break                                                                                                                                                                                       
                                                                                                                                                                                                        
        if not user_input:                                                                                                                                                                              
            continue                                                                                                                                                                                    
                                                                                                                                                                                                                                                                                                                                                                    
        print(f"Processing: {user_input}")                                                                                                                                                             
        response = agent(user_input)                                                                                                                                                  
        print(response)                                                                                                                                                                               
                                                                                                                                                                                                                                      

if __name__ == "__main__":
    main()


