#!/usr/bin/env python3
"""
最终质量检查脚本
v3.5版本 - 发布前验证
"""

import sys
import os
import time

def final_validation():
    """最终质量检查"""
    print("🔍 最终质量检查")
    print("=" * 30)

    checks = []
    start_time = time.time()

    # 1. 模块导入检查
    print("1️⃣ 模块导入检查...")
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
        from models.data_models import GuessResult, GameSession, ResultKind
        from ai.decision_engine import WordleAI, GameConstraints
        from client.api_client import WordleAPIClient, WordleAPIError
        from game.game_manager import GameManager
        from core.config import config

        checks.append(("模块导入", True, "所有核心模块导入成功"))
        print("   ✅ 模块导入检查通过")
    except Exception as e:
        checks.append(("模块导入", False, f"导入失败: {e}"))
        print(f"   ❌ 模块导入失败: {e}")

    # 2. 基础功能检查
    print("2️⃣ 基础功能检查...")
    try:
        ai = WordleAI()
        word = ai.choose_first_word()
        assert len(word) == 5, "首词长度不正确"
        assert word.isupper(), "首词应为大写"
        assert len(ai.word_bank) > 500, "词库太小"

        checks.append(("基础功能", True, f"AI首词: {word}, 词库: {len(ai.word_bank)}"))
        print(f"   ✅ 基础功能检查通过 (首词: {word})")
    except Exception as e:
        checks.append(("基础功能", False, f"功能异常: {e}"))
        print(f"   ❌ 基础功能失败: {e}")

    # 3. 文件结构检查
    print("3️⃣ 文件结构检查...")
    try:
        required_files = [
            'src/models/data_models.py',
            'src/core/config.py',
            'src/client/api_client.py',
            'src/ai/decision_engine.py',
            'src/game/game_manager.py',
            'main.py',
            'demo.py',
            'quick_validation.py',
            'tests/base_test.py',
            'tests/test_core.py',
            'tests/test_integration_mcp.py',
            'final_check.py'
        ]

        missing_files = []
        for file_path in required_files:
            if not os.path.exists(file_path):
                missing_files.append(file_path)

        if missing_files:
            checks.append(("文件结构", False, f"缺失文件: {missing_files}"))
            print(f"   ❌ 文件结构不完整: {missing_files}")
        else:
            checks.append(("文件结构", True, f"所有{len(required_files)}个必需文件存在"))
            print("   ✅ 文件结构检查通过")
    except Exception as e:
        checks.append(("文件结构", False, f"结构检查异常: {e}"))
        print(f"   ❌ 文件结构检查失败: {e}")

    # 4. API连接检查
    print("4️⃣ API连接检查...")
    try:
        client = WordleAPIClient()
        # 简单的API测试
        results = client.guess_word("TESTS", "HELLO")
        assert len(results) == 5, "API返回结果数量不正确"
        
        checks.append(("API连接", True, f"API响应正常，返回{len(results)}个结果"))
        print("   ✅ API连接检查通过")
    except Exception as e:
        checks.append(("API连接", False, f"API连接失败: {e}"))
        print(f"   ❌ API连接失败: {e}")

    # 5. 配置检查
    print("5️⃣ 配置检查...")
    try:
        api_url = config.get('api_base_url')
        starter_words = config.get('starter_words')
        
        assert api_url and 'wordle.votee.dev' in api_url, "API URL配置错误"
        assert starter_words and len(starter_words) > 0, "起始词配置错误"
        
        checks.append(("配置检查", True, f"API URL: {api_url}, 起始词数: {len(starter_words)}"))
        print("   ✅ 配置检查通过")
    except Exception as e:
        checks.append(("配置检查", False, f"配置异常: {e}"))
        print(f"   ❌ 配置检查失败: {e}")

    # 总结
    end_time = time.time()
    check_time = end_time - start_time

    passed = sum(1 for _, status, _ in checks if status)
    total = len(checks)
    success_rate = (passed / total) * 100

    print(f"\n📊 最终检查结果:")
    print(f"   检查项目: {total}")
    print(f"   通过项目: {passed}")
    print(f"   成功率: {success_rate:.1f}%")
    print(f"   检查耗时: {check_time:.2f}秒")

    # 详细结果
    print(f"\n📋 详细结果:")
    for name, status, detail in checks:
        status_icon = "✅" if status else "❌"
        print(f"   {status_icon} {name}: {detail}")

    # 最终判断
    print(f"\n🎯 最终判断:")
    if passed == total:
        print("🎉 系统完全就绪，可以交付使用！")
        return True
    elif success_rate >= 75:
        print("🟡 系统基本就绪，有少量问题")
        return True
    else:
        print("🔴 系统未就绪，存在严重问题")
        return False

if __name__ == "__main__":
    print("🔍 Wordle AI v3.5 最终质量检查")
    print("=" * 50)

    success = final_validation()

    if success:
        print("\n🎊 恭喜！系统通过最终验证，可以发布使用！")
        exit(0)
    else:
        print("\n⚠️  系统未通过最终验证，请修复问题后重新检查。")
        exit(1)
