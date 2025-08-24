# Intern Assignment Q5: Chat Memory

This assignment demonstrates a CLI chatbot with conversation memory using LangChain's ConversationBufferWindowMemory that remembers the last 4 user-assistant turns.

## Features

- 🤖 **Interactive CLI chatbot** with Google's Generative AI (Gemini)
- 💭 **Conversation memory** - remembers last 4 user-assistant turns using LangChain
- 🧹 **Memory management** - clear memory or view conversation history
- 🔒 **Secure API handling** with environment variables
- ⚡ **Real-time responses** with proper error handling

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Get Gemini API Key:**
   - Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Create a new API key
   - Copy the API key

3. **Create .env file:**
   ```bash
   # Create .env file in the project root
   GEMINI_API_KEY=your_actual_api_key_here
   GEMINI_MODEL=gemini-2.5-flash
   ```

## Usage

Run the chatbot:
```bash
python -m src.main
```

### Commands

- **Chat normally**: Just type your message and press Enter
- **quit/exit/bye**: End the conversation
- **clear**: Clear conversation memory
- **history**: View conversation history

### Example Session

```
🤖 Welcome to the CLI Chatbot with Memory!
💭 I'll remember our last 4 conversation turns.

👤 You: Hello, my name is Alice
🤖 Assistant: Hello Alice! Nice to meet you. How can I help you today?

👤 You: What's my name?
🤖 Assistant: Your name is Alice, as you just introduced yourself!

👤 You: Can you remember our conversation?
🤖 Assistant: Yes! I can remember our last 4 conversation turns. Right now I remember that you introduced yourself as Alice, and we've been having this conversation about names and memory.
```

## Test

Run the test script:
```bash
python -m pytest
```

## Technical Details

### Memory Management

- Uses **LangChain's ConversationBufferWindowMemory** with `k=4`
- Automatically manages conversation history
- Older messages are forgotten when limit is exceeded
- Memory can be cleared or inspected at any time

### Architecture

- `src/main.py` - CLI interface with interactive chat loop
- `src/llm_client.py` - ChatbotWithMemory class using LangChain
- `src/config.py` - Configuration and environment variable loading
- `requirements.txt` - Python dependencies including LangChain

### Dependencies

- **langchain** - Core LangChain framework
- **langchain-google-genai** - Google Generative AI integration
- **google-genai** - Google's Generative AI Python client
- **python-dotenv** - Environment variable management

## Available Gemini Models

- `gemini-2.5-flash` - Latest and fastest (default)
- `gemini-1.5-flash` - Fast and efficient
- `gemini-1.5-pro` - More capable but slower
- `gemini-1.0-pro` - Legacy model

## Security

✅ API key is stored in `.env` file (not committed to git)  
✅ Uses official Google Generative AI Python client  
✅ Secure API calls with proper error handling  
✅ LangChain integration for robust conversation management
