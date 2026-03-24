"""
Interactive features for the Discord bot.
Includes buttons, dropdowns, and enhanced UX components.
"""

import discord
from discord import app_commands
from typing import List, Dict, Any
from gb_data import get_gb_data
from calculator import get_calculator
from translations import translate_text, translate_gb_name


class GBLevelView(discord.ui.View):
    """View for browsing GB levels with buttons."""
    
    def __init__(self, gb_name: str, current_level: int = 1):
        super().__init__(timeout=300)
        self.gb_name = gb_name
        self.current_level = current_level
        self.gb_data = get_gb_data()
        self.calculator = get_calculator()
        
        # Get actual max level for this GB
        self.max_level = self._get_max_level()
        
        # Update button states
        self.update_buttons()
    
    def _get_max_level(self) -> int:
        """Get the actual maximum level available for this GB."""
        gb_data = self.gb_data.gbs_data.get(self.gb_name)
        if gb_data:
            levels = gb_data.get('levels', [])
            return len(levels)
        return 1
    
    def update_buttons(self):
        """Update button states based on current level."""
        # Clear existing buttons
        self.clear_items()
        
        # Previous level button
        prev_button = discord.ui.Button(
            label="◀ Previous",
            style=discord.ButtonStyle.secondary,
            disabled=self.current_level <= 1
        )
        prev_button.callback = self.previous_level
        self.add_item(prev_button)
        
        # Level info button
        level_button = discord.ui.Button(
            label=f"Niveau {self.current_level-1} → {self.current_level}",
            style=discord.ButtonStyle.primary,
            disabled=True
        )
        self.add_item(level_button)
        
        # Next level button
        next_button = discord.ui.Button(
            label="Next ▶",
            style=discord.ButtonStyle.secondary,
            disabled=self.current_level >= self.max_level
        )
        next_button.callback = self.next_level
        self.add_item(next_button)
        
    
    async def previous_level(self, interaction: discord.Interaction):
        """Go to previous level."""
        if self.current_level > 1:
            self.current_level -= 1
            self.update_buttons()
            await self.update_embed(interaction)
    
    async def next_level(self, interaction: discord.Interaction):
        """Go to next level."""
        if self.current_level < self.max_level:
            self.current_level += 1
            self.update_buttons()
            await self.update_embed(interaction)
    
    
    async def update_embed(self, interaction: discord.Interaction):
        """Update the embed with current level data."""
        try:
            level_data = self.gb_data.get_gb_level_data(self.gb_name, self.current_level)
            if not level_data:
                await interaction.response.send_message(
                    f"Level {self.current_level} not found for {self.gb_name}",
                    ephemeral=True
                )
                return
            
            rewards = self.gb_data.get_gb_rewards(self.gb_name, self.current_level)
            if not rewards:
                await interaction.response.send_message(
                    f"No reward data found for {self.gb_name} level {self.current_level}",
                    ephemeral=True
                )
                return
            
            # Create updated embed
            embed = discord.Embed(
                title=f"🏛️ {translate_gb_name(self.gb_name)} - Niveau {self.current_level-1} → {self.current_level}",
                color=0xff9900
            )
            
            level_cost = level_data.get('cost', 0)
            embed.add_field(
                name=translate_text("Level Cost"),
                value=f"{self.calculator.format_number(level_cost)} <:PFs:1427330641820647494>",
                inline=False
            )
            
            # Add reward positions
            reward_text = []
            for i, reward in enumerate(rewards, 1):
                fp = reward.get('fp', 0)
                bp = reward.get('bp', 0)
                medals = reward.get('medals', 0)
                
                position_cost = self.calculator._calculate_position_cost(level_cost, i)
                
                reward_line = f"**P{i}:** {fp} <:PFs:1427330641820647494>"
                if bp > 0:
                    reward_line += f", {bp} <:plans:1427330643901288680>"
                if medals > 0:
                    reward_line += f", {medals} {translate_text('Medals')}"
                if position_cost > 0:
                    reward_line += f" ({translate_text('Cost')}: {self.calculator.format_number(position_cost)} <:PFs:1427330641820647494>)"
                
                reward_text.append(reward_line)
            
            embed.add_field(
                name=translate_text("Rewards"),
                value="\n".join(reward_text),
                inline=False
            )
            
            # Add footer with level range info
            embed.set_footer(text=f"Niveau 1 → {self.max_level} disponible")
            
            await interaction.response.edit_message(embed=embed, view=self)
            
        except Exception as e:
            await interaction.response.send_message(
                f"Error updating level: {str(e)}",
                ephemeral=True
            )


class InvestmentRatioModal(discord.ui.Modal):
    """Modal for custom investment ratio input."""
    
    def __init__(self, gb_name: str, level: int, position: int):
        super().__init__(title="Custom Investment Ratio")
        self.gb_name = gb_name
        self.level = level
        self.position = position
        
        self.ratio_input = discord.ui.TextInput(
            label="FP Value Ratio",
            placeholder="Enter ratio (0.0 - 2.0, default: 1.9)",
            default="1.9",
            max_length=4,
            required=True
        )
        self.add_item(self.ratio_input)
    
    async def on_submit(self, interaction: discord.Interaction):
        """Handle ratio submission."""
        try:
            ratio = float(self.ratio_input.value)
            
            if not (0.0 <= ratio <= 2.0):
                await interaction.response.send_message(
                    "Ratio must be between 0.0 and 2.0",
                    ephemeral=True
                )
                return
            
            # Calculate investment with custom ratio
            calculator = get_calculator()
            result = calculator.calculate_investment(
                self.gb_name, self.level, self.position, ratio
            )
            
            # Create embed
            color = 0x00ff00 if result['is_profitable'] else 0xff0000
            embed = discord.Embed(
                title=f"💰 Custom Investment Analysis - {result['gb_name']}",
                color=color
            )
            
            embed.add_field(
                name="Level & Position",
                value=f"Level {result['level']}, Position {result['position']}",
                inline=True
            )
            
            embed.add_field(
                name="Custom Ratio",
                value=f"{result['ratio']}x",
                inline=True
            )
            
            embed.add_field(
                name="ROI",
                value=f"{result['roi_percentage']:.1f}%",
                inline=True
            )
            
            embed.add_field(
                name="Investment Cost",
                value=f"{calculator.format_number(result['position_cost'])} FP",
                inline=True
            )
            
            embed.add_field(
                name="Reward Value",
                value=f"{calculator.format_number(result['reward_fp'])} FP × {result['ratio']} = {calculator.format_number(int(result['fp_value']))} FP",
                inline=True
            )
            
            profit_text = calculator.format_profit(result['net_profit'])
            profit_emoji = "📈" if result['is_profitable'] else "📉"
            
            embed.add_field(
                name="Net Profit/Loss",
                value=f"{profit_emoji} {profit_text} FP",
                inline=True
            )
            
            # Recommendation
            recommendation = "✅ **Profitable investment!**" if result['is_profitable'] else "❌ **Not profitable**"
            embed.add_field(
                name="Recommendation",
                value=recommendation,
                inline=False
            )
            
            await interaction.response.send_message(embed=embed)
            
        except ValueError:
            await interaction.response.send_message(
                "Invalid ratio format. Please enter a number between 0.0 and 2.0",
                ephemeral=True
            )
        except Exception as e:
            await interaction.response.send_message(
                f"Error calculating investment: {str(e)}",
                ephemeral=True
            )


class InvestmentView(discord.ui.View):
    """View for investment analysis with custom ratio option."""
    
    def __init__(self, gb_name: str, level: int, position: int):
        super().__init__(timeout=300)
        self.gb_name = gb_name
        self.level = level
        self.position = position
    
    @discord.ui.button(label="Custom Ratio", style=discord.ButtonStyle.secondary, emoji="⚙️")
    async def custom_ratio(self, interaction: discord.Interaction, button: discord.ui.Button):
        """Open custom ratio modal."""
        modal = InvestmentRatioModal(self.gb_name, self.level, self.position)
        await interaction.response.send_modal(modal)
    


def create_gb_level_view(gb_name: str, level: int = 1) -> GBLevelView:
    """Create a GB level browsing view."""
    return GBLevelView(gb_name, level)


def create_investment_view(gb_name: str, level: int, position: int) -> InvestmentView:
    """Create an investment analysis view."""
    return InvestmentView(gb_name, level, position)
