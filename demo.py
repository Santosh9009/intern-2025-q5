#!/usr/bin/env python3
"""
Demo script for Q5: Chat Memory

This script demonstrates the chatbot's memory capabilities
in a programmatic way (without CLI interaction).
"""

from src.llm_client import ChatbotWithMemory
from src.config import env
import time

def demo_memory_functionality():
    """
    Demonstrates the chatbot's memory capabilities.
    """
    print("=" * 60)
    print("🎯 DEMO: Chat Memory with LangChain")
    print("=" * 60)
    
    try:
        # Initialize chatbot
        print(f"🔧 Initializing chatbot with model: {env('GEMINI_MODEL')}")
        chatbot = ChatbotWithMemory()
        print("✅ Chatbot initialized!\n")
        
        # Demo conversation to show memory
        demo_messages = [
            "Hello! My name is Alice and I'm a software developer.",
            "What's my name?",
            "What's my profession?", 
            "Can you tell me about our conversation so far?",
            "Let's talk about something completely different - what's the weather like?",
            "Do you still remember my name and profession?",
            "Let's have a few more exchanges to test the 4-turn memory limit",
            "This should be conversation turn 7",
            "This should be conversation turn 8", 
            "Now, do you still remember my name from the beginning?"
        ]
        
        for i, message in enumerate(demo_messages, 1):
            print(f"\n{'='*50}")
            print(f"🔄 Turn {i}")
            print(f"👤 User: {message}")
            
            # Add a small delay for dramatic effect
            time.sleep(0.5)
            
            try:
                response = chatbot.chat(message)
                print(f"🤖 Assistant: {response}")
                
                # Show memory status
                history = chatbot.get_conversation_history()
                turns = len(history) // 2
                print(f"\n💭 Memory Status: {len(history)} messages ({turns} turns)")
                
                if turns >= 4:
                    print("⚠️  Memory limit reached - oldest messages will be forgotten")
                
            except Exception as e:
                print(f"❌ Error: {e}")
                break
        
        # Show final conversation history
        print(f"\n{'='*50}")
        print("📜 FINAL CONVERSATION HISTORY:")
        print(f"{'='*50}")
        
        history = chatbot.get_conversation_history()
        if history:
            for i, msg in enumerate(history, 1):
                role = "👤 User" if msg.__class__.__name__ == "HumanMessage" else "🤖 Assistant"
                content = msg.content[:100] + "..." if len(msg.content) > 100 else msg.content
                print(f"{i:2d}. {role}: {content}")
        else:
            print("📭 No conversation history")
        
        print(f"\n✨ Demo completed! The chatbot remembered {len(history)//2} conversation turns.")
        
    except Exception as e:
        print(f"❌ Demo failed: {e}")
        print("🔧 Please check your .env configuration and try again.")

def demo_memory_clearing():
    """
    Demonstrates memory clearing functionality.
    """
    print(f"\n{'='*60}")
    print("🧹 DEMO: Memory Clearing")
    print(f"{'='*60}")
    
    try:
        chatbot = ChatbotWithMemory()
        
        # Have a short conversation
        print("\n1️⃣ Having a conversation...")
        chatbot.chat("Remember that I like pizza")
        chatbot.chat("Also remember that I live in New York")
        
        history_before = len(chatbot.get_conversation_history())
        print(f"💭 Conversation history: {history_before} messages")
        
        # Clear memory
        print("\n2️⃣ Clearing memory...")
        chatbot.clear_memory()
        
        history_after = len(chatbot.get_conversation_history())
        print(f"💭 Conversation history after clearing: {history_after} messages")
        
        # Test that memory is really cleared
        print("\n3️⃣ Testing if memory was cleared...")
        response = chatbot.chat("What do you remember about me?")
        print(f"🤖 Assistant: {response}")
        
        print("\n✅ Memory clearing demo completed!")
        
    except Exception as e:
        print(f"❌ Memory clearing demo failed: {e}")

if __name__ == "__main__":
    print("🚀 Starting Chat Memory Demo...\n")
    
    demo_memory_functionality()
    demo_memory_clearing()
    
    print(f"\n{'='*60}")
    print("🎉 All demos completed!")
    print("💡 Try running 'python -m src.main' for interactive chat!")
    print(f"{'='*60}")
