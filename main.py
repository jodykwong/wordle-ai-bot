#!/usr/bin/env python3
"""
Wordle AI 游戏机器人 - 主程序
支持每日游戏、随机游戏和指定单词游戏
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from game.game_manager import GameManager

def main():
    print("🤖 Wordle AI 游戏机器人")
    print("=" * 40)
    
    manager = GameManager()
    
    while True:
        print("\n请选择游戏模式:")
        print("1. 每日Wordle游戏")
        print("2. 随机Wordle游戏") 
        print("3. 指定单词游戏")
        print("4. 退出")
        
        choice = input("\n请输入选择 (1-4): ").strip()
        
        if choice == '1':
            print("\n🎯 开始每日Wordle游戏...")
            session = manager.play_daily_game()
            
        elif choice == '2':
            print("\n🎲 开始随机Wordle游戏...")
            session = manager.play_random_game()
            
        elif choice == '3':
            target_word = input("请输入目标单词 (5个字母): ").strip()
            if len(target_word) == 5 and target_word.isalpha():
                print(f"\n🎯 开始指定单词游戏: {target_word.upper()}")
                session = manager.play_word_game(target_word)
            else:
                print("❌ 请输入有效的5字母单词")
                continue
                
        elif choice == '4':
            print("👋 感谢使用Wordle AI游戏机器人！")
            break
            
        else:
            print("❌ 无效选择，请重新输入")
            continue
        
        # 询问是否继续
        if choice in ['1', '2', '3']:
            continue_game = input("\n是否继续游戏？(y/n): ").strip().lower()
            if continue_game not in ['y', 'yes', '是']:
                print("👋 感谢使用Wordle AI游戏机器人！")
                break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 游戏被用户中断，再见！")
    except Exception as e:
        print(f"\n❌ 程序出现错误: {e}")
        print("请检查网络连接和API服务状态")
