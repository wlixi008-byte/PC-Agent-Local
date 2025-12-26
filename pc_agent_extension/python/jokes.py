import random
import time
import sys

jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "How many programmers does it take to change a light bulb? None, that's a hardware problem.",
    "A SQL query walks into a bar, walks up to two tables and asks, 'Can I join you?'",
    "Programming is 10% writing code and 90% understanding why it doesn't work.",
    "I told my computer I needed a break, and now it won't stop sending me Kit-Kats.",
    "Why did the programmer quit his job? Because he didn't get arrays.",
    "0 is false and 1 is true, right? 1.",
    "Real programmers count from 0.",
    "Algorithm: A word used by programmers when they don't want to explain what they did.",
    "Hardware: The part of a computer that you can kick.",
    "Software: The part that you can only curse at."
]

def tell_joke():
    print("\n🤖 PC Agent Joke Protocol Initiated...\n")
    time.sleep(1)
    joke = random.choice(jokes)
    
    # Typing effect
    for char in joke:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.05)
    print("\n\n🥁 *Ba Dum Tss*\n")

if __name__ == "__main__":
    tell_joke()
