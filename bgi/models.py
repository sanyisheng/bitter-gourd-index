"""数据模型"""

from dataclasses import dataclass, field
from datetime import date
from typing import Optional


DIMENSIONS = {
    "overtime":   "加班苦",
    "meeting":    "会议苦",
    "commute":    "通勤苦",
    "boss":       "老板苦",
    "req_change": "需求变更苦",
}

MAX_SCORE = 10  # 每个维度满分


@dataclass
class BitterRecord:
    """一条苦瓜记录"""
    record_date: date
    overtime: int = 0
    meeting: int = 0
    commute: int = 0
    boss: int = 0
    req_change: int = 0
    note: str = ""
    id: Optional[int] = None

    @property
    def total(self) -> int:
        """苦瓜总分 (满分50)"""
        return self.overtime + self.meeting + self.commute + self.boss + self.req_change

    @property
    def level(self) -> str:
        """苦瓜等级"""
        t = self.total
        if t <= 10:   return "🟢 微苦 (岁月静好)"
        if t <= 20:   return "🟡 小苦 (还能忍)"
        if t <= 30:   return "🟠 中苦 (开始emo)"
        if t <= 40:   return "🔴 大苦 (怀疑人生)"
        return "💀 巨苦 (已黑化)"

    def to_dict(self) -> dict:
        return {
            "record_date": self.record_date.isoformat(),
            "overtime": self.overtime,
            "meeting": self.meeting,
            "commute": self.commute,
            "boss": self.boss,
            "req_change": self.req_change,
            "note": self.note,
        }
