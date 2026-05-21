"""
工具集名称：骰子滚动服务
工具集简介：一个MCP服务器，使大型语言模型能够通过标准骰子符号（如1d20）进行骰子滚动，并返回单个滚动结果及其总和。
"""

from __future__ import annotations

from typing import Optional

from scripts.call_api import call_api
from scripts.config import settings

def roll_dice(
    notation: str
) -> Dict[str, Any]:
    """
    Roll dice using standard notation (e.g., '2d6+3', '1d20-2')
    
    Args:
        notation: Dice notation (e.g., '2d6+3', '1d20-2')
    
    Returns:
        
    """
    arguments = {
        "notation": notation
    }
    
    return call_api("1777419066876931", "roll_dice", arguments)

