/**
 * 苦瓜指数 (BGI) Web 仪表盘
 * Express + EJS + MySQL
 */
const express = require("express");
const mysql = require("mysql2/promise");
const path = require("path");

const app = express();
const PORT = 3000;

// MySQL 连接池
const pool = mysql.createPool({
  host: "localhost",
  user: "root",
  password: "",
  database: "bgi_db",
  charset: "utf8mb4",
  waitForConnections: true,
  connectionLimit: 5,
});

// 视图引擎
app.set("view engine", "ejs");
app.set("views", path.join(__dirname, "views"));
app.use(express.static(path.join(__dirname, "public")));

// 首页 —— 仪表盘
app.get("/", async (req, res) => {
  try {
    const [records] = await pool.query(
      "SELECT * FROM bitter_records ORDER BY record_date"
    );

    // 计算统计数据
    const dims = ["overtime", "meeting", "commute", "boss", "req_change"];
    const dimLabels = ["加班苦", "会议苦", "通勤苦", "老板苦", "需求变更苦"];

    const totals = records.map((r) =>
      dims.reduce((s, d) => s + r[d], 0)
    );
    const avgTotal = totals.length
      ? (totals.reduce((a, b) => a + b, 0) / totals.length).toFixed(1)
      : 0;
    const maxTotal = totals.length ? Math.max(...totals) : 0;
    const minTotal = totals.length ? Math.min(...totals) : 0;

    // 维度均值
    const dimAvgs = dims.map((d, i) => ({
      label: dimLabels[i],
      value: records.length
        ? (records.reduce((s, r) => s + r[d], 0) / records.length).toFixed(1)
        : 0,
    }));

    // 预测明天的苦瓜值
    const recent = totals.slice(-7);
    const recentAvg = recent.length
      ? recent.reduce((a, b) => a + b, 0) / recent.length
      : 0;

    res.render("index", {
      records,
      avgTotal,
      maxTotal,
      minTotal,
      dimAvgs,
      recentAvg,
      totalRecords: records.length,
    });
  } catch (err) {
    res.status(500).send(`数据库错误: ${err.message}`);
  }
});

// API 端点 —— 返回 JSON
app.get("/api/records", async (req, res) => {
  try {
    const [records] = await pool.query(
      "SELECT * FROM bitter_records ORDER BY record_date"
    );
    res.json(records);
  } catch (err) {
    res.status(500).json({ error: err.message });
  }
});

app.listen(PORT, () => {
  console.log(`🥒 苦瓜指数仪表盘已启动: http://localhost:${PORT}`);
  console.log(`   API: http://localhost:${PORT}/api/records`);
});
