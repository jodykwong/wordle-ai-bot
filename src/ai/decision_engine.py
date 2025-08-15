import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import random
from typing import List, Set, Dict
from dataclasses import dataclass, field
from models.data_models import GuessResult, ResultKind
from core.config import config

@dataclass
class GameConstraints:
    """游戏约束条件"""
    confirmed: Dict[int, str] = field(default_factory=dict)  # 确认位置的字母
    present: Set[str] = field(default_factory=set)  # 存在但位置错误的字母
    absent: Set[str] = field(default_factory=set)  # 不存在的字母
    wrong_positions: Dict[str, Set[int]] = field(default_factory=dict)  # 字母的错误位置

    def update_from_results(self, guess: str, results: List[GuessResult]):
        """根据猜测结果更新约束条件"""
        for result in results:
            letter = result.guess.lower()
            position = result.slot

            if result.result == ResultKind.CORRECT:
                self.confirmed[position] = letter
            elif result.result == ResultKind.PRESENT:
                self.present.add(letter)
                if letter not in self.wrong_positions:
                    self.wrong_positions[letter] = set()
                self.wrong_positions[letter].add(position)
            else:  # ABSENT
                # 只有当字母不在其他位置正确或存在时，才标记为absent
                if letter not in self.confirmed.values() and letter not in self.present:
                    self.absent.add(letter)

class WordleAI:
    def __init__(self):
        self.starter_words = config.get('starter_words')
        # 扩展词库 - 常用5字母英文单词
        self.word_bank = [
            'about', 'above', 'abuse', 'actor', 'acute', 'admit', 'adopt', 'adult', 'after', 'again',
            'agent', 'agree', 'ahead', 'alarm', 'album', 'alert', 'alien', 'align', 'alike', 'alive',
            'allow', 'alone', 'along', 'alter', 'among', 'anger', 'angle', 'angry', 'apart', 'apple',
            'apply', 'arena', 'argue', 'arise', 'array', 'aside', 'asset', 'audio', 'audit', 'avoid',
            'awake', 'award', 'aware', 'badly', 'baker', 'bases', 'basic', 'beach', 'began', 'begin',
            'being', 'below', 'bench', 'billy', 'birth', 'black', 'blame', 'blind', 'block', 'blood',
            'board', 'boost', 'booth', 'bound', 'brain', 'brand', 'brass', 'brave', 'bread', 'break',
            'breed', 'brief', 'bring', 'broad', 'broke', 'brown', 'build', 'built', 'buyer', 'cable',
            'calif', 'carry', 'catch', 'cause', 'chain', 'chair', 'chaos', 'charm', 'chart', 'chase',
            'cheap', 'check', 'chest', 'chief', 'child', 'china', 'chose', 'civil', 'claim', 'class',
            'clean', 'clear', 'click', 'climb', 'clock', 'close', 'cloud', 'coach', 'coast', 'could',
            'count', 'court', 'cover', 'craft', 'crash', 'crazy', 'cream', 'crime', 'cross', 'crowd',
            'crown', 'crude', 'curve', 'cycle', 'daily', 'dance', 'dated', 'dealt', 'death', 'debut',
            'delay', 'depth', 'doing', 'doubt', 'dozen', 'draft', 'drama', 'drank', 'dream', 'dress',
            'drill', 'drink', 'drive', 'drove', 'dying', 'eager', 'early', 'earth', 'eight', 'elite',
            'empty', 'enemy', 'enjoy', 'enter', 'entry', 'equal', 'error', 'event', 'every', 'exact',
            'exist', 'extra', 'faith', 'false', 'fault', 'fiber', 'field', 'fifth', 'fifty', 'fight',
            'final', 'first', 'fixed', 'flash', 'fleet', 'floor', 'fluid', 'focus', 'force', 'forth',
            'forty', 'forum', 'found', 'frame', 'frank', 'fraud', 'fresh', 'front', 'fruit', 'fully',
            'funny', 'giant', 'given', 'glass', 'globe', 'going', 'grace', 'grade', 'grand', 'grant',
            'grass', 'grave', 'great', 'green', 'gross', 'group', 'grown', 'guard', 'guess', 'guest',
            'guide', 'happy', 'harry', 'heart', 'heavy', 'hence', 'henry', 'horse', 'hotel', 'house',
            'human', 'ideal', 'image', 'index', 'inner', 'input', 'issue', 'japan', 'jimmy', 'joint',
            'jones', 'judge', 'known', 'label', 'large', 'laser', 'later', 'laugh', 'layer', 'learn',
            'lease', 'least', 'leave', 'legal', 'level', 'lewis', 'light', 'limit', 'links', 'lives',
            'local', 'loose', 'lower', 'lucky', 'lunch', 'lying', 'magic', 'major', 'maker', 'march',
            'maria', 'match', 'maybe', 'mayor', 'meant', 'media', 'metal', 'might', 'minor', 'minus',
            'mixed', 'model', 'money', 'month', 'moral', 'motor', 'mount', 'mouse', 'mouth', 'moved',
            'movie', 'music', 'needs', 'never', 'newly', 'night', 'noise', 'north', 'noted', 'novel',
            'nurse', 'occur', 'ocean', 'offer', 'often', 'order', 'other', 'ought', 'paint', 'panel',
            'paper', 'party', 'peace', 'peter', 'phase', 'phone', 'photo', 'piano', 'piece', 'pilot',
            'pitch', 'place', 'plain', 'plane', 'plant', 'plate', 'point', 'pound', 'power', 'press',
            'price', 'pride', 'prime', 'print', 'prior', 'prize', 'proof', 'proud', 'prove', 'queen',
            'quick', 'quiet', 'quite', 'radio', 'raise', 'range', 'rapid', 'ratio', 'reach', 'ready',
            'realm', 'rebel', 'refer', 'relax', 'repay', 'reply', 'right', 'rigid', 'rival', 'river',
            'robin', 'roger', 'roman', 'rough', 'round', 'route', 'royal', 'rural', 'scale', 'scene',
            'scope', 'score', 'sense', 'serve', 'setup', 'seven', 'shall', 'shape', 'share', 'sharp',
            'sheet', 'shelf', 'shell', 'shift', 'shine', 'shirt', 'shock', 'shoot', 'short', 'shown',
            'sides', 'sight', 'silly', 'since', 'sixth', 'sixty', 'sized', 'skill', 'sleep', 'slide',
            'small', 'smart', 'smile', 'smith', 'smoke', 'solid', 'solve', 'sorry', 'sound', 'south',
            'space', 'spare', 'speak', 'speed', 'spend', 'spent', 'split', 'spoke', 'sport', 'staff',
            'stage', 'stake', 'stand', 'start', 'state', 'steam', 'steel', 'steep', 'steer', 'steve',
            'stick', 'still', 'stock', 'stone', 'stood', 'store', 'storm', 'story', 'strip', 'stuck',
            'study', 'stuff', 'style', 'sugar', 'suite', 'super', 'sweet', 'table', 'taken', 'taste',
            'taxes', 'teach', 'teams', 'teeth', 'terry', 'texas', 'thank', 'theft', 'their', 'theme',
            'there', 'these', 'thick', 'thing', 'think', 'third', 'those', 'three', 'threw', 'throw',
            'thumb', 'tight', 'timer', 'tired', 'title', 'today', 'topic', 'total', 'touch', 'tough',
            'tower', 'track', 'trade', 'train', 'treat', 'trend', 'trial', 'tribe', 'trick', 'tried',
            'tries', 'truck', 'truly', 'trunk', 'trust', 'truth', 'twice', 'under', 'undue', 'union',
            'unity', 'until', 'upper', 'upset', 'urban', 'usage', 'usual', 'valid', 'value', 'video',
            'virus', 'visit', 'vital', 'vocal', 'voice', 'waste', 'watch', 'water', 'wheel', 'where',
            'which', 'while', 'white', 'whole', 'whose', 'woman', 'women', 'world', 'worry', 'worse',
            'worst', 'worth', 'would', 'write', 'wrong', 'wrote', 'young'
        ]
        self.constraints = GameConstraints()
        self.used_words = set()
        self.attempt_count = 0

    def reset_game(self):
        """重置游戏状态"""
        self.constraints = GameConstraints()
        self.used_words = set()
        self.attempt_count = 0

    def choose_first_word(self) -> str:
        """选择首个猜测单词"""
        self.attempt_count = 1
        word = random.choice(self.starter_words)
        self.used_words.add(word.lower())
        return word.upper()

    def analyze_feedback(self, guess: str, results: List[GuessResult]):
        """分析反馈并更新约束条件"""
        self.constraints.update_from_results(guess, results)
        self.used_words.add(guess.lower())

    def _is_word_valid(self, word: str) -> bool:
        """检查单词是否符合当前约束条件"""
        word = word.lower()

        # 检查已确认的位置
        for pos, letter in self.constraints.confirmed.items():
            if pos < len(word) and word[pos] != letter:
                return False

        # 检查必须包含的字母
        for letter in self.constraints.present:
            if letter not in word:
                return False

        # 检查不能包含的字母
        for letter in self.constraints.absent:
            if letter in word:
                return False

        # 检查错误位置
        for letter, wrong_positions in self.constraints.wrong_positions.items():
            for pos in wrong_positions:
                if pos < len(word) and word[pos] == letter:
                    return False

        return True

    def choose_next_word(self) -> str:
        """选择下一个猜测单词"""
        self.attempt_count += 1

        # 过滤出符合约束条件且未使用过的单词
        candidates = [
            w for w in self.word_bank
            if w not in self.used_words and self._is_word_valid(w)
        ]

        if not candidates:
            # 如果没有符合条件的候选词，从未使用的词中随机选择
            candidates = [w for w in self.word_bank if w not in self.used_words]
            if not candidates:
                # 如果所有词都用过了，使用备用词
                candidates = ['words', 'games', 'plays', 'tests', 'helps']

        word = random.choice(candidates)
        self.used_words.add(word.lower())
        return word.upper()

# 自测试
if __name__ == "__main__":
    ai = WordleAI()
    word = ai.choose_first_word()
    print(f"✅ AI引擎测试通过: {word}")
    print(f"✅ 词库大小: {len(ai.word_bank)}")
