"""
=========================================================
Professional Rule-Based AI Chatbot
Part 3 - Utility Functions
File Name: utils.py
=========================================================
"""

from datetime import datetime


# --------------------------------------------------------
# Clean User Input
# --------------------------------------------------------
def clean_text(text):
    """
    Convert input to lowercase and remove extra spaces.
    """
    return text.lower().strip()


# --------------------------------------------------------
# Current Time
# --------------------------------------------------------
def get_current_time():
    """
    Return current system time.
    """
    return datetime.now().strftime("%I:%M:%S %p")


# --------------------------------------------------------
# Current Date
# --------------------------------------------------------
def get_current_date():
    """
    Return current system date.
    """
    return datetime.now().strftime("%d-%m-%Y")


# --------------------------------------------------------
# Calculator
# --------------------------------------------------------
def calculate_expression(expression):
    """
    Simple calculator.
    Example:
        5+3
        10*20
        100/5
    """

    try:
        result = eval(expression)
        return result

    except ZeroDivisionError:
        return "Error: Division by zero."

    except Exception:
        return "Invalid Expression."


# --------------------------------------------------------
# Save Chat History
# --------------------------------------------------------
def save_history(user_name, user_message, bot_reply):
    """
    Save chat history in history.txt
    """

    current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

    with open("history.txt", "a", encoding="utf-8") as file:

        file.write("=" * 60 + "\n")
        file.write(f"Time : {current_time}\n")
        file.write(f"User : {user_name}\n")
        file.write(f"Question : {user_message}\n")
        file.write(f"Bot : {bot_reply}\n")
        file.write("=" * 60 + "\n\n")