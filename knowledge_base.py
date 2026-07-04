"""
=========================================================
Professional Rule-Based AI Chatbot
Part 2 - Knowledge Base
File Name: knowledge_base.py
=========================================================
"""

KNOWLEDGE_BASE = {

    # ---------------- Greetings ---------------- #

    "hello": [
        "Hello! How can I help you today?",
        "Hi there! Nice to meet you.",
        "Hello! Welcome."
    ],

    "hi": [
        "Hi! Hope you're having a great day.",
        "Hello!",
        "Hey! How can I help?"
    ],

    "good morning": [
        "Good Morning! Have a productive day."
    ],

    "good afternoon": [
        "Good Afternoon!"
    ],

    "good evening": [
        "Good Evening!"
    ],

    # ---------------- Basic Questions ---------------- #

    "how are you": [
        "I'm doing great. Thanks for asking!",
        "I'm always ready to help."
    ],

    "what is your name": [
        "My name is DecodeBot."
    ],

    "who made you": [
        "I was created using Python as a Rule-Based AI Chatbot project."
    ],

    "what can you do": [
        "I can answer basic questions, tell jokes, show date and time, and perform simple calculations."
    ],

    # ---------------- Artificial Intelligence ---------------- #

    "what is ai": [
        "AI stands for Artificial Intelligence. It enables machines to perform tasks that normally require human intelligence."
    ],

    "artificial intelligence": [
        "Artificial Intelligence is a field of computer science that creates intelligent systems."
    ],

    # ---------------- Machine Learning ---------------- #

    "what is machine learning": [
        "Machine Learning is a branch of AI where computers learn from data."
    ],

    "machine learning": [
        "Machine Learning allows systems to improve automatically using experience."
    ],

    # ---------------- Deep Learning ---------------- #

    "what is deep learning": [
        "Deep Learning is an advanced branch of Machine Learning based on Neural Networks."
    ],

    "deep learning": [
        "Deep Learning is widely used in image recognition, NLP and speech recognition."
    ],

    # ---------------- Python ---------------- #

    "what is python": [
        "Python is one of the world's most popular programming languages."
    ],

    "python": [
        "Python is easy to learn and is widely used in AI, ML, Web Development and Automation."
    ],

    # ---------------- Data Science ---------------- #

    "data science": [
        "Data Science is the process of extracting knowledge from data."
    ],

    # ---------------- Database ---------------- #

    "mongodb": [
        "MongoDB is a NoSQL database that stores data in JSON-like documents."
    ],

    "mysql": [
        "MySQL is a popular relational database management system."
    ],

    # ---------------- Programming ---------------- #

    "java": [
        "Java is an object-oriented programming language."
    ],

    "c++": [
        "C++ is a powerful programming language used in software and game development."
    ],

    "html": [
        "HTML is used to create web pages."
    ],

    "css": [
        "CSS is used to design web pages."
    ],

    "javascript": [
        "JavaScript makes websites interactive."
    ],

    # ---------------- Funny ---------------- #

    "joke": [
        "Why do programmers hate nature? It has too many bugs!",
        "Debugging: Removing the needles from the haystack.",
        "Why do Java developers wear glasses? Because they don't C#."
    ],

    # ---------------- Thanks ---------------- #

    "thank you": [
        "You're welcome!",
        "Happy to help."
    ],

    "thanks": [
        "My pleasure.",
        "You're always welcome."
    ],

    # ---------------- Motivation ---------------- #

    "motivate me": [
        "Success comes from consistent learning.",
        "Never stop learning.",
        "Practice every day and success will follow."
    ],

    # ---------------- Goodbye ---------------- #

    "bye": [
        "Goodbye!",
        "See you again!"
    ]

}

# ---------------------------------------------------
# Responses when no matching rule is found
# ---------------------------------------------------

FALLBACK_RESPONSES = [

    "Sorry, I don't understand that.",

    "Can you ask the question differently?",

    "I'm still learning. Try another question.",

    "Please type 'help' to see available commands."

]
