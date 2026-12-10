import selfbot

from imports import *
from discord.ext import commands
import discord

intents = selfbot.Intents.all()
intents.message_content = True

class LinkinClient(selfbot.Client):
    async def on_ready(self):
        print(f"{app_str}Info: v1.0 Beta is online!")

    async def on_message(self, message):
        if message.channel == discord.DMChannel or discord.GroupChannel:
            pass