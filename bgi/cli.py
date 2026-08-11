"""CLI 入口 —— 苦瓜指数命令行工具"""

import click
import sys
import os
from datetime import date, timedelta
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from bgi.models import BitterRecord, DIMENSIONS, MAX_SCORE
from bgi.db import init_db, insert_record, get_all_records
from bgi.analyzer import load_dataframe, summary, predict_tomorrow
from bgi.visualizer import radar_chart, bittersweet_chart, heatmap

console = Console()


@click.group()
@click.version_option(version="0.1.0", prog_name="bgi")
def cli():
    """🥒 苦瓜指数 (Bitter-Gourd Index) —— 打工人苦逼量化系统"""
    pass


@cli.command()
def init():
    """初始化数据库 (建库建表 + 样本数据)"""
    with console.status("[bold yellow]初始化数据库中..."):
        ok = init_db()
    if ok:
        console.print("[bold green]✅ 数据库初始化完成！[/bold green]")
        console.print("   已创建 bgi_db 数据库 + 14天样本数据")
    else:
        console.print("[bold red]❌ 初始化失败[/bold red]")


@cli.command()
@click.option("--date", "-d", default=str(date.today()), help="日期 (YYYY-MM-DD)")
@click.option("--overtime", "-o", type=int, prompt=True, help="加班苦 (0-10)")
@click.option("--meeting", "-m", type=int, prompt=True, help="会议苦 (0-10)")
@click.option("--commute", "-c", type=int, prompt=True, help="通勤苦 (0-10)")
@click.option("--boss", "-b", type=int, prompt=True, help="老板苦 (0-10)")
@click.option("--req-change", "-r", type=int, prompt=True, help="需求变更苦 (0-10)")
@click.option("--note", "-n", default="", help="吐槽备注")
def add(date, overtime, meeting, commute, boss, req_change, note):
    """📝 记录今日苦瓜值"""
    for val, name in [(overtime, "加班"), (meeting, "会议"), (commute, "通勤"),
                       (boss, "老板"), (req_change, "需求变更")]:
        if not 0 <= val <= MAX_SCORE:
            console.print(f"[bold red]❌ {name}苦 必须在 0-{MAX_SCORE} 之间[/bold red]")
            return

    record = BitterRecord(
        record_date=date.fromisoformat(date),
        overtime=overtime, meeting=meeting, commute=commute,
        boss=boss, req_change=req_change, note=note,
    )

    with console.status("[bold yellow]写入数据库..."):
        insert_record(record)

    console.print(f"\n[bold green]✅ 已记录 {date} 的苦瓜数据[/bold green]")
    console.print(f"   总分: [bold red]{record.total}/50[/bold red]  →  {record.level}")


@cli.command()
@click.option("--days", "-n", default=14, help="显示最近多少天")
def list(days):
    """📋 查看历史苦瓜记录"""
    records = get_all_records()
    if not records:
        console.print("[yellow]暂无数据，先执行 bgi init[/yellow]")
        return

    table = Table(title=f"🥒 苦瓜记录 (最近 {min(days, len(records))} 天)")
    table.add_column("日期", style="cyan")
    table.add_column("加班", style="red")
    table.add_column("会议", style="yellow")
    table.add_column("通勤", style="magenta")
    table.add_column("老板", style="red")
    table.add_column("需求变更", style="yellow")
    table.add_column("总分", style="bold red")
    table.add_column("备注")

    for r in records[-days:]:
        total = r["overtime"] + r["meeting"] + r["commute"] + r["boss"] + r["req_change"]
        emoji = "🟢" if total <= 10 else "🟡" if total <= 20 else "🟠" if total <= 30 else "🔴" if total <= 40 else "💀"
        table.add_row(
            str(r["record_date"]),
            str(r["overtime"]), str(r["meeting"]), str(r["commute"]),
            str(r["boss"]), str(r["req_change"]),
            f"{emoji} {total}",
            r.get("note", "")[:15],
        )

    console.print(table)


@cli.command()
def analyze():
    """📊 分析苦瓜数据 (统计 + 趋势 + 预测)"""
    df = load_dataframe()
    if df.empty:
        console.print("[yellow]暂无数据，先执行 bgi init[/yellow]")
        return

    s = summary(df)
    p = predict_tomorrow(df)

    console.print(Panel.fit("[bold]🥒 苦瓜指数 — 数据分析报告[/bold]", border_style="red"))

    console.print("\n[bold]📊 统计摘要[/bold]")
    for k, v in s.items():
        if k == "维度均值":
            continue
        console.print(f"  {k}: [bold]{v}[/bold]")

    console.print("\n[bold]🎯 维度均值[/bold]")
    if "维度均值" in s:
        for k, v in s["维度均值"].items():
            bar = "█" * int(v) + "░" * (10 - int(v))
            console.print(f"  {k}: {bar} [bold]{v}[/bold]/10")

    console.print(f"\n[bold]🔮 明日预测[/bold]")
    console.print(f"  预测苦瓜值: [bold red]{p.get('预测苦瓜值', 'N/A')}[/bold red]")
    console.print(f"  建议: [bold]{p.get('建议', 'N/A')}[/bold]")


@cli.command()
def chart():
    """📈 生成可视化图表 (雷达图 + K线图 + 热力图)"""
    df = load_dataframe()
    if df.empty:
        console.print("[yellow]暂无数据，先执行 bgi init[/yellow]")
        return

    s = summary(df)
    with console.status("[bold yellow]生成图表中..."):
        r = radar_chart(s.get("维度均值", {}))
        b = bittersweet_chart(df)
        h = heatmap(df)

    console.print("[bold green]✅ 图表已生成：[/bold green]")
    console.print(f"  🎯 雷达图: {r}")
    console.print(f"  📈 K线图: {b}")
    console.print(f"  🔍 热力图: {h}")


if __name__ == "__main__":
    cli()
