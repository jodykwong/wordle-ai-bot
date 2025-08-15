from base_test import BaseTest
from models.data_models import GuessResult, ResultKind, GameSession
from ai.decision_engine import WordleAI, GameConstraints
from client.api_client import WordleAPIClient
from core.config import config

def test_data_models():
    """测试数据模型"""
    test = BaseTest("数据模型测试")

    # 测试ResultKind枚举
    test.assert_equal(ResultKind.CORRECT, "correct", "CORRECT枚举值")
    test.assert_equal(str(ResultKind.CORRECT), "🟩", "CORRECT显示")
    test.assert_equal(str(ResultKind.PRESENT), "🟨", "PRESENT显示")
    test.assert_equal(str(ResultKind.ABSENT), "⬜", "ABSENT显示")

    # 测试GuessResult
    result = GuessResult(0, 'A', ResultKind.CORRECT)
    test.assert_equal(result.slot, 0, "GuessResult slot")
    test.assert_equal(result.guess, 'A', "GuessResult guess")
    test.assert_equal(result.result, ResultKind.CORRECT, "GuessResult result")

    # 测试from_api_response
    api_data = {"slot": 1, "guess": "b", "result": "present"}
    result_from_api = GuessResult.from_api_response(api_data)
    test.assert_equal(result_from_api.slot, 1, "API响应解析slot")
    test.assert_equal(result_from_api.guess, "b", "API响应解析guess")
    test.assert_equal(result_from_api.result, ResultKind.PRESENT, "API响应解析result")

    # 测试GameSession
    session = GameSession()
    test.assert_true(session.session_id != "", "GameSession ID生成")
    test.assert_equal(len(session.attempts), 0, "初始attempts为空")
    test.assert_equal(session.is_won, False, "初始未获胜")
    test.assert_equal(session.is_finished, False, "初始未完成")

    # 测试add_attempt
    results = [GuessResult(i, 'A', ResultKind.CORRECT) for i in range(5)]
    session.add_attempt(results)
    test.assert_equal(len(session.attempts), 1, "添加尝试后长度为1")
    test.assert_equal(session.is_won, True, "全部正确后获胜")
    test.assert_equal(session.is_finished, True, "获胜后完成")

    return test.summary()

def test_ai_engine():
    """测试AI引擎"""
    test = BaseTest("AI引擎测试")

    ai = WordleAI()
    ai.reset_game()

    # 测试初始状态
    test.assert_equal(ai.attempt_count, 0, "初始尝试次数为0")
    test.assert_equal(len(ai.used_words), 0, "初始已用词为空")
    test.assert_true(len(ai.word_bank) > 500, "词库大小充足")

    # 测试首词选择
    word = ai.choose_first_word()
    test.assert_equal(len(word), 5, "首词长度为5")
    test.assert_true(word.isupper(), "首词为大写")
    test.assert_equal(ai.attempt_count, 1, "选择首词后尝试次数为1")
    test.assert_equal(len(ai.used_words), 1, "选择首词后已用词数为1")

    # 测试下一词选择
    next_word = ai.choose_next_word()
    test.assert_equal(len(next_word), 5, "下一词长度为5")
    test.assert_true(next_word != word, "下一词与首词不同")
    test.assert_equal(ai.attempt_count, 2, "选择下一词后尝试次数为2")

    # 测试约束条件
    constraints = GameConstraints()
    test.assert_equal(len(constraints.confirmed), 0, "初始确认位置为空")
    test.assert_equal(len(constraints.present), 0, "初始存在字母为空")
    test.assert_equal(len(constraints.absent), 0, "初始不存在字母为空")

    return test.summary()

def test_config():
    """测试配置管理"""
    test = BaseTest("配置管理测试")

    api_url = config.get('api_base_url')
    test.assert_not_none(api_url, "API URL配置存在")
    test.assert_true(api_url.startswith('https://'), "API URL格式正确")
    test.assert_true('wordle.votee.dev' in api_url, "API URL域名正确")

    starter_words = config.get('starter_words')
    test.assert_not_none(starter_words, "起始词配置存在")
    test.assert_true(len(starter_words) > 0, "起始词列表不为空")
    test.assert_true(all(len(word) == 5 for word in starter_words), "起始词长度正确")

    timeout = config.get('api_timeout')
    test.assert_not_none(timeout, "超时配置存在")
    test.assert_true(timeout > 0, "超时时间大于0")

    max_retries = config.get('max_retries')
    test.assert_not_none(max_retries, "重试次数配置存在")
    test.assert_true(max_retries > 0, "重试次数大于0")

    return test.summary()

def test_api_client():
    """测试API客户端"""
    test = BaseTest("API客户端测试")

    client = WordleAPIClient()
    test.assert_not_none(client.base_url, "基础URL设置")
    test.assert_true(client.timeout > 0, "超时时间设置")
    test.assert_true(client.max_retries > 0, "重试次数设置")
    test.assert_not_none(client.session, "HTTP会话创建")

    # 测试输入验证 - 空字符串
    try:
        client.guess_daily("")
        test.assert_true(False, "空字符串应该抛出异常")
    except Exception:
        test.assert_true(True, "空字符串正确抛出异常")

    # 测试输入验证 - 长度错误
    try:
        client.guess_daily("ABC")
        test.assert_true(False, "长度错误应该抛出异常")
    except Exception:
        test.assert_true(True, "长度错误正确抛出异常")

    # 测试输入验证 - 非字母
    try:
        client.guess_daily("12345")
        test.assert_true(False, "非字母应该抛出异常")
    except Exception:
        test.assert_true(True, "非字母正确抛出异常")

    return test.summary()

if __name__ == "__main__":
    print("🧪 开始标准库基础测试")
    print("=" * 50)

    results = []
    results.append(test_data_models())
    results.append(test_ai_engine())
    results.append(test_config())
    results.append(test_api_client())

    # 总结
    passed_tests = sum(results)
    total_tests = len(results)

    print(f"\n🎯 标准库基础测试总结:")
    print(f"   通过的测试组: {passed_tests}/{total_tests}")
    print(f"   成功率: {passed_tests/total_tests*100:.1f}%")

    if passed_tests == total_tests:
        print("🎉 所有基础测试通过！")
    else:
        print(f"⚠️  有 {total_tests - passed_tests} 个测试组失败")
