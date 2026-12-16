# kummitus IRC bot

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Build](https://img.shields.io/github/actions/workflow/status/pulinairc/kummitus/deploy.yml?style=for-the-badge&logo=githubactions&logoColor=white)
![Version](https://img.shields.io/github/v/release/pulinairc/kummitus?style=for-the-badge&logo=github&logoColor=white)

**kummitus (Finnish for "ghost") haunts #pulina: chats, answers questions and looks things up, mostly in Finnish.**

Based on [Sopel IRC Bot](https://github.com/sopel-irc/) that is written on Python.

<img width="128" height="128" alt="image" src="https://github.com/user-attachments/assets/dc48b684-d9a9-42a8-8fe9-16222925d5dc" />

## Features

[See all commands](https://www.pulina.fi/komennot/)

### AI chat

* Answers when mentioned and now and then joins the talk by itself (Gemini through OpenRouter)
* Searches the channel logs since 2008 and the web when a question needs it
* Remembers what users tell it to and keeps notes about people
* Describes images, videos and other media links posted on the channel

### Every day

* A morning summary of yesterday on the channel
* Holidays, flag days and name days
* Reminders: `!muistuta 15:00 sauna`

### Links

* Titles for links and details for YouTube videos
* A log of posted links: `!linkit`

### Lookups

* Weather `!sää`, horoscope `!horo`, IMDb `!imdb`, next TV episode `!next`, now playing on Last.fm `!np`
* Urbaani sanakirja `!us`, Urban Dictionary `!ud`, distances and travel times `!matka`
* Channel stats `!stats` and `!top`

### Fun

* Oraakkeli `!pythia`, a random line from the logs `!rj`, jokes `!vitsi`
* And more: `!kahvi`, `!hali`, `!battle`, `!äijämatto`, `!kuha`, `!tee`, `!moti`, `!fingerpori`

### Channel

* The rules `!säännöt` and the command list `!komennot`
* Tells the owner about new Pulina account applications

## Systemd service

```ini
[Unit]
Description=Sopel IRC Bot
After=syslog.target network.target mongodb.service

[Service]
User=rolle
# Ensure Sopel runs inside the correct pyenv virtualenv
Environment=PATH=/home/rolle/.pyenv/versions/sopel-7-env/bin:/home/rolle/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/home/rolle/apps/node-v14.17.0-linux-x64/bin
Type=simple
KillMode=process
WorkingDirectory=/home/rolle/.sopel
ExecStart=/home/rolle/.pyenv/versions/sopel-7-env/bin/sopel
ExecStop=/bin/kill -s QUIT $MAINPID
PrivateTmp=true
Restart=on-failure
RestartSec=3

[Install]
WantedBy=multi-user.target
```
