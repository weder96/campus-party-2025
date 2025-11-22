from strands import Agent
from strands_tools import current_time

def main():
    agent = Agent(tools={current_time})
    #{'model_id': 'us.anthropic.claude-sonnet-4-20250514-v1:0', 'include_tool_result_status': 'auto'}
    print(agent.model.config)

    while True:                                                                                                                                                                                             
        try:                                                                                                                                                                                                
            user_input = input("'quit' para sair: \n >>")
                                                                                                                                                                                                            
            if user_input.lower() in ['quit', 'exit', 'sair']:                                                                                                                                              
                print("Closing...")                                                                                                                                                                      
                break                                                                                                                                                                                       
                                                                                                                                                                                                            
            if not user_input:                                                                                                                                                                              
                continue                                                                                                                                                                                    
                                                                                                                                                                                                                                                                                                                                                                        
            print(f"Processing: {user_input}")                                                                                                                                                             
            response = agent(user_input)                                                                                                                                                  
            print(response)                                                                                                                                                                               
                                                                                                                                                                                                            
        except KeyboardInterrupt:                                                                                                                                                                           
            print("Closing...")                                                                                                                                                                        
            break                                                                                                                                                                                           
        except Exception as e:                                                                                                                                                                              
            print(f"Error: {e}")                                                                                                                                                                             
            continue                    
    

if __name__ == "__main__":
    main()


