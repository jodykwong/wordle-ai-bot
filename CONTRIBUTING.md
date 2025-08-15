# 🤝 贡献指南

感谢您对 Wordle AI 游戏机器人项目的关注！我们欢迎各种形式的贡献。

## 🎯 贡献方式

### 1. 代码贡献
- 🐛 修复 bug
- ✨ 添加新功能
- ⚡ 性能优化
- 📝 改进文档
- 🧪 增加测试

### 2. 非代码贡献
- 📋 报告问题
- 💡 提出建议
- 📚 完善文档
- 🌍 翻译支持
- 🎨 UI/UX 改进

## 🚀 快速开始

### 1. 环境准备
```bash
# 1. Fork 项目到您的 GitHub 账户
# 2. 克隆您的 fork
git clone https://github.com/YOUR-USERNAME/wordle-ai-bot.git
cd wordle-ai-bot/sync_mvp

# 3. 创建虚拟环境
python -m venv dev-env
source dev-env/bin/activate  # Linux/Mac
# 或
dev-env\Scripts\activate     # Windows

# 4. 安装依赖
pip install requests

# 5. 验证环境
python quick_validation.py
```

### 2. 开发分支
```bash
# 创建功能分支
git checkout -b feature/your-feature-name
# 或
git checkout -b bugfix/issue-number
```

## 📋 开发规范

### 1. 代码风格

#### Python 代码规范
- 遵循 PEP 8 标准
- 使用 4 个空格缩进
- 行长度限制 88 字符
- 使用有意义的变量名

**示例**:
```python
# ✅ 好的代码风格
def analyze_feedback(self, guess: str, results: List[GuessResult]) -> None:
    """分析反馈并更新约束条件"""
    for result in results:
        letter = result.guess.lower()
        position = result.slot
        
        if result.result == ResultKind.CORRECT:
            self.constraints.confirmed[position] = letter

# ❌ 不好的代码风格
def analyze_feedback(self,guess,results):
    for r in results:
        l=r.guess.lower()
        p=r.slot
        if r.result=="correct":self.constraints.confirmed[p]=l
```

#### 文档字符串
```python
def choose_next_word(self) -> str:
    """选择下一个猜测单词
    
    根据当前约束条件从词库中筛选候选词，
    并选择最优的下一个猜测单词。
    
    Returns:
        str: 大写的5字母单词
        
    Raises:
        ValueError: 当没有可用候选词时
    """
```

### 2. 提交规范

#### 提交信息格式
```
<类型>(<范围>): <描述>

[可选的正文]

[可选的脚注]
```

**类型**:
- `feat`: 新功能
- `fix`: bug 修复
- `docs`: 文档更新
- `style`: 代码格式化
- `refactor`: 代码重构
- `test`: 测试相关
- `chore`: 构建过程或辅助工具的变动

**示例**:
```bash
git commit -m "feat(ai): 添加信息熵优化算法"
git commit -m "fix(api): 修复网络超时重试逻辑"
git commit -m "docs(readme): 更新安装说明"
```

### 3. 测试要求

#### 必须通过的测试
```bash
# 1. 基础功能测试
python tests/test_core.py

# 2. 集成测试
python tests/test_integration_mcp.py

# 3. 快速验证
python quick_validation.py

# 4. 最终检查
python final_check.py
```

#### 新功能测试
- 为新功能添加相应的测试用例
- 确保测试覆盖率不降低
- 测试边界条件和异常情况

**测试示例**:
```python
def test_new_feature():
    """测试新功能"""
    test = BaseTest("新功能测试")
    
    # 测试正常情况
    result = new_function("valid_input")
    test.assert_equal(result, expected_output, "正常输入测试")
    
    # 测试边界条件
    try:
        new_function("invalid_input")
        test.assert_true(False, "应该抛出异常")
    except ValueError:
        test.assert_true(True, "正确处理无效输入")
    
    return test.summary()
```

## 🔄 贡献流程

### 1. 问题报告
使用 GitHub Issues 报告问题，请包含：

```markdown
**问题描述**
简洁清晰地描述问题

**重现步骤**
1. 运行 '...'
2. 点击 '....'
3. 滚动到 '....'
4. 看到错误

**预期行为**
描述您期望发生的情况

**实际行为**
描述实际发生的情况

**环境信息**
- OS: [e.g. Windows 10]
- Python: [e.g. 3.11.0]
- 版本: [e.g. v1.0.0]

**附加信息**
添加任何其他相关信息
```

### 2. 功能请求
```markdown
**功能描述**
简洁清晰地描述您想要的功能

**问题背景**
描述这个功能要解决什么问题

**解决方案**
描述您希望的解决方案

**替代方案**
描述您考虑过的其他解决方案

**附加信息**
添加任何其他相关信息
```

### 3. Pull Request 流程

#### 提交前检查
```bash
# 1. 确保代码符合规范
python -m py_compile src/**/*.py

# 2. 运行所有测试
python run_all_tests.py

# 3. 检查文档更新
# 如果修改了 API，更新相应文档

# 4. 提交代码
git add .
git commit -m "feat: 添加新功能"
git push origin feature/your-feature-name
```

#### PR 模板
```markdown
## 变更描述
简洁描述这个 PR 的变更内容

## 变更类型
- [ ] Bug 修复
- [ ] 新功能
- [ ] 性能优化
- [ ] 文档更新
- [ ] 代码重构

## 测试
- [ ] 通过了现有测试
- [ ] 添加了新的测试
- [ ] 手动测试通过

## 检查清单
- [ ] 代码符合项目规范
- [ ] 提交信息清晰明确
- [ ] 文档已更新（如需要）
- [ ] 没有引入破坏性变更

## 相关 Issue
关闭 #(issue 编号)
```

## 🏗️ 架构指南

### 1. 项目结构
```
sync_mvp/
├── src/                    # 源代码
│   ├── models/            # 数据模型
│   ├── core/              # 核心配置
│   ├── client/            # API 客户端
│   ├── ai/                # AI 决策引擎
│   └── game/              # 游戏管理
├── tests/                 # 测试代码
├── docs/                  # 文档（如果有）
└── scripts/               # 辅助脚本（如果有）
```

### 2. 模块依赖关系
```
game_manager → ai_engine → constraints
     ↓              ↓
api_client → data_models ← config
```

### 3. 扩展点
- **AI 算法**: `src/ai/decision_engine.py`
- **数据模型**: `src/models/data_models.py`
- **API 客户端**: `src/client/api_client.py`
- **配置系统**: `src/core/config.py`

## 🎯 优先级项目

### 高优先级
1. **信息熵优化**: 改进 AI 选词策略
2. **性能优化**: 减少 API 调用延迟
3. **错误处理**: 完善异常处理机制

### 中优先级
1. **并发支持**: 支持多游戏并发
2. **缓存机制**: 减少重复 API 调用
3. **统计分析**: 详细的游戏统计

### 低优先级
1. **Web 界面**: 基于 Web 的用户界面
2. **数据库支持**: 持久化游戏记录
3. **多语言支持**: 国际化支持

## 📞 获取帮助

### 1. 开发讨论
- **GitHub Discussions**: 技术讨论
- **Issues**: 具体问题和 bug
- **Wiki**: 开发文档和最佳实践

### 2. 代码审查
- 所有 PR 都需要代码审查
- 维护者会在 48 小时内响应
- 欢迎社区成员参与审查

### 3. 发布流程
- 功能完成后创建 PR
- 通过代码审查和测试
- 合并到主分支
- 定期发布新版本

## 🙏 致谢

感谢所有贡献者的努力！您的贡献让这个项目变得更好。

### 贡献者列表
- 项目创建者: [您的名字]
- 贡献者: [将在这里列出所有贡献者]

### 特别感谢
- Wordle API 提供方
- 开源社区的支持
- 所有测试用户的反馈

---

**记住**: 每个贡献都很重要，无论大小。让我们一起让 Wordle AI 变得更好！🚀
