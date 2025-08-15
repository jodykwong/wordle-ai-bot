#!/usr/bin/env python3
"""
Wordle AI 游戏机器人 - 综合测试套件
运行所有测试并生成报告
"""

import sys
import os
import subprocess
import time

def run_test_file(test_file, test_name):
    """运行单个测试文件"""
    print(f"\n🧪 运行 {test_name}...")
    print("=" * 60)
    
    start_time = time.time()
    try:
        result = subprocess.run([sys.executable, test_file], 
                              capture_output=True, text=True, cwd=os.getcwd())
        end_time = time.time()
        
        print(result.stdout)
        if result.stderr:
            print("STDERR:", result.stderr)
            
        success = result.returncode == 0
        duration = end_time - start_time
        
        return success, duration, result.stdout
        
    except Exception as e:
        end_time = time.time()
        duration = end_time - start_time
        print(f"❌ 测试执行异常: {e}")
        return False, duration, str(e)

def main():
    print("🤖 Wordle AI 游戏机器人 - 综合测试套件")
    print("=" * 70)
    print(f"测试时间: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    
    # 测试配置
    tests = [
        ("tests/test_core.py", "标准库基础测试"),
        ("tests/test_integration_mcp.py", "MCP集成测试"),
        ("demo_test.py", "实际游戏演示测试")
    ]
    
    results = []
    total_start_time = time.time()
    
    # 运行所有测试
    for test_file, test_name in tests:
        if os.path.exists(test_file):
            success, duration, output = run_test_file(test_file, test_name)
            results.append({
                'name': test_name,
                'file': test_file,
                'success': success,
                'duration': duration,
                'output': output
            })
        else:
            print(f"⚠️  测试文件不存在: {test_file}")
            results.append({
                'name': test_name,
                'file': test_file,
                'success': False,
                'duration': 0,
                'output': f"文件不存在: {test_file}"
            })
    
    total_end_time = time.time()
    total_duration = total_end_time - total_start_time
    
    # 生成综合报告
    print("\n" + "=" * 70)
    print("📊 综合测试报告")
    print("=" * 70)
    
    passed_tests = sum(1 for r in results if r['success'])
    total_tests = len(results)
    
    print(f"总测试数: {total_tests}")
    print(f"通过测试: {passed_tests}")
    print(f"失败测试: {total_tests - passed_tests}")
    print(f"成功率: {passed_tests/total_tests*100:.1f}%")
    print(f"总耗时: {total_duration:.2f}秒")
    
    print(f"\n📋 详细结果:")
    for result in results:
        status = "✅ 通过" if result['success'] else "❌ 失败"
        print(f"  {status} {result['name']} ({result['duration']:.2f}秒)")
    
    # 性能统计
    print(f"\n⚡ 性能统计:")
    fastest = min(results, key=lambda x: x['duration'])
    slowest = max(results, key=lambda x: x['duration'])
    avg_duration = sum(r['duration'] for r in results) / len(results)
    
    print(f"  最快测试: {fastest['name']} ({fastest['duration']:.2f}秒)")
    print(f"  最慢测试: {slowest['name']} ({slowest['duration']:.2f}秒)")
    print(f"  平均耗时: {avg_duration:.2f}秒")
    
    # 最终结论
    print(f"\n🎯 最终结论:")
    if passed_tests == total_tests:
        print("🎉 所有测试通过！Wordle AI 游戏机器人已准备就绪！")
        return 0
    else:
        print(f"⚠️  有 {total_tests - passed_tests} 个测试失败，需要进一步优化")
        
        # 显示失败的测试
        failed_tests = [r for r in results if not r['success']]
        if failed_tests:
            print(f"\n❌ 失败的测试:")
            for test in failed_tests:
                print(f"  - {test['name']}")
        
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
