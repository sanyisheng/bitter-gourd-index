-- 苦瓜指数 (Bitter-Gourd Index) 数据库初始化
CREATE DATABASE IF NOT EXISTS bgi_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE bgi_db;

DROP TABLE IF EXISTS bitter_records;

CREATE TABLE bitter_records (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    record_date DATE NOT NULL,
    overtime    INT NOT NULL DEFAULT 0 COMMENT '加班苦 (0-10)',
    meeting     INT NOT NULL DEFAULT 0 COMMENT '会议苦 (0-10)',
    commute     INT NOT NULL DEFAULT 0 COMMENT '通勤苦 (0-10)',
    boss        INT NOT NULL DEFAULT 0 COMMENT '老板苦 (0-10)',
    req_change  INT NOT NULL DEFAULT 0 COMMENT '需求变更苦 (0-10)',
    note        VARCHAR(255) DEFAULT '' COMMENT '备注/吐槽',
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY uk_date (record_date)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='每日苦瓜记录';

-- 样本数据：过去14天
INSERT INTO bitter_records (record_date, overtime, meeting, commute, boss, req_change, note) VALUES
('2026-07-28', 7, 5, 3, 2, 8, '需求又改了，第4版了'),
('2026-07-29', 8, 6, 4, 5, 6, '老板站会说了1小时'),
('2026-07-30', 3, 2, 2, 0, 1, '周五摸鱼，岁月静好'),
('2026-07-31', 9, 8, 5, 7, 9, '周六加班，开会+改需求'),
('2026-08-01', 5, 3, 1, 1, 4, '周日稍微好点'),
('2026-08-02', 6, 7, 3, 4, 7, '周一综合症'),
('2026-08-03', 7, 5, 4, 6, 5, '普普通通的苦'),
('2026-08-04', 4, 3, 2, 2, 3, '开会少了，舒服'),
('2026-08-05', 8, 9, 6, 8, 8, '年底冲刺，要命'),
('2026-08-06', 9, 7, 5, 9, 7, '老板今天心情不好'),
('2026-08-07', 5, 4, 3, 3, 5, '恢复正常'),
('2026-08-08', 3, 2, 2, 1, 2, '周五+下午茶，治愈'),
('2026-08-09', 6, 5, 4, 5, 6, '苦瓜值稳定输出'),
('2026-08-10', 7, 6, 5, 4, 8, '需求变更：推翻重来');
