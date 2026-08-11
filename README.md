# 🥒 苦瓜指数 (Bitter-Gourd Index)

> 用数据科学的方式，严肃地量化打工人的日常"苦逼"程度。

[![Python](https://img.shields.io/badge/Python-3.12-blue)](https://www.python.org/)
[![MySQL](https://img.shields.io/badge/MySQL-8.0-orange)](https://www.mysql.com/)
[![Node.js](https://img.shields.io/badge/Node.js-22-green)](https://nodejs.org/)
[![Java](https://img.shields.io/badge/Java-17-red)](https://adoptium.net/)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)

## 📖 这是什么？

每天花 30 秒记录 5 个苦瓜维度（加班、会议、通勤、老板、需求变更），系统会：

- 📊 统计分析你的苦瓜趋势
- 📈 生成苦瓜K线图、雷达图、热力图
- 🔮 预测明天的苦瓜值
- 🌐 Web 仪表盘展示

**目标人群：** 自嘲式打工人、数据玩梗爱好者、想用图表跟老板"讲道理"的勇士

## 🛠️ 技术栈

| 技术 | 用途 |
|------|------|
| **Python** + **Anaconda** | CLI 工具、数据分析、图表生成 |
| **MySQL** | 苦瓜数据存储 |
| **Node.js** + **Express** | Web 仪表盘 |
| **Java** + **Maven** | JDBC 数据导出工具 |
| **Git** + **GitHub** | 版本控制 |

## 🚀 快速开始

### 1. 初始化数据库

```bash
mysql -u root < scripts/init_db.sql
# 或者
python -m bgi.cli init
```

### 2. 安装 Python 依赖

```bash
conda env create -f environment.yml
conda activate bgi
```

### 3. 记录今日苦瓜

```bash
python -m bgi.cli add
```

### 4. 查看分析

```bash
python -m bgi.cli list      # 历史记录
python -m bgi.cli analyze   # 数据分析
python -m bgi.cli chart     # 生成图表
```

### 5. 启动 Web 仪表盘

```bash
cd web
npm install
npm start
# 打开 http://localhost:3000
```

### 6. 导出 CSV (Java)

```bash
cd java-export
mvn package
java -jar target/bgi-exporter-1.0.0.jar ../data/export.csv
```

## 📁 项目结构

```
bitter-gourd-index/
├── bgi/                  # Python 核心包
│   ├── cli.py            # CLI 入口
│   ├── db.py             # MySQL 操作
│   ├── models.py         # 数据模型
│   ├── analyzer.py       # 分析引擎
│   └── visualizer.py     # 图表生成
├── web/                  # Node.js 仪表盘
│   ├── server.js         # Express 服务
│   └── views/index.ejs   # 前端页面
├── java-export/          # Java 导出工具
│   ├── pom.xml           # Maven 配置
│   └── src/.../DataExporter.java
├── scripts/init_db.sql   # 数据库初始化
└── data/                 # 图表 & CSV 输出
```

## 📊 示例输出

```
🥒 苦瓜指数 — 数据分析报告
─────────────────────────────
📊 统计摘要
  总记录数: 14
  平均苦瓜值: 24.6
  最高苦瓜值: 46
  苦瓜趋势: 📈 上升
  最多苦源: 需求变更苦

🔮 明日预测
  预测苦瓜值: 27.3
  建议: 🟠 做好心理准备
```

## 👤 作者

GitHub: [sanyisheng](https://github.com/sanyisheng)
