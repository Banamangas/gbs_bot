# Discord Great Buildings Bot

A Discord bot for Forge of Empires players that provides Great Building information and FP leveling cost calculations.

## Features

### 🏛️ Great Building Lookup
- **`/gb <name>`** - Get detailed information about any Great Building (age, size, build cost)
- **`/gb_list [age]`** - List all Great Buildings or filter by age
- **`/gb_level <name> <level>`** - View level cost and reward positions with interactive browsing

### 💰 FP Leveling Calculator
- **`/invest <gb_name> <from_level> <to_level> [ratio]`** - Calculate the FP cost to level a GB across a range of levels
  - **From/To Level:** Level range to calculate (inclusive)
  - **Ratio:** Default 1.9, range 0.0–2.0
  - **Total Cost:** Total FP required to level the GB across that range
  - **FPs saved:** FP contributed by investors (sum of all position rewards × ratio)
  - **User Cost:** What the GB owner pays net after investor contributions
  - **Bonus rewards per position:** Total BP and medals earned by each investor position across the range

### 🎮 Interactive Features
- **Autocomplete** for all GB names and ages
- **Interactive level browsing** with Previous/Next buttons
- **Investment analysis** with custom ratio input
- **Position comparison** showing all positions and their rewards
- **Embeds** with color coding and emojis

## Setup Instructions

### 1. Prerequisites
- Python 3.8 or higher
- Discord Bot Token (from [Discord Developer Portal](https://discord.com/developers/applications))

### 2. Installation

1. **Clone or download** this repository
2. **Create a virtual environment and install dependencies:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**
   - Copy `.env.example` to `.env`
   - Add your Discord bot token:
     ```
     DISCORD_TOKEN=your_bot_token_here
     ```

4. **Ensure the JSON data file is present:**
   - Make sure `gbs-3571d88.json` is in the same directory as `bot.py`

### 3. Discord Bot Setup

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Create a new application
3. Go to "Bot" section and create a bot
4. Copy the bot token and add it to your `.env` file
5. Enable the following bot permissions:
   - Send Messages
   - Use Slash Commands
   - Embed Links
   - Add Reactions
   - Use External Emojis

6. **Invite the bot to your server:**
   - Go to OAuth2 > URL Generator
   - Select "bot" and "applications.commands" scopes
   - Select the permissions listed above
   - Use the generated URL to invite the bot

### 4. Running the Bot

```bash
source venv/bin/activate
python bot.py
```

The bot will:
- Load the Great Buildings data
- Initialize the calculator
- Sync slash commands
- Connect to Discord

## Command Examples

### Basic Lookup Commands

```
/gb Observatory
/gb_list
/gb_list age:IndustrialAge
/gb_level Observatory 10
```

### FP Leveling Calculator

```
/invest Observatory 1 10
/invest Observatory 1 10 ratio:2.0
/invest Observatory 1 10 ratio:1.5
```

### Interactive Features

- Use the **Previous/Next** buttons when viewing GB levels
- Click **"Analyze Investment"** to see all position breakdowns
- Use **"Custom Ratio"** button to input your own FP value ratio
- Click **"Compare All Positions"** to see per-position reward totals

## How the FP Leveling Calculation Works

The `/invest` command shows what it costs a GB owner to level their building across a range of levels, taking into account the FP that investors contribute.

```
User Cost = Total Level Cost − FPs Saved
FPs Saved = Sum of all position reward FPs × Ratio
```

### What each field means
- **Total Cost:** The total FP required to level the GB from level X to Y
- **FPs saved:** The FP that investors collectively contribute (each position's reward FP × ratio = the FP an investor puts in to secure that position at the given market rate)
- **User Cost:** The net FP the GB owner must fund — what remains after investor contributions
- **Total Bonus Rewards per Position:** Cumulative BP and medals that each position (P1–P5) earns across the entire level range

### Ratio Explanation
The ratio represents the market rate: how much FP an investor puts in per 1 FP they receive as a reward. Common values:
- **1.9** (default) — standard market rate
- **2.0** — high-value FP (investors pay more per reward FP)
- **1.5** — lower-value FP (investors pay less per reward FP)
- **1.0** — investors break even

A higher ratio means more FP saved for the owner (investors contribute more per reward FP).

## Data Structure

The bot uses the `gbs-3571d88.json` file which contains:
- **GB Information:** Age, size, build costs
- **Level Data:** FP costs and reward positions
- **Reward Details:** FP, BP, and Medals for each position

## Troubleshooting

### Common Issues

1. **"GB data not initialized" error:**
   - Ensure `gbs-3571d88.json` is in the same directory as `bot.py`

2. **"Invalid Discord token" error:**
   - Check your `.env` file has the correct token
   - Ensure the token is from the Bot section, not the Client Secret

3. **Commands not appearing:**
   - Wait a few minutes for slash commands to sync
   - Try restarting the bot
   - Check bot permissions in your server

4. **"Great Building not found" error:**
   - Use autocomplete to see available GB names
   - Try partial names (e.g., "Observ" for "Observatory")

### Getting Help

If you encounter issues:
1. Check the console output for error messages
2. Verify all files are in the correct locations
3. Ensure your Discord bot has the required permissions
4. Make sure the JSON data file is valid and complete

## Contributing

Feel free to submit issues or pull requests to improve the bot!

## License

This project is open source. The Great Buildings data is from Forge of Empires.
