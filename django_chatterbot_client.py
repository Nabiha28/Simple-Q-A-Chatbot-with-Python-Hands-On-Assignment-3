"""
Django ChatterBot Setup - settings.py equivalent
Configure and run the ChatterBot with Django integration
"""

import os
import django
from django.conf import settings

# Configure Django settings
if not settings.configured:
    settings.configure(
        DEBUG=True,
        DATABASES={
            'default': {
                'ENGINE': 'django.db.backends.sqlite3',
                'NAME': 'db.sqlite3',
            }
        },
        INSTALLED_APPS=[
            'django.contrib.auth',
            'django.contrib.contenttypes',
            'chatterbot.ext.django_chatterbot',
        ],
        USE_TZ=True,
    )
    django.setup()

from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer

def initialize_chatbot():
    """Initialize and train the ChatBot."""
    bot = ChatBot(
        'Django ChatterBot',
        default_response="I'm sorry, I don't understand that.",
        logic_adapters=[
            'chatterbot.logic.BestMatch',
            'chatterbot.logic.TimeLogicAdapter'
        ]
    )
    
    trainer = ListTrainer(bot)
    
    # Training data for the bot
    training_conversations = [
        [
            "Hello",
            "Hi there!",
        ],
        [
            "How are you?",
            "I am doing very well, thank you for asking.",
        ],
        [
            "You're welcome.",
            "Do you like hats?",
        ],
        [
            "What is your name?",
            "I am a ChatterBot.",
        ],
        [
            "Good morning!",
            "Good morning! How are you doing?",
        ],
        [
            "I'm doing well, thank you for asking.",
            "That's great to hear.",
        ],
        [
            "Thank you for the conversation.",
            "You're welcome, feel free to chat anytime.",
        ],
        [
            "Goodbye",
            "Bye! Have a great day!",
        ],
    ]
    
    trainer.train(training_conversations)
    return bot

def main():
    """Run the ChatterBot terminal client."""
    print("=" * 60)
    print("Django ChatterBot Terminal Client")
    print("Type 'exit' or 'quit' to end the conversation")
    print("=" * 60)
    print()
    
    bot = initialize_chatbot()
    
    while True:
        try:
            user_input = input("user: ").strip()
            
            if user_input.lower() in ['exit', 'quit']:
                print("Goodbye!")
                break
            
            if not user_input:
                continue
            
            response = bot.get_response(user_input)
            print(f"bot: {response}")
            print()
            
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")
            continue

if __name__ == "__main__":
    main()
