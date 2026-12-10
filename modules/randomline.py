# coding=utf-8
"""
randomline.py
Made by Rolle Laukkarinen
"""
import os
import glob
import json
import re
import sopel.module
import random

FILE_TRIES = 20
# UTF-8 read as Latin-1, or bytes that were not UTF-8 at all
GARBLED = ('Ã', 'Â', '\ufffd')


@sopel.module.commands('randomjuttu', 'rj')
def randomline(bot, trigger):
    files = glob.glob("/home/rolle/.sopel/training-txt/pulina-*.txt")
    files += glob.glob("/home/rolle/pulina.fi/pulina-days/*.log")
    for file in random.sample(files, min(FILE_TRIES, len(files))):
        line = pick_line(file)
        if line:
            bot.say(line)
            return


def pick_line(file):
    with open(file, encoding='utf-8', errors='replace') as f:
        lines = list(f)
    random.shuffle(lines)

    for line in lines:
        line = line.strip()
        if not line:
            continue
        # Skip log metadata lines
        if line.startswith('---') or '-!-' in line:
            continue
        # Parse live log format: "HH:MM <nick> message"
        match = re.match(r'^\d{2}:\d{2}\s+<([^>]+)>\s+(.+)$', line)
        if match:
            nick = match.group(1).lstrip('+@ ')
            if nick.lower() == 'kummitus':
                continue
            line = match.group(2)
        elif re.match(r'^\d{2}:\d{2}\s', line):
            # Log line but not a message (names list, mode change, etc.)
            continue
        # Skip commands, bot mentions, URLs-only, too short
        if line.startswith('!') or line.startswith('.'):
            continue
        if 'kummitus' in line.lower():
            continue
        if line.startswith('http://') or line.startswith('https://'):
            continue
        # Strip "nick: " prefix from replies
        line = re.sub(r'^[A-Za-z0-9_\-\[\]]+:\s+', '', line)
        # Skip too short or just emoticons/reactions
        if len(line) < 10:
            continue
        if any(mark in line for mark in GARBLED):
            continue
        return line
    return None