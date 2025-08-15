from dataclasses import dataclass, field
from enum import Enum
from typing import List, Dict, Set, Optional
import uuid

class ResultKind(str, Enum):
    ABSENT = "absent"
    PRESENT = "present"
    CORRECT = "correct"

    def __str__(self) -> str:
        return "🟩" if self == ResultKind.CORRECT else "🟨" if self == ResultKind.PRESENT else "⬜"

@dataclass
class GuessResult:
    slot: int
    guess: str
    result: ResultKind

    @classmethod
    def from_api_response(cls, data: dict) -> 'GuessResult':
        return cls(slot=data['slot'], guess=data['guess'], result=ResultKind(data['result']))

@dataclass
class GameSession:
    session_id: str = ""
    attempts: List[List[GuessResult]] = field(default_factory=list)
    is_won: bool = False
    is_finished: bool = False
    target_word: str = ""

    def __post_init__(self):
        if not self.session_id:
            self.session_id = str(uuid.uuid4())[:8]

    def add_attempt(self, results: List[GuessResult]):
        """添加一次猜测结果"""
        self.attempts.append(results)
        # 检查是否获胜
        if all(r.result == ResultKind.CORRECT for r in results):
            self.is_won = True
            self.is_finished = True
        # 检查是否用完6次机会
        elif len(self.attempts) >= 6:
            self.is_finished = True

    def display_results(self):
        """显示游戏结果"""
        print(f"\n🎮 游戏会话: {self.session_id}")
        if self.target_word:
            print(f"🎯 目标单词: {self.target_word}")
        
        for i, attempt in enumerate(self.attempts, 1):
            word = ''.join(r.guess.upper() for r in attempt)
            result_display = ''.join(str(r.result) for r in attempt)
            print(f"第{i}轮: {word} {result_display}")
        
        if self.is_won:
            print(f"🎉 恭喜！用了 {len(self.attempts)} 轮获胜！")
        elif self.is_finished:
            print("😔 很遗憾，6轮用完未能获胜")
        else:
            print(f"🔄 游戏进行中... ({len(self.attempts)}/6)")

# 自测试
if __name__ == "__main__":
    result = GuessResult(0, 'A', ResultKind.CORRECT)
    session = GameSession()
    print(f"✅ 数据模型测试通过: {result}, {session.session_id}")
