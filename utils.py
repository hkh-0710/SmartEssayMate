"""
工具函数
"""

import json
from datetime import datetime
from typing import Any

def save_state(state: Any, filename: str = "essay_state.json"):
    """保存论文状态"""
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(state.to_dict(), f, ensure_ascii=False, indent=2)
    print(f"状态已保存到 {filename}")

def load_state(filename: str = "essay_state.json") -> dict:
    """加载论文状态"""
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"未找到保存文件 {filename}")
        return {}

def format_timestamp() -> str:
    """格式化时间戳"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def estimate_reading_time(text: str, wpm: int = 200) -> int:
    """估算阅读时间（分钟）"""
    word_count = len(text.split())
    return max(1, word_count // wpm)

def print_separator(title: str = ""):
    """打印分隔线"""
    if title:
        print(f"\n{'='*60}")
        print(f" {title}")
        print(f"{'='*60}")
    else:
        print("\n" + "-"*60)