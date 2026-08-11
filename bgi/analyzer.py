"""数据分析引擎 —— 用科学方法分析不科学的数据"""

import pandas as pd
import numpy as np
from .db import get_all_records


def load_dataframe() -> pd.DataFrame:
    """从 MySQL 加载数据到 pandas DataFrame"""
    records = get_all_records()
    if not records:
        return pd.DataFrame()
    df = pd.DataFrame(records)
    df["record_date"] = pd.to_datetime(df["record_date"])
    df["total"] = df[["overtime", "meeting", "commute", "boss", "req_change"]].sum(axis=1)
    return df


def summary(df: pd.DataFrame = None) -> dict:
    """生成统计摘要"""
    if df is None:
        df = load_dataframe()
    if df.empty:
        return {"error": "暂无数据"}

    dims = ["overtime", "meeting", "commute", "boss", "req_change"]
    dim_labels = ["加班苦", "会议苦", "通勤苦", "老板苦", "需求变更苦"]

    return {
        "总记录数": len(df),
        "日期范围": f"{df['record_date'].min().date()} ~ {df['record_date'].max().date()}",
        "平均苦瓜值": round(df["total"].mean(), 1),
        "最高苦瓜值": int(df["total"].max()),
        "最低苦瓜值": int(df["total"].min()),
        "苦瓜标准差": round(df["total"].std(), 2),
        "苦瓜趋势": "📈 上升" if _trend(df) > 0 else "📉 下降" if _trend(df) < 0 else "➡️ 平稳",
        "最多苦源": dim_labels[np.argmax([df[d].mean() for d in dims])],
        "维度均值": {dim_labels[i]: round(df[d].mean(), 1) for i, d in enumerate(dims)},
    }


def _trend(df: pd.DataFrame) -> float:
    """简单线性回归斜率"""
    if len(df) < 3:
        return 0
    x = np.arange(len(df))
    y = df["total"].values
    slope, _ = np.polyfit(x, y, 1)
    return round(slope, 3)


def predict_tomorrow(df: pd.DataFrame = None) -> dict:
    """预测明天的苦瓜值 (朴素预测)"""
    if df is None:
        df = load_dataframe()
    if len(df) < 3:
        return {"预测": "数据不足，至少需要3天"}

    recent = df.tail(7)
    avg = recent["total"].mean()
    trend = _trend(recent)
    predicted = round(avg + trend, 1)
    predicted = max(0, min(50, predicted))

    level = ""
    if predicted <= 10:   level = "🟢 明天应该不错"
    elif predicted <= 20: level = "🟡 小有波澜"
    elif predicted <= 30: level = "🟠 做好心理准备"
    elif predicted <= 40: level = "🔴 建议请假"
    else:                 level = "💀 建议离职"

    return {
        "预测苦瓜值": predicted,
        "基于": f"近7日均值{round(avg,1)} + 趋势{trend:+.2f}",
        "建议": level,
    }


def correlations(df: pd.DataFrame = None) -> pd.DataFrame:
    """计算各苦瓜维度之间的相关性 (看看什么苦最"扎堆")"""
    if df is None:
        df = load_dataframe()
    dims = ["overtime", "meeting", "commute", "boss", "req_change"]
    labels = ["加班", "会议", "通勤", "老板", "需求变更"]
    corr = df[dims].corr()
    corr.columns = labels
    corr.index = labels
    return corr
