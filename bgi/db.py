"""MySQL 数据库操作"""

import pymysql
from datetime import date
from typing import Optional
from .models import BitterRecord

# 配置：root 无密码（本地开发）
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "bgi_db",
    "charset": "utf8mb4",
    "cursorclass": pymysql.cursors.DictCursor,
}


def get_conn():
    """获取数据库连接"""
    return pymysql.connect(**DB_CONFIG)


def init_db():
    """执行初始化 SQL"""
    import os
    sql_path = os.path.join(os.path.dirname(__file__), "..", "scripts", "init_db.sql")
    with open(sql_path, "r", encoding="utf-8") as f:
        sql = f.read()
    conn = pymysql.connect(
        host=DB_CONFIG["host"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        charset=DB_CONFIG["charset"],
    )
    try:
        with conn.cursor() as cur:
            for statement in sql.split(";"):
                stmt = statement.strip()
                if stmt and not stmt.startswith("--"):
                    cur.execute(stmt)
        conn.commit()
        return True
    finally:
        conn.close()


def insert_record(record: BitterRecord) -> int:
    """插入一条记录"""
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """INSERT INTO bitter_records (record_date, overtime, meeting, commute, boss, req_change, note)
                   VALUES (%s, %s, %s, %s, %s, %s, %s)
                   ON DUPLICATE KEY UPDATE
                   overtime=%s, meeting=%s, commute=%s, boss=%s, req_change=%s, note=%s""",
                (
                    record.record_date, record.overtime, record.meeting,
                    record.commute, record.boss, record.req_change, record.note,
                    record.overtime, record.meeting, record.commute,
                    record.boss, record.req_change, record.note,
                ),
            )
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()


def get_all_records() -> list[dict]:
    """获取全部记录"""
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM bitter_records ORDER BY record_date")
            return cur.fetchall()
    finally:
        conn.close()


def get_record_by_date(d: date) -> Optional[dict]:
    """按日期查询"""
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM bitter_records WHERE record_date = %s", (d,))
            return cur.fetchone()
    finally:
        conn.close()
