"""
Discord Great Buildings Bot
Main bot file with command handlers and Discord client setup.
"""

import os
import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv
import asyncio

from gb_data import initialize_gb_data, get_gb_data
from calculator import initialize_calculator, get_calculator
from interactive_features import create_gb_level_view, create_investment_view
from translations import translate_text, translate_gb_name
#import webserver

# Load environment variables
load_dotenv()

# Bot configuration
intents = discord.Intents.default()
# Note: message_content intent is not needed for slash commands
bot = commands.Bot(command_prefix='!', intents=intents)


@bot.event
async def on_ready():
    """Event triggered when bot is ready."""
    print(f'{bot.user} has connected to Discord!')
    
    # Initialize data and calculator
    try:
        initialize_gb_data()
        initialize_calculator()
        print(translate_text("GB data and calculator initialized successfully!"))
    except Exception as e:
        print(translate_text("Error initializing data: {}", str(e)))
    
    # Sync slash commands
    try:
        synced = await bot.tree.sync()
        print(translate_text("Synced {} command(s)", len(synced)))
    except Exception as e:
        print(translate_text("Failed to sync commands: {}", str(e)))


@bot.tree.command(name="gb", description=translate_text("Get information about a Great Building"))
@app_commands.describe(
    name=translate_text("Name of the Great Building")
)
async def gb_command(interaction: discord.Interaction, name: str):
    """Display GB information (age, size, build cost)."""
    try:
        gb_data = get_gb_data()
        gb_info = gb_data.get_gb_basic_info(name)
        
        if not gb_info:
            # Try to find similar names
            suggestions = gb_data.search_gb_names(name, limit=5)
            if suggestions:
                suggestion_text = "\n".join(f"• {translate_gb_name(s)}" for s in suggestions)
                await interaction.response.send_message(
                    translate_text("Great Building '{}' not found. Did you mean one of these?", name) + f"\n{suggestion_text}",
                    ephemeral=True
                )
            else:
                await interaction.response.send_message(
                    translate_text("Great Building '{}' not found", name),
                    ephemeral=True
                )
            return
        
        # Create embed
        embed = discord.Embed(
            title=f"🏛️ {translate_gb_name(gb_info['name'])}",
            color=0x00ff00
        )
        
        embed.add_field(
            name="Âge",
            value=translate_text(gb_info['age']),
            inline=True
        )
        
        size = gb_info['size']
        if size:
            embed.add_field(
                name="Taille",
                value=f"{size.get('length', '?')}x{size.get('width', '?')}",
                inline=True
            )
        
        build_cost = gb_info['buildCost']
        if build_cost:
            cost_text = []
            for resource, amount in build_cost.items():
                cost_text.append(f"{resource.title()}: {amount}")
            
            embed.add_field(
                name="Coût de Construction",
                value="\n".join(cost_text),
                inline=False
            )
        
        await interaction.response.send_message(embed=embed)
        
    except Exception as e:
        await interaction.response.send_message(
            translate_text("An error occurred: {}", str(e)),
            ephemeral=True
        )


@bot.tree.command(name="gb_list", description=translate_text("List Great Buildings, optionally filtered by age"))
@app_commands.describe(
    age=translate_text("Filter by age (optional)")
)
async def gb_list_command(interaction: discord.Interaction, age: str = None):
    """List all GBs or filter by age."""
    try:
        gb_data = get_gb_data()
        
        if age:
            gb_names = gb_data.get_gbs_by_age(age)
            if not gb_names:
                # Show available ages
                available_ages = gb_data.get_ages()
                await interaction.response.send_message(
                    translate_text("Age '{}' not found. Available ages:", age) + "\n" + 
                    "\n".join(f"• {translate_text(a)}" for a in available_ages),
                    ephemeral=True
                )
                return
        else:
            gb_names = gb_data.get_gb_names()
        
        # Create embed
        embed = discord.Embed(
            title=f"🏛️ {translate_text('Great Buildings')}{f' ({translate_text(age)})' if age else ''}",
            color=0x0099ff
        )
        
        # Split into chunks if too many
        if len(gb_names) > 25:
            chunks = [gb_names[i:i+25] for i in range(0, len(gb_names), 25)]
            for i, chunk in enumerate(chunks):
                embed.add_field(
                    name=translate_text("GBs {}-{}", i*25+1, min((i+1)*25, len(gb_names))),
                    value="\n".join(f"• {translate_gb_name(name)}" for name in chunk),
                    inline=False
                )
        else:
            embed.add_field(
                name=translate_text("Great Buildings"),
                value="\n".join(f"• {translate_gb_name(name)}" for name in gb_names),
                inline=False
            )
        
        embed.set_footer(text=f"{translate_text('Total')}: {len(gb_names)} {translate_text('Great Buildings')}")
        
        await interaction.response.send_message(embed=embed)
        
    except Exception as e:
        await interaction.response.send_message(
            translate_text("An error occurred: {}", str(e)),
            ephemeral=True
        )


@bot.tree.command(name="gb_level", description=translate_text("Show specific level cost and rewards for a Great Building"))
@app_commands.describe(
    name=translate_text("Name of the Great Building"),
    level=translate_text("Level to display (1-based)")
)
async def gb_level_command(interaction: discord.Interaction, name: str, level: int):
    """Show specific level cost and rewards."""
    try:
        gb_data = get_gb_data()
        calculator = get_calculator()
        
        # Get level data
        level_data = gb_data.get_gb_level_data(name, level)
        if not level_data:
            await interaction.response.send_message(
                translate_text("Level {} not found for Great Building '{}'", level, name),
                ephemeral=True
            )
            return
        
        # Get rewards
        rewards = gb_data.get_gb_rewards(name, level)
        if not rewards:
            await interaction.response.send_message(
                translate_text("No reward data found for {} level {}", name, level),
                ephemeral=True
            )
            return
        
        # Create embed
        embed = discord.Embed(
            title=f"🏛️ {translate_gb_name(name)} - Niveau {level-1} → {level}",
            color=0xff9900
        )
        
        level_cost = level_data.get('cost', 0)
        embed.add_field(
            name=translate_text("Level Cost"),
            value=f"{calculator.format_number(level_cost)} <:PFs:1210222169045475380>",
            inline=False
        )
        
        # Add reward positions
        reward_text = []
        for i, reward in enumerate(rewards, 1):
            fp = reward.get('fp', 0)
            bp = reward.get('bp', 0)
            medals = reward.get('medals', 0)
                        
            reward_line = f"**P{i}:** {fp} <:PFs:1210222169045475380>"
            if bp > 0:
                reward_line += f", {bp} <:plans:1138609028084281456>"
            if medals > 0:
                reward_line += f", {medals} <:medailles:1427350765780860988>"
            
            reward_text.append(reward_line)
        
        embed.add_field(
            name=translate_text("Rewards"),
            value="\n".join(reward_text),
            inline=False
        )
        
        # Get max level for footer
        gb_data = get_gb_data()
        gb_detailed = gb_data.gbs_data.get(name)
        max_level = len(gb_detailed.get('levels', [])) if gb_detailed else 1
        
        # Add footer with level range info
        embed.set_footer(text=f"Niveau 1 → {max_level} disponible")
        
        # Add interactive level browsing
        view = create_gb_level_view(name, level)
        await interaction.response.send_message(embed=embed, view=view)
        
    except Exception as e:
        await interaction.response.send_message(
            translate_text("An error occurred: {}", str(e)),
            ephemeral=True
        )


@bot.tree.command(name="invest", description=translate_text("Calculate FP investment profitability for a range of levels"))
@app_commands.describe(
    gb_name=translate_text("Name of the Great Building"),
    from_level=translate_text("Starting level (1-based)"),
    to_level=translate_text("Ending level (inclusive)"),
    ratio=translate_text("FP value ratio (default: 1.9, range: 0.0-2.0)")
)
async def invest_command(interaction: discord.Interaction, gb_name: str, from_level: int, to_level: int, ratio: float = 1.9):
    """Calculate if investment is profitable for a range of levels."""
    try:
        calculator = get_calculator()
        
        # Validate inputs
        if not (0.0 <= ratio <= 2.0):
            await interaction.response.send_message(
                translate_text("Ratio must be between 0.0 and 2.0"),
                ephemeral=True
            )
            return
        
        if from_level > to_level:
            await interaction.response.send_message(
                translate_text("From level must be less than or equal to to level"),
                ephemeral=True
            )
            return
        
        if from_level < 1:
            await interaction.response.send_message(
                translate_text("Levels must be 1 or higher"),
                ephemeral=True
            )
            return
        
        # Calculate investment for level range
        result = calculator.calculate_level_range_investment(gb_name, from_level, to_level, ratio)
        
        # Create embed
        color = 0x00ff00 if result['is_profitable'] else 0xff0000
        embed = discord.Embed(
            title=f"💰 {translate_text('Investment Analysis')} - {translate_gb_name(result['gb_name'])}",
            color=color
        )
        
        embed.add_field(
            name=f"{translate_text('Level Range')} - {result['total_levels_available']} {translate_text('total available')}",
            value=translate_text("Levels {} to {} ({} levels)", result['from_level'], result['to_level'], result['level_count']),
            inline=True
        )
        
        embed.add_field(
            name=translate_text("Ratio"),
            value=f"{result['ratio']}x",
            inline=True
        )
        
        embed.add_field(
            name=translate_text("Total Cost"),
            value=f"{calculator.format_number(result['total_cost'])} <:PFs:1210222169045475380>",
            inline=True
        )
        
        embed.add_field(
            name=translate_text("FPs saved"),
            value=f"{calculator.format_number(int(result['total_reward_fp']))} <:PFs:1210222169045475380>",
            inline=True
        )
        
        # User Cost (Total Investment Cost - Total Reward Value)
        user_cost = result['total_cost'] - result['total_reward_fp']
        user_cost_text = calculator.format_profit(-user_cost)  # Negative because it's cost
        
        embed.add_field(
            name=translate_text("User Cost"),
            value=f"{user_cost_text} <:PFs:1210222169045475380>",
            inline=True
        )
        
        # Bonus rewards per position
        if result.get('position_rewards'):
            position_text = []
            for pos_data in result['position_rewards']:
                position = pos_data['position']
                total_bp = pos_data['total_bp']
                total_medals = pos_data['total_medals']
                
                pos_line = f"**P{position}:**"
                if total_bp > 0:
                    pos_line += f" {calculator.format_number(int(total_bp))} <:plans:1138609028084281456>"
                if total_medals > 0:
                    pos_line += f" + {calculator.format_number(int(total_medals))} <:medailles:1427350765780860988>"
                
                position_text.append(pos_line)
            
            embed.add_field(
                name=translate_text("Total Bonus Rewards per Position"),
                value="\n".join(position_text),
                inline=False
            )
        
        
        await interaction.response.send_message(embed=embed)
        
    except ValueError as e:
        await interaction.response.send_message(
            str(e),
            ephemeral=True
        )
    except Exception as e:
        await interaction.response.send_message(
            translate_text("An error occurred: {}", str(e)),
            ephemeral=True
        )


# Autocomplete functions
@gb_command.autocomplete('name')
async def gb_name_autocomplete(interaction: discord.Interaction, current: str) -> list[app_commands.Choice[str]]:
    """Autocomplete for GB names."""
    try:
        gb_data = get_gb_data()
        matches = gb_data.search_gb_names(current, limit=25)
        return [app_commands.Choice(name=translate_gb_name(match), value=match) for match in matches]
    except:
        return []


@gb_list_command.autocomplete('age')
async def age_autocomplete(interaction: discord.Interaction, current: str) -> list[app_commands.Choice[str]]:
    """Autocomplete for ages."""
    try:
        gb_data = get_gb_data()
        ages = gb_data.get_ages()
        matches = [age for age in ages if current.lower() in age.lower()]
        return [app_commands.Choice(name=translate_text(age), value=age) for age in matches[:25]]
    except:
        return []


@gb_level_command.autocomplete('name')
async def gb_level_name_autocomplete(interaction: discord.Interaction, current: str) -> list[app_commands.Choice[str]]:
    """Autocomplete for GB names in level command."""
    try:
        gb_data = get_gb_data()
        matches = gb_data.search_gb_names(current, limit=25)
        return [app_commands.Choice(name=translate_gb_name(match), value=match) for match in matches]
    except:
        return []


@invest_command.autocomplete('gb_name')
async def invest_gb_name_autocomplete(interaction: discord.Interaction, current: str) -> list[app_commands.Choice[str]]:
    """Autocomplete for GB names in invest command."""
    try:
        gb_data = get_gb_data()
        matches = gb_data.search_gb_names(current, limit=25)
        return [app_commands.Choice(name=translate_gb_name(match), value=match) for match in matches]
    except:
        return []


if __name__ == "__main__":
    # Get Discord token from environment
    token = os.getenv('DISCORD_TOKEN')
    if not token:
        print(translate_text("Error: DISCORD_TOKEN not found in environment variables"))
        print(translate_text("Please create a .env file with your Discord bot token"))
        exit(1)
    
    # Run the bot
    try:
        #webserver.keep_alive()
        bot.run(token)
    except discord.LoginFailure:
        print(translate_text("Error: Invalid Discord token"))
    except Exception as e:
        print(translate_text("Error starting bot: {}", str(e)))
