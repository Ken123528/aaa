import os
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

# Load environment variables from .env
load_dotenv()

def get_chat_model():
    """Selects the chat model based on availability of API keys."""
    openai_key = os.getenv("OPENAI_API_KEY")
    
    if openai_key:
        print("Using OpenAI (GPT-4o-mini)...")
        return ChatOpenAI(model="gpt-4o-mini")
    else:
        print("No OpenAI API key found. Using Ollama (llama3)...")
        # Ensure you have ollama running and have pulled llama3: `ollama pull llama3`
        return ChatOllama(model="llama3", base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"))

def chat_loop():
    """A simple CLI chat loop."""
    model = get_chat_model()
    chat_history = [
        SystemMessage(content="You are a helpful assistant named AAA-Bot.")
    ]
    
    print("\n--- AAA-Bot Started (type 'exit' to quit) ---")
    
    while True:
        try:
            user_input = input("\nYou: ").strip()
            
            if user_input.lower() in ["exit", "quit", "bye"]:
                print("AAA-Bot: Goodbye!")
                break
                
            if not user_input:
                continue
                
            chat_history.append(HumanMessage(content=user_input))
            
            # Get response
            response = model.invoke(chat_history)
            
            print(f"\nAAA-Bot: {response.content}")
            
            # Keep history for context (optional, can limit size)
            chat_history.append(response)
            
        except KeyboardInterrupt:
            print("\nAAA-Bot: Interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\nError: {e}")
            break

def main():
    chat_loop()

if __name__ == "__main__":
    main()
