
from intent import classify_intent

tests = [
    "Hello!",
    "Hey there",
    "HOW ARE YOU?",
    "I heard a joke yesterday",
    "What is 25 - 35?",
    "What is 25 plus 35?",
    "The weather is 25 degrees",
    "I like the times table",
    "Tell me something interesting!",
    "Goodbye!",
    "",
]

for message in tests:
    result = classify_intent(message)
    print(f"{message!r} -> {result}")

