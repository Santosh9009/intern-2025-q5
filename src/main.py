from src.llm_client import ChatbotWithMemory
from src.config import env

def main():
    """
    CLI Chatbot with memory that remembers the last 4 user-assistant turns.
    """
    print("=" * 60)
    print("Welcome to the CLI Chatbot with Memory!")
    print("I'll remember our last 4 conversation turns.")
    print("Type 'quit', 'exit', or 'bye' to end the conversation.")
    print("Type 'clear' to clear conversation memory.")
    print("Type 'history' to see conversation history.")
    print("=" * 60)
    
    try:
        # Initialize the chatbot with memory
        print(f"🔧 Initializing with model: {env('GEMINI_MODEL')}")
        chatbot = ChatbotWithMemory()
        print("✅ Chatbot initialized successfully!\n")
        
        conversation_count = 0
        
        while True:
            try:
                # Get user input
                user_input = input("\n👤 You: ").strip()
                
                # Handle special commands
                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("\n👋 Goodbye! Thanks for chatting!")
                    break
                    
                elif user_input.lower() == 'clear':
                    chatbot.clear_memory()
                    conversation_count = 0
                    print(" Conversation memory cleared!")
                    continue
                    
                elif user_input.lower() == 'history':
                    history = chatbot.get_conversation_history()
                    if not history:
                        print(" No conversation history yet.")
                    else:
                        print("\n📜 Conversation History:")
                        print("-" * 40)
                        for i, msg in enumerate(history, 1):
                            if hasattr(msg, 'content'):
                                role = "👤 You" if msg.__class__.__name__ == "HumanMessage" else "🤖 Assistant"
                                content = msg.content[:100] + "..." if len(msg.content) > 100 else msg.content
                                print(f"{i}. {role}: {content}")
                        print("-" * 40)
                    continue
                    
                elif not user_input:
                    print("⚠️  Please enter a message or 'quit' to exit.")
                    continue
                
                # Get response from chatbot
                print("🤖 Assistant: ", end="", flush=True)
                response = chatbot.chat(user_input)
                print(response)
                
                conversation_count += 1
                
                # Show memory status
                history_length = len(chatbot.get_conversation_history())
                turns = history_length // 2  # Each turn has user + assistant message
                if turns >= 4:
                    print(f"💭 Memory status: Remembering last 4 turns (older messages forgotten)")
                else:
                    print(f"💭 Memory status: Remembering {turns} turn(s)")
                    
            except KeyboardInterrupt:
                print("\n\n⚠️  Interrupted by user. Type 'quit' to exit gracefully.")
                continue
            except Exception as e:
                print(f"\n❌ Error during chat: {e}")
                print("🔄 Please try again or type 'quit' to exit.")
                continue
                
    except Exception as e:
        print(f"❌ Error initializing chatbot: {e}")
        print("🔧 Please check your configuration and try again.")

if __name__ == "__main__":
    main()