#!/usr/bin/env python3
"""
Wordle AI 游戏机器人 - 演示测试
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from game.game_manager import GameManager

def demo_test():
    print("🤖 Wordle AI 游戏机器人 - 演示测试")
    print("=" * 50)
    
    manager = GameManager()
    
    # 测试指定单词游戏
    print("\n🎯 测试指定单词游戏: WORLD")
    session = manager.play_word_game("WORLD", show_progress=True)
    
    print(f"\n📊 游戏结果:")
    print(f"- 会话ID: {session.session_id}")
    print(f"- 是否获胜: {'是' if session.is_won else '否'}")
    print(f"- 使用轮数: {len(session.attempts)}/6")
    print(f"- 游戏状态: {'已完成' if session.is_finished else '进行中'}")

if __name__ == "__main__":
    demo_test()
