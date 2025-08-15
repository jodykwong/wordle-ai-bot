import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

class BaseTest:
    def __init__(self, test_name):
        self.test_name = test_name
        self.passed = 0
        self.failed = 0

    def assert_equal(self, a, b, msg=""):
        try:
            assert a == b, f"{msg}: {a} != {b}"
            self.passed += 1
            print(f"✅ {self.test_name}: {msg or 'assertion'} 通过")
            return True
        except AssertionError as e:
            print(f"❌ {self.test_name}: {e}")
            self.failed += 1
            return False

    def assert_true(self, condition, msg=""):
        try:
            assert condition, msg
            self.passed += 1
            print(f"✅ {self.test_name}: {msg or 'condition'} 通过")
            return True
        except AssertionError as e:
            print(f"❌ {self.test_name}: {e}")
            self.failed += 1
            return False

    def assert_not_none(self, value, msg=""):
        try:
            assert value is not None, f"{msg}: value is None"
            self.passed += 1
            print(f"✅ {self.test_name}: {msg or 'not none'} 通过")
            return True
        except AssertionError as e:
            print(f"❌ {self.test_name}: {e}")
            self.failed += 1
            return False

    def summary(self):
        total = self.passed + self.failed
        success_rate = (self.passed / total * 100) if total > 0 else 0
        print(f"\n📊 {self.test_name} 总结:")
        print(f"   通过: {self.passed}")
        print(f"   失败: {self.failed}")
        print(f"   总计: {total}")
        print(f"   成功率: {success_rate:.1f}%")

        if self.failed == 0:
            print(f"🎉 {self.test_name} 全部通过！")
        else:
            print(f"⚠️  {self.test_name} 有 {self.failed} 个失败")

        return self.failed == 0
