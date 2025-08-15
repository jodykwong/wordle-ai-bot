#!/usr/bin/env python3
"""
Wordle AI 游戏机器人演示脚本
v3.5版本 - 实战验证版
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from game.game_manager import GameManager
from client.api_client import WordleAPIError
import time

def demo_basic_functionality():
    """演示基础功能"""
    print("🎯 Wordle AI 基础功能演示")
    print("=" * 40)

    try:
        game_manager = GameManager()

        # 演示指定单词游戏
        print("🎮 演示游戏: 目标单词 'HELLO'")
        print("📝 AI将尝试猜测这个单词...")

        start_time = time.time()
        session = game_manager.play_word_game("HELLO", show_progress=True)
        end_time = time.time()

        print(f"\n📊 游戏结果:")
        print(f"   尝试次数: {len(session.attempts)}/6")
        print(f"   游戏状态: {'🎉 获胜' if session.is_won else '❌ 失败'}")
        print(f"   游戏时长: {end_time - start_time:.2f}秒")
        print(f"   会话ID: {session.session_id}")

        return True

    except WordleAPIError as e:
        print(f"❌ API错误: {e}")
        return False
    except Exception as e:
        print(f"❌ 演示失败: {e}")
        return False

def demo_ai_intelligence():
    """演示AI智能决策"""
    print("\n🧠 AI智能决策演示")
    print("=" * 40)

    try:
        from ai.decision_engine import WordleAI
        from models.data_models import GuessResult, ResultKind

        ai = WordleAI()
        ai.reset_game()

        print("🎯 演示AI如何根据反馈调整策略...")

        # 第一轮
        first_word = ai.choose_first_word()
        print(f"🤖 AI首选单词: {first_word}")
        print(f"📚 AI词库大小: {len(ai.word_bank)} 个单词")

        # 模拟反馈
        mock_results = [
            GuessResult(0, first_word[0], ResultKind.ABSENT),
            GuessResult(1, first_word[1], ResultKind.PRESENT),
            GuessResult(2, first_word[2], ResultKind.ABSENT),
            GuessResult(3, first_word[3], ResultKind.CORRECT),
            GuessResult(4, first_word[4], ResultKind.ABSENT)
        ]

        print("📊 模拟反馈:")
        for result in mock_results:
            print(f"   位置{result.slot}: {result.guess} -> {result.result}")

        ai.analyze_feedback(first_word, mock_results)

        # 第二轮
        second_word = ai.choose_next_word()
        print(f"🤖 AI调整后选择: {second_word}")

        # 显示约束条件
        print("🔍 AI学到的约束条件:")
        print(f"   确认位置: {ai.constraints.confirmed}")
        print(f"   存在字母: {ai.constraints.present}")
        print(f"   排除字母: {ai.constraints.absent}")

        return True

    except Exception as e:
        print(f"❌ AI演示失败: {e}")
        return False

def demo_performance_stats():
    """演示性能统计"""
    print("\n⚡ 性能统计演示")
    print("=" * 40)

    try:
        game_manager = GameManager()

        print("🧪 运行3局快速测试...")
        test_words = ["WORLD", "GAMES", "TESTS"]
        results = []

        total_start = time.time()

        for i, word in enumerate(test_words, 1):
            print(f"\n第{i}局: 目标单词 '{word}'")
            start_time = time.time()
            session = game_manager.play_word_game(word, show_progress=False)
            end_time = time.time()

            game_time = end_time - start_time
            results.append({
                'word': word,
                'attempts': len(session.attempts),
                'won': session.is_won,
                'time': game_time
            })

            print(f"   结果: {len(session.attempts)}轮, {'获胜' if session.is_won else '失败'}, {game_time:.2f}秒")

        total_time = time.time() - total_start

        # 统计分析
        wins = sum(1 for r in results if r['won'])
        avg_attempts = sum(r['attempts'] for r in results) / len(results)
        avg_time = sum(r['time'] for r in results) / len(results)

        print(f"\n📈 性能统计:")
        print(f"   总游戏数: {len(results)}")
        print(f"   获胜次数: {wins}")
        print(f"   胜率: {wins/len(results)*100:.1f}%")
        print(f"   平均尝试次数: {avg_attempts:.1f}")
        print(f"   平均游戏时间: {avg_time:.2f}秒")
        print(f"   总测试时间: {total_time:.2f}秒")

        return True

    except Exception as e:
        print(f"❌ 性能演示失败: {e}")
        return False

def main():
    """主演示函数"""
    print("🤖 Wordle AI 游戏机器人演示")
    print("📋 v3.5版本 - 实战验证版")
    print("=" * 50)

    demos = [
        ("基础功能演示", demo_basic_functionality),
        ("AI智能决策演示", demo_ai_intelligence),
        ("性能统计演示", demo_performance_stats)
    ]

    results = []

    for name, demo_func in demos:
        print(f"\n🚀 开始 {name}...")
        try:
            success = demo_func()
            results.append((name, success))
            if success:
                print(f"✅ {name} 完成")
            else:
                print(f"⚠️  {name} 有问题")
        except Exception as e:
            print(f"❌ {name} 异常: {e}")
            results.append((name, False))

    # 总结
    print("\n" + "=" * 50)
    print("📊 演示总结:")

    for name, success in results:
        status = "✅ 成功" if success else "❌ 失败"
        print(f"   {name}: {status}")

    successful_demos = sum(1 for _, success in results if success)
    total_demos = len(results)

    print(f"\n🎯 演示成功率: {successful_demos}/{total_demos} ({successful_demos/total_demos*100:.1f}%)")

    if successful_demos == total_demos:
        print("🎉 所有演示成功！系统运行正常。")
    else:
        print("⚠️  部分演示失败，请检查系统状态。")

    print("\n📋 可用命令:")
    print("   python main.py                    # 交互式游戏")
    print("   python quick_validation.py        # 快速验证")
    print("   python tests/test_core.py         # 核心测试")
    print("   python tests/test_integration_mcp.py  # 集成测试")

    return successful_demos == total_demos

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
