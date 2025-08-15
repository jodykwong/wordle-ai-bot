#!/usr/bin/env python3
"""
使用MCP工具的集成测试
替代直接Playwright调用，使用API客户端进行集成测试
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from base_test import BaseTest
from client.api_client import WordleAPIClient, WordleAPIError
from game.game_manager import GameManager
import time

def test_api_endpoints_integration():
    """测试API端点集成"""
    test = BaseTest("API端点集成测试")

    try:
        client = WordleAPIClient()

        # 测试每日API
        results = client.guess_daily("HELLO")
        test.assert_equal(len(results), 5, "每日API返回5个结果")
        test.assert_true(all(hasattr(r, 'slot') for r in results), "每日API结果包含slot")
        test.assert_true(all(hasattr(r, 'guess') for r in results), "每日API结果包含guess")
        test.assert_true(all(hasattr(r, 'result') for r in results), "每日API结果包含result")

        # 测试指定单词API
        results = client.guess_word("HOUSE", "MOUSE")
        test.assert_equal(len(results), 5, "指定单词API返回5个结果")
        test.assert_true(results[1].result.value == "correct", "MOUSE vs HOUSE: O位置正确")
        test.assert_true(results[2].result.value == "correct", "MOUSE vs HOUSE: U位置正确")
        test.assert_true(results[3].result.value == "correct", "MOUSE vs HOUSE: S位置正确")
        test.assert_true(results[4].result.value == "correct", "MOUSE vs HOUSE: E位置正确")

        # 测试随机API
        results = client.guess_random("WORLD")
        test.assert_equal(len(results), 5, "随机API返回5个结果")

        # 测试错误处理
        try:
            client.guess_daily("ABC")  # 长度错误
            test.assert_true(False, "应该抛出长度错误异常")
        except WordleAPIError:
            test.assert_true(True, "正确处理长度错误")

        try:
            client.guess_daily("12345")  # 非字母
            test.assert_true(False, "应该抛出非字母异常")
        except WordleAPIError:
            test.assert_true(True, "正确处理非字母错误")

    except Exception as e:
        test.assert_true(False, f"API集成测试异常: {e}")

    return test.summary()

def test_complete_game_integration():
    """测试完整游戏集成"""
    test = BaseTest("完整游戏集成测试")

    try:
        manager = GameManager()

        # 测试指定单词游戏
        session = manager.play_word_game("TESTS", show_progress=False)

        test.assert_true(session.session_id != "", "游戏会话ID生成")
        test.assert_true(len(session.attempts) > 0, "至少有一次尝试")
        test.assert_true(len(session.attempts) <= 6, "尝试次数不超过6次")
        test.assert_true(session.is_finished, "游戏已结束")
        test.assert_equal(session.target_word, "TESTS", "目标单词正确设置")

        # 验证每次尝试的结果格式
        for i, attempt in enumerate(session.attempts):
            test.assert_equal(len(attempt), 5, f"第{i+1}次尝试有5个结果")
            for j, result in enumerate(attempt):
                test.assert_true(0 <= result.slot <= 4, f"第{i+1}次尝试第{j+1}个结果slot范围正确")
                test.assert_true(result.guess.isalpha(), f"第{i+1}次尝试第{j+1}个结果guess是字母")

        # 测试随机游戏
        session2 = manager.play_random_game(show_progress=False)
        test.assert_true(session2.session_id != session.session_id, "不同游戏会话ID不同")
        test.assert_true(len(session2.attempts) > 0, "随机游戏至少有一次尝试")

    except Exception as e:
        test.assert_true(False, f"游戏集成测试异常: {e}")

    return test.summary()

def test_performance_integration():
    """测试性能集成"""
    test = BaseTest("性能集成测试")

    try:
        client = WordleAPIClient()

        # 测试连续请求性能
        test_words = ["HELLO", "WORLD", "TESTS", "GAMES"]
        response_times = []

        for word in test_words:
            start_time = time.time()
            results = client.guess_word("HOUSE", word)
            end_time = time.time()

            response_time = end_time - start_time
            response_times.append(response_time)

            test.assert_equal(len(results), 5, f"请求 {word} 返回正确结果数")
            test.assert_true(response_time < 10.0, f"请求 {word} 响应时间合理")

        avg_response_time = sum(response_times) / len(response_times)
        test.assert_true(avg_response_time < 5.0, f"平均响应时间合理")

        print(f"   平均响应时间: {avg_response_time:.2f}秒")
        print(f"   最快响应: {min(response_times):.2f}秒")
        print(f"   最慢响应: {max(response_times):.2f}秒")

        # 测试AI决策性能
        from ai.decision_engine import WordleAI
        ai = WordleAI()
        
        start_time = time.time()
        for _ in range(10):
            ai.reset_game()
            word = ai.choose_first_word()
            next_word = ai.choose_next_word()
        end_time = time.time()
        
        ai_time = end_time - start_time
        test.assert_true(ai_time < 1.0, "AI决策性能合理")
        print(f"   AI决策时间(10轮): {ai_time:.3f}秒")

    except Exception as e:
        test.assert_true(False, f"性能集成测试异常: {e}")

    return test.summary()

def test_ai_constraint_integration():
    """测试AI约束求解集成"""
    test = BaseTest("AI约束求解集成测试")

    try:
        from ai.decision_engine import WordleAI, GameConstraints
        from models.data_models import GuessResult, ResultKind

        ai = WordleAI()
        ai.reset_game()

        # 模拟游戏过程
        first_word = ai.choose_first_word()
        test.assert_true(first_word in [w.upper() for w in ai.starter_words], "首词来自起始词列表")

        # 模拟反馈：假设首词有一些线索
        mock_results = [
            GuessResult(0, first_word[0].lower(), ResultKind.ABSENT),
            GuessResult(1, first_word[1].lower(), ResultKind.PRESENT),
            GuessResult(2, first_word[2].lower(), ResultKind.ABSENT),
            GuessResult(3, first_word[3].lower(), ResultKind.ABSENT),
            GuessResult(4, first_word[4].lower(), ResultKind.CORRECT)
        ]

        ai.analyze_feedback(first_word, mock_results)

        # 检查约束条件更新
        test.assert_true(len(ai.constraints.absent) > 0, "absent字母已记录")
        test.assert_true(len(ai.constraints.present) > 0, "present字母已记录")
        test.assert_true(len(ai.constraints.confirmed) > 0, "confirmed位置已记录")

        # 选择下一个词
        next_word = ai.choose_next_word()
        test.assert_true(next_word != first_word, "下一词与首词不同")
        test.assert_true(len(next_word) == 5, "下一词长度正确")

        # 验证约束条件应用
        next_word_lower = next_word.lower()
        # 确认位置的字母应该在正确位置
        for pos, letter in ai.constraints.confirmed.items():
            test.assert_equal(next_word_lower[pos], letter, f"位置{pos}字母约束正确应用")

        # present字母应该包含在词中
        for letter in ai.constraints.present:
            test.assert_true(letter in next_word_lower, f"present字母{letter}包含在下一词中")

    except Exception as e:
        test.assert_true(False, f"AI约束求解集成测试异常: {e}")

    return test.summary()

if __name__ == "__main__":
    print("🧪 开始MCP集成测试")
    print("=" * 50)

    results = []
    results.append(test_api_endpoints_integration())
    results.append(test_complete_game_integration())
    results.append(test_performance_integration())
    results.append(test_ai_constraint_integration())

    # 总结
    passed_tests = sum(results)
    total_tests = len(results)

    print(f"\n🎯 MCP集成测试总结:")
    print(f"   通过的测试组: {passed_tests}/{total_tests}")
    print(f"   成功率: {passed_tests/total_tests*100:.1f}%")

    if passed_tests == total_tests:
        print("🎉 所有MCP集成测试通过！")
    else:
        print(f"⚠️  有 {total_tests - passed_tests} 个测试组失败")
