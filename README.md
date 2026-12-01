# 🤖 Role-Based Chatbot

A chatbot that plays **one role at a time** (Doctor, Chef, Python tutor, Legal advisor… or any custom role) and politely refuses questions outside that role. Built with the OpenAI API and an interactive chat UI using `ipywidgets` in Jupyter.

## Features
- **Any role**: pick a preset or type your own.
- **Strict role enforcement**: a system prompt makes the bot decline off-topic questions and resist "ignore your instructions" attempts.
- **Switch roles on the fly**: changing role resets the conversation.
- **Clear chat** without changing role.
- **Chat-bubble UI** in Jupyter, with a Connect button that validates your API key and then wipes it from the input box.
- **Terminal mode** if you don't want Jupyter.

## Project structure
```
.
├── role_chatbot.py          # Core RoleBasedChatBot class (+ terminal chat)
├── chatbot_ui.py            # ipywidgets chat interface
├── role_chatbot_ui.ipynb    # Notebook that launches the UI
├── requirements.txt
├── .gitignore
└── LICENSE
```

## Setup
```bash
git clone https://github.com/<your-username>/role-based-chatbot.git
cd role-based-chatbot
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

### Option 1: Jupyter UI
```bash
jupyter notebook role_chatbot_ui.ipynb
```
Run the cells, paste your OpenAI API key, click **Connect**, choose a role, and start chatting.

### Option 2: Terminal
```bash
export OPENAI_API_KEY="sk-..."   # Windows PowerShell: $env:OPENAI_API_KEY="sk-..."
python role_chatbot.py
```

### Option 3: Use it in your own code
```python
from role_chatbot import RoleBasedChatBot

bot = RoleBasedChatBot(api_key="sk-...", role="Chef")
print(bot.chat("How do I make a good risotto?"))
print(bot.chat("Who won the cricket world cup?"))  # politely declined
bot.set_role("Math teacher")                       # switches role, resets chat
```

## How it works
The role is injected into a strict system prompt. The full message history is sent on every call so the bot remembers context. `set_role()` rebuilds the system prompt and clears history; `reset()` keeps the role and clears history. If an API call fails, the user message is rolled back so history stays clean.

## Example
| You | Chef bot |
|---|---|
| How long should I rest a steak? | Helpful cooking answer |
| Explain quantum computing | "I'm sorry, but I don't have knowledge about that. I can only help with topics related to being a Chef." |

## Security note
Never commit your API key. Use environment variables or paste it into the UI at runtime. `.env` is already in `.gitignore`.

## Ideas for improvement
- Streaming responses
- Save/load conversation history
- Web UI with Streamlit or Gradio
- Role-specific temperature and model settings

## License
MIT
