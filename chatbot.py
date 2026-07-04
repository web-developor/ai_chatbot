"""
=========================================================
Professional Rule-Based AI Chatbot
Part 1 - Main Program
File Name: chatbot.py
=========================================================
"""

import random
from knowledge_base import KNOWLEDGE_BASE, FALLBACK_RESPONSES
from utils import (
    clean_text,
    get_current_time,
    get_current_date,
    save_history,
    calculate_expression
)


class DecodeBot:

    def __init__(self):
        self.bot_name = "DecodeBot"
        self.user_name = ""
        self.exit_commands = ["exit", "quit", "bye", "goodbye"]

    def greet(self):
        print("=" * 60)
        print(f"🤖 Welcome to {self.bot_name}")
        print("=" * 60)
        print("Type 'help' to see available commands.")
        print("Type 'exit' to quit.\n")

        self.user_name = input("👤 Enter Your Name: ").strip()

        if self.user_name == "":
            self.user_name = "User"

        print(f"\n🤖 Hello {self.user_name}! Nice to meet you.\n")

    def show_help(self):

        print("\n========== HELP MENU ==========")
        print("hello")
        print("hi")
        print("how are you")
        print("what is ai")
        print("what is machine learning")
        print("what is deep learning")
        print("what is python")
        print("time")
        print("date")
        print("joke")
        print("calculator")
        print("thanks")
        print("bye")
        print("===============================\n")

    def process_message(self, message):

        message = clean_text(message)

        if message in self.exit_commands:
            print("\n🤖 Goodbye", self.user_name)
            print("Have a wonderful day!\n")
            return False

        if message == "":
            print("🤖 Please type something.")
            return True

        if message == "help":
            self.show_help()
            return True

        if message == "time":
            print("🤖 Current Time :", get_current_time())
            return True

        if message == "date":
            print("🤖 Today's Date :", get_current_date())
            return True

        if message == "calculator":
            expression = input("Enter Expression (Example 5+3): ")

            result = calculate_expression(expression)

            print("🤖 Result :", result)

            return True

        if message in KNOWLEDGE_BASE:

            response = random.choice(KNOWLEDGE_BASE[message])

            print("🤖", response)

            save_history(self.user_name, message, response)

            return True

        for key in KNOWLEDGE_BASE:

            if key in message:

                response = random.choice(KNOWLEDGE_BASE[key])

                print("🤖", response)

                save_history(self.user_name, message, response)

                return True

        response = random.choice(FALLBACK_RESPONSES)

        print("🤖", response)

        save_history(self.user_name, message, response)

        return True

    def run(self):

        self.greet()

        while True:

            user_input = input(f"{self.user_name}: ")

            status = self.process_message(user_input)

            if status is False:
                break


if __name__ == "__main__":

    bot = DecodeBot()

    bot.run()