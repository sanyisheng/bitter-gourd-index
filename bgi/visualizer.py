"""图表生成 —— 苦瓜K线图、雷达图、热力图"""

import matplotlib
matplotlib.use("Agg")  # 非交互后端，保存到文件
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import numpy as np
import os

# 尝试使用中文字体
try:
    plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei", "WenQuanYi Micro Hei"]
    plt.rcParams["axes.unicode_minus"] = False
except Exception:
    pass

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
DIM_LABELS = ["加班", "会议", "通勤", "老板", "需求变更"]
COLORS = ["#e74c3c", "#e67e22", "#f1c40f", "#2ecc71", "#3498db"]


def radar_chart(means: dict, filepath: str = None):
    """雷达图 - 苦源分布"""
    if filepath is None:
        filepath = os.path.join(OUTPUT_DIR, "radar.png")

    values = list(means.values())
    labels = list(means.keys())
    N = len(labels)
    angles = np.linspace(0, 2 * np.pi, N, endpoint=False).tolist()
    values += values[:1]
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True))
    ax.fill(angles, values, color="#e74c3c", alpha=0.25)
    ax.plot(angles, values, color="#e74c3c", linewidth=2)
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels)
    ax.set_ylim(0, 10)
    ax.set_title("☠️ 苦瓜雷达图 - 苦源分布", pad=20, fontsize=14, fontweight="bold")
    ax.fill(angles, [5] * len(angles), color="gray", alpha=0.08)
    plt.tight_layout()
    plt.savefig(filepath, dpi=150, bbox_inches="tight")
    plt.close()
    return filepath


def bittersweet_chart(df, filepath: str = None):
    """苦瓜K线风格图 - 每日苦瓜值变化"""
    if filepath is None:
        filepath = os.path.join(OUTPUT_DIR, "bittersweet.png")

    dates = df["record_date"].dt.strftime("%m/%d")
    totals = df["total"].values
    mean_val = totals.mean()

    fig, ax = plt.subplots(figsize=(12, 5))

    # 柱状图
    bar_colors = ["#e74c3c" if v > mean_val else "#2ecc71" for v in totals]
    bars = ax.bar(range(len(dates)), totals, color=bar_colors, alpha=0.85, edgecolor="white")

    # 均值线
    ax.axhline(y=mean_val, color="#e74c3c", linestyle="--", linewidth=2,
               label=f"均值线 ({mean_val:.1f})", alpha=0.7)

    # 标注极端值
    for i, (d, v) in enumerate(zip(dates, totals)):
        if v >= totals.max() * 0.85 or v <= totals.min() * 1.3:
            ax.annotate(f"{v}", (i, v), textcoords="offset points",
                       xytext=(0, 10 if v > mean_val else -18),
                       ha="center", fontsize=9, fontweight="bold",
                       color="#c0392b" if v > mean_val else "#27ae60")

    ax.set_xticks(range(len(dates)))
    ax.set_xticklabels(dates, rotation=45, ha="right")
    ax.set_ylabel("苦瓜值 (满分50)")
    ax.set_title("🥒 苦瓜K线图 - 每日苦瓜值变化", fontsize=14, fontweight="bold")
    ax.legend(loc="upper left")
    ax.set_ylim(0, max(totals) + 8)
    ax.grid(axis="y", alpha=0.3)

    # 标注区域
    ax.axhspan(0, 10, alpha=0.08, color="green")
    ax.axhspan(30, 50, alpha=0.08, color="red")
    ax.text(-0.5, 5, "岁月静好", fontsize=9, color="green", alpha=0.6)
    ax.text(-0.5, 40, "怀疑人生", fontsize=9, color="red", alpha=0.6)

    plt.tight_layout()
    plt.savefig(filepath, dpi=150, bbox_inches="tight")
    plt.close()
    return filepath


def heatmap(df, filepath: str = None):
    """相关性热力图"""
    if filepath is None:
        filepath = os.path.join(OUTPUT_DIR, "heatmap.png")

    from .analyzer import correlations
    corr = correlations(df)

    fig, ax = plt.subplots(figsize=(7, 6))
    im = ax.imshow(corr.values, cmap="RdYlGn_r", vmin=-1, vmax=1)
    ax.set_xticks(range(len(corr.columns)))
    ax.set_yticks(range(len(corr.index)))
    ax.set_xticklabels(corr.columns)
    ax.set_yticklabels(corr.index)

    for i in range(len(corr)):
        for j in range(len(corr)):
            ax.text(j, i, f"{corr.values[i][j]:.2f}", ha="center", va="center",
                   fontsize=11, fontweight="bold",
                   color="white" if abs(corr.values[i][j]) > 0.5 else "black")

    ax.set_title("🔍 苦瓜维度相关性热力图", fontsize=13, fontweight="bold", pad=15)
    plt.colorbar(im, ax=ax, shrink=0.8).set_label("相关系数")
    plt.tight_layout()
    plt.savefig(filepath, dpi=150, bbox_inches="tight")
    plt.close()
    return filepath
