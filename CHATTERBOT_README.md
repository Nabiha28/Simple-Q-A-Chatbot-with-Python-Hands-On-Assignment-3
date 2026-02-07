# ChatterBot Terminal Client

This assignment provides a terminal-based chatbot client built with Python and ChatterBot, with optional Django integration.

## Overview

ChatterBot is a machine-learning based conversational dialog engine that generates responses based on collections of known conversations. This project implements a simple terminal client that allows interactive chat with the bot.

## Files

- **chatterbot_client.py** - Standalone ChatterBot terminal client (recommended for simple usage)
- **django_chatterbot_client.py** - Django-integrated version with additional configuration options

## Requirements

- Python 3.7+
- chatterbot
- django (for Django version)
- sqlalchemy

All dependencies have been installed in the virtual environment.

## Usage

### Option 1: Standalone Client (Recommended)

Run the simple ChatterBot client:

```bash
python chatterbot_client.py
```

### Option 2: Django Integration

Run the Django-integrated version:

```bash
python django_chatterbot_client.py
```

## Example Interaction

```
user: Good morning! How are you doing?
bot: I am doing very well, thank you for asking.
user: You're welcome.
bot: Do you like hats?
user: exit
Goodbye!
```

## Features

- **Interactive Terminal Interface** - Chat with the bot in real-time
- **Machine Learning Based** - Responses are generated based on training data
- **Flexible Training Data** - Easy to add new conversations
- **Error Handling** - Graceful handling of invalid inputs
- **Exit Commands** - Type 'exit' or 'quit' to end the conversation

## How It Works

1. The bot is trained with a collection of conversation patterns
2. When you enter text, the bot uses pattern matching and machine learning to find the best response
3. Responses are selected based on similarity to previous training conversations

## Training Data

The bot comes pre-trained with basic conversations including:
- Greetings (Hello, Hi, Good morning)
- Farewells (Goodbye, Bye)
- General questions and responses
- Conversation flows

## Customization

To add more training data, edit the `training_data` list in either script:

```python
training_data = [
    "Your input",
    "Expected response",
    # Add more pairs...
]
```

Or use conversation pairs:

```python
training_conversations = [
    [
        "Input 1",
        "Response 1",
    ],
    [
        "Input 2", 
        "Response 2",
    ],
]
```

## Notes

- The database file (`db.sqlite3`) is created automatically on first run
- The bot learns from its training data and improves accuracy as more conversations are added
- For production use, consider implementing additional logic adapters and data validation

## Troubleshooting

**Issue**: Bot not responding appropriately
- **Solution**: Add more training data related to your queries

**Issue**: Database locked error
- **Solution**: Delete `db.sqlite3` and run again to create a fresh database

**Issue**: Import errors
- **Solution**: Ensure all packages are installed: `pip install chatterbot django sqlalchemy`
