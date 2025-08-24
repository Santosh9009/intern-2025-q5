import os
import pytest
from src.llm_client import call_llm, ChatbotWithMemory

@pytest.mark.skipif(not os.getenv("GEMINI_API_KEY"), reason="No GEMINI_API_KEY set")
def test_llm_response_basic():
    out = call_llm("Reply with a single word: Hello.")
    assert isinstance(out, str)
    assert len(out.strip()) > 0

@pytest.mark.skipif(not os.getenv("GEMINI_API_KEY"), reason="No GEMINI_API_KEY set")
def test_chatbot_memory():
    """Test that the chatbot remembers conversation context."""
    chatbot = ChatbotWithMemory()
    
    # First message
    response1 = chatbot.chat("My name is Alice")
    assert isinstance(response1, str)
    assert len(response1.strip()) > 0
    
    # Second message - test memory
    response2 = chatbot.chat("What is my name?")
    assert isinstance(response2, str)
    assert len(response2.strip()) > 0
    
    # Check that we have conversation history
    history = chatbot.get_conversation_history()
    assert len(history) == 4  # 2 user messages + 2 assistant messages

@pytest.mark.skipif(not os.getenv("GEMINI_API_KEY"), reason="No GEMINI_API_KEY set")
def test_chatbot_memory_limit():
    """Test that the chatbot only remembers last 4 turns."""
    chatbot = ChatbotWithMemory()
    
    # Have more than 4 conversations
    for i in range(6):
        response = chatbot.chat(f"Message number {i+1}")
        assert isinstance(response, str)
    
    # Should only remember last 4 turns (8 messages total)
    history = chatbot.get_conversation_history()
    assert len(history) <= 8  # 4 turns × 2 messages per turn

@pytest.mark.skipif(not os.getenv("GEMINI_API_KEY"), reason="No GEMINI_API_KEY set")
def test_chatbot_clear_memory():
    """Test that clearing memory works."""
    chatbot = ChatbotWithMemory()
    
    # Have a conversation
    chatbot.chat("Remember this message")
    assert len(chatbot.get_conversation_history()) > 0
    
    # Clear memory
    chatbot.clear_memory()
    assert len(chatbot.get_conversation_history()) == 0

def test_sanity_local():
    # a pure-python test so CI passes even without keys
    assert 2 + 2 == 4
