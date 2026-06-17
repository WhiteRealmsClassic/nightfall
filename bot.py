import discord
import random
import os

# 🔐 Load token from Render environment variable
DISCORD_TOKEN = os.environ.get("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

responses = {
    "greeting": [
        "Hello!", "Hey!", "Hi there!", "Yo!", "What's up?",
        "Greetings!", "Hey buddy!", "Nice to see you!", "Sup?", "Hello human."
    ],

    "bye": [
        "See you later!", "Goodbye!", "Take care!", "Cya!", "Later!",
        "Have a great day!", "Stay safe!", "Until next time!", "Farewell!", "Bye!"
    ],

    "thanks": [
        "You're welcome!", "No problem!", "Happy to help!", "Anytime!",
        "Glad I could help!", "👍", "No worries!", "My pleasure!", "Of course!"
    ],

    "roblox": [
        "Roblox mentioned 👀",
        "Time to fix another bug.",
        "Studio is judging us again.",
        "Another scripting adventure begins.",
        "Classic Roblox moment."
    ],

    "help": [
        "What do you need help with?",
        "Tell me more.",
        "Show me the error.",
        "Let's investigate.",
        "I'm listening."
    ],

    "joke": [
        "Why did the scarecrow win? He was outstanding in his field.",
        "Why don't skeletons fight? No guts.",
        "My code doesn't bug, it features undocumented behavior.",
        "Why do programmers prefer dark mode? Light attracts bugs.",
        "Why did the function break up? Too many arguments.",
        "Why did the computer sneeze? It had a virus.",
        "I told my PC a joke… now it won’t respond.",
        "Why did the server go offline? It needed emotional support.",
        "What’s a ghost’s favorite snack? Booberries."
    ]
}

keywords = {
    "greeting": ["hello", "hi", "hey", "sup", "yo"],
    "bye": ["bye", "goodbye", "cya"],
    "thanks": ["thanks", "thank you"],
    "roblox": ["roblox", "studio", "script"],
    "help": ["help", "error", "problem", "bug"],
    "joke": ["joke", "funny", "make me laugh", "tell me a joke"]
}

bad_triggers = ["stupid", "idiot", "bad"]

sassy_replies = [
    "Let's keep it respectful 😌",
    "That’s not very nice.",
    "We’re here to vibe, not fight.",
    "Try saying that again calmly.",
    "I’m just a bot, no need for that energy 😭"
]

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")

@client.event
async def on_message(message):
    if message.author.bot:
        return

    # 🚨 ONLY respond when mentioned
    if client.user not in message.mentions:
        return

    content = message.content.lower()

    # 👻 easter egg
    if "ghost pepper" in content:
        await message.channel.send("👑 KING OF GHOST PEPPER IS HERE")
        return

    # 😼 safe insult reaction
    for word in bad_triggers:
        if word in content:
            await message.channel.send(random.choice(sassy_replies))
            return

    # keyword matching
    for category, words in keywords.items():
        for word in words:
            if word in content:
                await message.channel.send(random.choice(responses[category]))
                return

    # fallback
    fallback = [
        "I didn't understand that 🤔",
        "Can you rephrase that?",
        "Interesting…",
        "Talk clearer pls 😭",
        "I'm listening."
    ]

    await message.channel.send(random.choice(fallback))

client.run(DISCORD_TOKEN)