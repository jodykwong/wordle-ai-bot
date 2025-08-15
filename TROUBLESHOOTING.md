# 🔧 故障排除指南

本指南帮助您解决使用 Wordle AI 游戏机器人时可能遇到的常见问题。

## 🚨 常见问题

### 1. 安装和环境问题

#### ❌ Python 版本不兼容
**错误信息**: `SyntaxError` 或 `ModuleNotFoundError`

**解决方案**:
```bash
# 检查 Python 版本
python --version
# 或
python3 --version

# 确保版本 >= 3.8，推荐 3.11+
```

**如果版本过低**:
- Windows: 从 [python.org](https://python.org) 下载最新版本
- macOS: `brew install python3` 或从官网下载
- Linux: `sudo apt update && sudo apt install python3.11`

#### ❌ requests 库未安装
**错误信息**: `ModuleNotFoundError: No module named 'requests'`

**解决方案**:
```bash
pip install requests
# 或
pip3 install requests
# 或在虚拟环境中
python -m pip install requests
```

#### ❌ 模块导入失败
**错误信息**: `ModuleNotFoundError: No module named 'models'`

**解决方案**:
```bash
# 确保在正确目录中运行
cd sync_mvp
python main.py

# 检查文件结构
ls -la src/
```

### 2. 网络连接问题

#### ❌ API 连接失败
**错误信息**: `API请求失败: Connection error` 或 `Timeout`

**诊断步骤**:
```bash
# 1. 检查网络连接
ping google.com

# 2. 测试 API 可用性
curl https://wordle.votee.dev:8000/daily?guess=HELLO&size=5

# 3. 运行连接测试
python final_check.py
```

**解决方案**:
1. **网络问题**: 检查网络连接，尝试重新连接
2. **防火墙**: 确保防火墙允许 Python 访问网络
3. **代理设置**: 如果使用代理，配置环境变量
   ```bash
   export HTTP_PROXY=http://proxy.example.com:8080
   export HTTPS_PROXY=https://proxy.example.com:8080
   ```

#### ❌ API 响应超时
**错误信息**: `API请求失败: Read timeout`

**解决方案**:
```python
# 修改 src/core/config.py
config.set('api_timeout', 60)  # 增加到60秒
config.set('max_retries', 5)   # 增加重试次数
```

### 3. 游戏运行问题

#### ❌ AI 选择无效单词
**现象**: AI 选择了不符合约束的单词

**诊断**:
```bash
# 运行 AI 决策演示
python demo.py
# 查看 "AI智能决策演示" 部分
```

**解决方案**:
1. **重启游戏**: 可能是状态残留问题
2. **检查词库**: 确认 `ai.word_bank` 包含有效单词
3. **约束验证**: 检查约束条件是否正确更新

#### ❌ 游戏卡住不响应
**现象**: 程序运行但无响应

**解决方案**:
```bash
# 1. 强制终止
Ctrl+C

# 2. 检查系统状态
python quick_validation.py

# 3. 重新启动
python main.py
```

### 4. 测试相关问题

#### ❌ 测试失败
**错误信息**: 测试用例失败或异常

**诊断步骤**:
```bash
# 1. 运行单个测试文件
python tests/test_core.py

# 2. 运行集成测试
python tests/test_integration_mcp.py

# 3. 查看详细错误信息
python run_all_tests.py
```

**常见解决方案**:
1. **网络问题**: 确保 API 可访问
2. **环境问题**: 检查 Python 版本和依赖
3. **文件权限**: 确保有读写权限

#### ❌ MCP 工具相关错误
**错误信息**: 与 Playwright 或 MCP 相关的错误

**解决方案**:
```bash
# MCP 工具是可选的，可以跳过相关测试
# 直接运行核心测试
python tests/test_core.py
```

## 🔍 诊断工具

### 1. 快速诊断
```bash
# 运行快速验证
python quick_validation.py

# 预期输出:
# ✅ 所有模块导入成功
# ✅ AI首词: SLATE
# ✅ 会话ID: xxxxxxxx
# ✅ 词库大小: 527
```

### 2. 完整检查
```bash
# 运行最终检查
python final_check.py

# 预期输出:
# ✅ 模块导入检查通过
# ✅ 基础功能检查通过
# ✅ 文件结构检查通过
# ✅ API连接检查通过
# ✅ 配置检查通过
```

### 3. 网络测试
```bash
# 测试 API 连接
python -c "
from src.client.api_client import WordleAPIClient
client = WordleAPIClient()
try:
    results = client.guess_word('TESTS', 'HELLO')
    print(f'✅ API 连接正常，返回 {len(results)} 个结果')
except Exception as e:
    print(f'❌ API 连接失败: {e}')
"
```

## 🛠️ 高级故障排除

### 1. 调试模式
```python
# 在代码中添加调试信息
import logging
logging.basicConfig(level=logging.DEBUG)

# 或在游戏管理器中添加详细日志
from game.game_manager import GameManager
manager = GameManager()
# 查看详细的游戏过程
```

### 2. 环境隔离
```bash
# 创建干净的虚拟环境
python -m venv clean-env
source clean-env/bin/activate  # Linux/Mac
# 或
clean-env\Scripts\activate     # Windows

pip install requests
python quick_validation.py
```

### 3. 配置重置
```bash
# 备份当前配置
cp src/core/config.py src/core/config.py.backup

# 重置为默认配置
git checkout src/core/config.py
# 或手动恢复默认值
```

## 📞 获取帮助

### 1. 自助资源
- **用户指南**: USERGUIDE.md
- **技术文档**: README.md
- **项目总结**: PROJECT_SUMMARY.md
- **更新日志**: CHANGELOG.md

### 2. 社区支持
- **GitHub Issues**: 报告 bug 和功能请求
- **讨论区**: 技术讨论和经验分享
- **Wiki**: 社区维护的知识库

### 3. 问题报告模板
提交问题时请包含以下信息：

```
**环境信息**:
- 操作系统: [Windows/macOS/Linux]
- Python 版本: [python --version]
- 项目版本: [git describe --tags]

**问题描述**:
[详细描述问题现象]

**重现步骤**:
1. 运行命令: python xxx.py
2. 执行操作: xxx
3. 观察结果: xxx

**错误信息**:
[完整的错误堆栈信息]

**已尝试的解决方案**:
[列出已经尝试的解决方法]
```

## ✅ 预防措施

### 1. 定期维护
```bash
# 每周运行一次完整检查
python final_check.py

# 每月运行一次完整测试
python run_all_tests.py
```

### 2. 环境管理
- 使用虚拟环境隔离依赖
- 定期更新 Python 和依赖库
- 备份重要配置文件

### 3. 监控指标
- 关注 API 响应时间变化
- 监控游戏成功率趋势
- 记录异常情况和解决方案

记住：大多数问题都有简单的解决方案，不要害怕尝试！🚀
