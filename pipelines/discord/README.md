# Discord export

Discord has **no public read API**. Exporting message history requires a token that
can read the channels, and only public, governance-relevant channels are in scope
(private channels and DMs are excluded by archive policy).

## Option A — DiscordChatExporter (recommended)

[DiscordChatExporter](https://github.com/Tyrrrz/DiscordChatExporter) is purpose-built
and produces clean JSON that `normalize_discord.py` understands directly.

```bash
# export one channel to JSON
dotnet DiscordChatExporter.Cli export -t <TOKEN> -c <CHANNEL_ID> -f Json -o raw/discord/
# or export every channel in the guild
dotnet DiscordChatExporter.Cli exportguild -t <TOKEN> -g <GUILD_ID> -f Json -o raw/discord/
```

## Option B — built-in fallback (`export_discord.py`)

A minimal pure-Python exporter using the Discord REST API with a **bot token**:

```bash
DISCORD_BOT_TOKEN=... python export_discord.py --guild-id <GUILD_ID>
```

The bot must be a member of the guild with **Read Message History** on the target
channels. Omit `--channels` to export all readable text/announcement channels.

## Notes & limits

- Respect Discord rate limits; both options back off on HTTP 429.
- A bot only sees channels it has been granted access to — this is the desired
  behavior (it naturally excludes private spaces).
- Using a personal **user** token to scrape is against Discord's ToS; prefer a bot token.
- Record any channels you could not access in `../../meta/KNOWN_GAPS.md`.

Then normalize:

```bash
TEC_PSEUDONYM_SALT=$SALT python normalize_discord.py --roster ../../meta/redaction_roster.txt --authors hash
```
