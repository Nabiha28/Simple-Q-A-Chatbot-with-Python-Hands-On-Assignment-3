"""
ChatterBot Terminal Client
A simple terminal client for chatting with a ChatterBot instance.
"""

from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer
import os

# Create the ChatBot instance
bot = ChatBot(
    'Terminal Bot',
    database_uri='sqlite:///db.sqlite3',
    default_response="I'm sorry, I don't understand that.",
    logic_adapters=[
        'chatterbot.logic.BestMatch',
        'chatterbot.logic.TimeLogicAdapter'
    ]
)

# Initialize the trainer
trainer = ListTrainer(bot)

# Train the bot with conversational data
training_data = [
    "Hello",
    "Hi there!",
    "How are you?",
    "I am doing very well, thank you for asking.",
    "You're welcome.",
    "Do you like hats?",
    "I don't have a preference, but they can be stylish.",
    "What is your name?",
    "I am a ChatterBot.",
    "Good morning!",
    "Good morning! How are you doing?",
    "I'm doing well, thank you for asking.",
    "That's great to hear.",
    "Thank you for the conversation.",
    "You're welcome, feel free to chat anytime.",
    "Goodbye",
    "Bye! Have a great day!",
    "What is AI?",
    "Artificial Intelligence is the simulation of human intelligence by machines.",
    "How does AI work?",
    "AI works by processing data and making predictions based on patterns.",
    "That's interesting",
    "I'm glad you find it interesting!",
]

# Train the bot
trainer.train(training_data)

def main():
    """Main function to run the terminal chat client."""
    print("=" * 60)
    print("Welcome to ChatterBot Terminal Client")
    print("Type 'exit' or 'quit' to end the conversation")
    print("=" * 60)
    print()
    
    while True:
        try:
            # Get user input
            user_input = input("user: ").strip()
            
            # Exit on command
            if user_input.lower() in ['exit', 'quit']:
                print("Goodbye!")
                break
            
            # Skip empty input
            if not user_input:
                continue
            
            # Get bot response
            bot_response = bot.get_response(user_input)
            print(f"bot: {bot_response}")
            print()
            
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")
            continue

if __name__ == "__main__":
    main()
