from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.memory import ConversationBufferWindowMemory
from langchain.schema import HumanMessage, AIMessage
from typing import Optional
from src.config import env

class ChatbotWithMemory:
    """
    A chatbot class that uses LangChain's ConversationBufferWindowMemory 
    to remember the last 4 user-assistant turns.
    """
    
    def __init__(self, model: Optional[str] = None):
        api_key = env("GEMINI_API_KEY")
        if not api_key:
            raise RuntimeError("Missing GEMINI_API_KEY. Put it in a .env file (see .env.example).")

        model_name = model or env("GEMINI_MODEL", "gemini-2.5-flash")
        
        # Initialize the LangChain Gemini model
        self.llm = ChatGoogleGenerativeAI(
            model=model_name,
            google_api_key=api_key,
            temperature=0.7
        )
        
        # Initialize memory to keep last 4 user-assistant turns (k=4)
        # k=4 means keep last 4 messages, but we want 4 turns (8 messages)
        self.memory = ConversationBufferWindowMemory(
            k=8,  # Keep last 8 messages (4 user + 4 assistant)
            return_messages=True
        )
    
    def chat(self, user_input: str) -> str:
        """
        Send a message and get a response while maintaining conversation memory.
        """
        try:
            # Get conversation history from memory
            messages = self.memory.chat_memory.messages.copy()
            
            # Add the new human message
            messages.append(HumanMessage(content=user_input))
            
            # Get response from the LLM
            response = self.llm.invoke(messages)
            
            # Save the conversation turn to memory using memory's methods
            self.memory.chat_memory.add_user_message(user_input)
            self.memory.chat_memory.add_ai_message(response.content)
            
            # Manually enforce the 4-turn (8 message) limit since ConversationBufferWindowMemory
            # might not work exactly as expected
            all_messages = self.memory.chat_memory.messages
            if len(all_messages) > 8:
                # Keep only the last 8 messages (4 turns)
                self.memory.chat_memory.messages = all_messages[-8:]
            
            return response.content
            
        except Exception as e:
            raise RuntimeError(f"Chat failed: {str(e)}")
    
    def get_conversation_history(self) -> list:
        """
        Get the current conversation history.
        """
        return self.memory.chat_memory.messages
    
    def clear_memory(self):
        """
        Clear the conversation memory.
        """
        self.memory.clear()

def call_llm(prompt: str, model: Optional[str] = None, timeout: int = 30) -> str:
    """
    Legacy function for backward compatibility.
    Creates a new chatbot instance for a single call.
    """
    chatbot = ChatbotWithMemory(model)
    return chatbot.chat(prompt)
