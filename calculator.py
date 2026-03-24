"""
FP investment calculator for Great Buildings.
Handles profit/loss calculations with customizable ratios.
"""

from typing import Dict, Any, Optional, Tuple
from gb_data import get_gb_data


class InvestmentCalculator:
    """Calculates FP investment profitability for Great Buildings."""
    
    def __init__(self):
        self.gb_data = get_gb_data()
    
    def calculate_investment(self, gb_name: str, level: int, position: int, ratio: float = 1.9) -> Dict[str, Any]:
        """
        Calculate investment profitability for a GB level and position.
        
        Args:
            gb_name: Name of the Great Building
            level: Level to invest in (1-based)
            position: Reward position to secure (1-5)
            ratio: FP value ratio (default 1.9, range 0.0-2.0)
        
        Returns:
            Dictionary with calculation results
        """
        # Validate inputs
        if not (0.0 <= ratio <= 2.0):
            raise ValueError("Ratio must be between 0.0 and 2.0")
        
        if not (1 <= position <= 5):
            raise ValueError("Position must be between 1 and 5")
        
        # Check if GB exists in gbsData
        gb_data = self.gb_data.gbs_data.get(gb_name)
        if not gb_data:
            raise ValueError(f"Great Building '{gb_name}' not found")
        
        # Get level data
        level_data = self.gb_data.get_gb_level_data(gb_name, level)
        if not level_data:
            raise ValueError(f"Level {level} not found for {gb_name}")
        
        # Get reward data
        reward_data = self.gb_data.get_gb_reward_at_position(gb_name, level, position)
        if not reward_data:
            raise ValueError(f"Position {position} not found for {gb_name} level {level}")
        
        # Calculate costs and rewards
        level_cost = level_data.get('cost', 0)
        reward_fp = reward_data.get('fp', 0)
        reward_bp = reward_data.get('bp', 0)
        reward_medals = reward_data.get('medals', 0)
        
        # Calculate position cost (simplified - assumes equal distribution)
        # In reality, this would need more complex logic based on current GB state
        position_cost = self._calculate_position_cost(level_cost, position)
        
        # Calculate value and profit
        fp_value = reward_fp * ratio
        net_profit = fp_value - position_cost
        
        # Determine if profitable
        is_profitable = net_profit > 0
        
        return {
            'gb_name': gb_name,
            'level': level,
            'position': position,
            'ratio': ratio,
            'level_cost': level_cost,
            'position_cost': position_cost,
            'reward_fp': reward_fp,
            'reward_bp': reward_bp,
            'reward_medals': reward_medals,
            'fp_value': fp_value,
            'net_profit': net_profit,
            'is_profitable': is_profitable,
            'roi_percentage': (net_profit / position_cost * 100) if position_cost > 0 else 0
        }
    
    def _calculate_position_cost(self, level_cost: int, position: int) -> int:
        """
        Calculate the FP cost needed to secure a specific position.
        This is a simplified calculation - in reality, it depends on current GB state.
        """
        # Simplified position costs based on typical GB investment patterns
        position_multipliers = {
            1: 0.5,   # 1st place typically costs ~50% of level cost
            2: 0.3,   # 2nd place typically costs ~30% of level cost
            3: 0.15,  # 3rd place typically costs ~15% of level cost
            4: 0.05,  # 4th place typically costs ~5% of level cost
            5: 0.0    # 5th place is usually free
        }
        
        multiplier = position_multipliers.get(position, 0.0)
        return int(level_cost * multiplier)
    
    def get_level_summary(self, gb_name: str, level: int) -> Dict[str, Any]:
        """Get a summary of all positions for a specific level."""
        level_data = self.gb_data.get_gb_level_data(gb_name, level)
        if not level_data:
            raise ValueError(f"Level {level} not found for {gb_name}")
        
        level_cost = level_data.get('cost', 0)
        rewards = level_data.get('reward', [])
        
        position_summaries = []
        for i, reward in enumerate(rewards, 1):
            position_cost = self._calculate_position_cost(level_cost, i)
            position_summaries.append({
                'position': i,
                'cost': position_cost,
                'reward_fp': reward.get('fp', 0),
                'reward_bp': reward.get('bp', 0),
                'reward_medals': reward.get('medals', 0)
            })
        
        return {
            'gb_name': gb_name,
            'level': level,
            'level_cost': level_cost,
            'positions': position_summaries
        }
    
    def compare_positions(self, gb_name: str, level: int, ratio: float = 1.9) -> Dict[str, Any]:
        """Compare profitability of all positions for a level."""
        level_summary = self.get_level_summary(gb_name, level)
        position_comparisons = []
        
        for pos_data in level_summary['positions']:
            try:
                calc_result = self.calculate_investment(
                    gb_name, level, pos_data['position'], ratio
                )
                position_comparisons.append({
                    'position': pos_data['position'],
                    'cost': pos_data['cost'],
                    'reward_fp': pos_data['reward_fp'],
                    'reward_bp': pos_data['reward_bp'],
                    'reward_medals': pos_data['reward_medals'],
                    'fp_value': calc_result['fp_value'],
                    'net_profit': calc_result['net_profit'],
                    'is_profitable': calc_result['is_profitable'],
                    'roi_percentage': calc_result['roi_percentage']
                })
            except ValueError:
                continue
        
        # Sort by profitability
        position_comparisons.sort(key=lambda x: x['net_profit'], reverse=True)
        
        return {
            'gb_name': gb_name,
            'level': level,
            'ratio': ratio,
            'level_cost': level_summary['level_cost'],
            'positions': position_comparisons
        }
    
    def format_number(self, number: int) -> str:
        """Format large numbers with commas."""
        return f"{number:,}"
    
    def format_profit(self, profit: float) -> str:
        """Format profit with appropriate sign and color indicator."""
        if profit > 0:
            return f"+{self.format_number(int(profit))}"
        else:
            return self.format_number(int(profit))
    
    def calculate_level_range_investment(self, gb_name: str, from_level: int, to_level: int, ratio: float = 1.9) -> Dict[str, Any]:
        """
        Calculate investment profitability for a range of GB levels.
        
        Args:
            gb_name: Name of the Great Building
            from_level: Starting level (1-based)
            to_level: Ending level (inclusive)
            ratio: FP value ratio (default 1.9, range 0.0-2.0)
        
        Returns:
            Dictionary with calculation results for the entire range
        """
        # Validate inputs
        if not (0.0 <= ratio <= 2.0):
            raise ValueError("Ratio must be between 0.0 and 2.0")
        
        if from_level > to_level:
            raise ValueError("From level must be less than or equal to to level")
        
        if from_level < 1:
            raise ValueError("Levels must be 1 or higher")
        
        # Check if GB exists in gbsData
        gb_data = self.gb_data.gbs_data.get(gb_name)
        if not gb_data:
            raise ValueError(f"Great Building '{gb_name}' not found")
        
        # Get total number of levels available
        levels = gb_data.get('levels', [])
        total_levels_available = len(levels)
        
        total_cost = 0
        total_reward_fp = 0
        total_reward_bp = 0
        total_reward_medals = 0
        level_details = []
        
        # Initialize position totals (P1-P5)
        position_totals = {}
        for pos in range(1, 6):
            position_totals[pos] = {
                'position': pos,
                'total_fp': 0,
                'total_bp': 0,
                'total_medals': 0
            }
        
        # Validate that to_level exists
        if to_level > total_levels_available:
            raise ValueError(f"Level {to_level} not available for {gb_name}. Maximum level is {total_levels_available}")
        
        # Calculate for each level in the range
        for level in range(from_level, to_level + 1):
            level_data = self.gb_data.get_gb_level_data(gb_name, level)
            if not level_data:
                continue  # Skip levels that don't exist
            
            level_cost = level_data.get('cost', 0)
            rewards = level_data.get('reward', [])
            
            # Calculate total rewards for this level (all positions) (applied ratio)
            level_reward_fp = 0
            level_reward_bp = 0
            level_reward_medals = 0
            
            # Add rewards to position totals (applied ratio)
            for pos_idx, reward in enumerate(rewards, 1):
                fp = reward.get('fp', 0) * ratio
                bp = reward.get('bp', 0) * ratio
                medals = reward.get('medals', 0) * ratio
                
                # Apply rounding to fp
                fp = round(fp, 0)
                bp = round(bp, 0)
                medals = round(medals, 0)
                
                level_reward_fp += fp
                level_reward_bp += bp
                level_reward_medals += medals
                
                # Add to position totals
                if pos_idx in position_totals:
                    position_totals[pos_idx]['total_fp'] += fp
                    position_totals[pos_idx]['total_bp'] += bp
                    position_totals[pos_idx]['total_medals'] += medals
            
            # Add to totals
            total_cost += level_cost
            total_reward_fp += level_reward_fp
            total_reward_bp += level_reward_bp
            total_reward_medals += level_reward_medals
            
            # Store level details
            level_details.append({
                'level': level,
                'cost': level_cost,
                'reward_fp': level_reward_fp,
                'reward_bp': level_reward_bp,
                'reward_medals': level_reward_medals
            })
        
        # Calculate total value and profit
        net_profit = total_reward_fp - total_cost
        
        # Determine if profitable
        is_profitable = net_profit > 0
        
        return {
            'gb_name': gb_name,
            'from_level': from_level,
            'to_level': to_level,
            'level_count': to_level - from_level + 1,
            'total_levels_available': total_levels_available,
            'ratio': ratio,
            'total_cost': total_cost,
            'total_reward_fp': total_reward_fp,
            'total_reward_bp': total_reward_bp,
            'total_reward_medals': total_reward_medals,
            'total_fp_value': total_reward_fp,
            'net_profit': net_profit,
            'is_profitable': is_profitable,
            'roi_percentage': (net_profit / total_cost * 100) if total_cost > 0 else 0,
            'level_details': level_details,
            'position_rewards': list(position_totals.values())
        }


# Global instance
calculator = None

def initialize_calculator():
    """Initialize the global calculator instance."""
    global calculator
    calculator = InvestmentCalculator()
    return calculator

def get_calculator() -> InvestmentCalculator:
    """Get the global calculator instance."""
    if calculator is None:
        raise RuntimeError("Calculator not initialized. Call initialize_calculator() first.")
    return calculator
