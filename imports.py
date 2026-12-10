from pymongo import *
from pymongo.errors import (
    OperationFailure,
    DuplicateKeyError,   # unique index violation (code 11000)
    WriteError,          # schema validation failure, write concern, etc.
    ConnectionFailure,   # network / server unreachable
    PyMongoError,        # base class — catch-all for anything else
)

from enum import Enum

import json, sys, threading, copy
from selfbot import LinkinClient, intents, commands

from watchdog.observers import Observer
from watchdog.events import *

app_str = "[::] LinkinStack [::] => "

# json schema filters for discord selfbot.
sfbot_filter = {
    "MongoDB": {
        "URI": str,
        "Alias": str,
    },

    "Bot-Info": {
        "Prefix": str,
        "Version": str,
        "Token": str,
    },
}

sfbot_log = {
    "Category": str,
    "Metadata": {}
}

api_log = {
    "Category": str,
    "Metadata": {}
}

# App types for our MongoDB Crud/ConfigParser
class AppType(Enum):
    Discord = sfbot_filter

class LogType(Enum):
    ApiLog = api_log
    DiscordLog = sfbot_log

