package bgi;

import java.io.FileWriter;
import java.io.IOException;
import java.io.PrintWriter;
import java.sql.*;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;

/**
 * 苦瓜指数 (BGI) 数据导出工具
 * 使用 JDBC 连接 MySQL，将 bitter_records 表导出为 CSV 文件
 *
 * 用法: java -jar bgi-exporter.jar [输出路径]
 * 默认输出: data/export_yyyyMMdd_HHmmss.csv
 */
public class DataExporter {

    // MySQL 连接配置
    private static final String JDBC_URL  = "jdbc:mysql://localhost:3306/bgi_db?useSSL=false&allowPublicKeyRetrieval=true&serverTimezone=Asia/Shanghai";
    private static final String USER      = "root";
    private static final String PASSWORD  = "";

    public static void main(String[] args) {
        String outputPath;
        if (args.length > 0) {
            outputPath = args[0];
        } else {
            String timestamp = LocalDateTime.now().format(DateTimeFormatter.ofPattern("yyyyMMdd_HHmmss"));
            outputPath = "data/export_" + timestamp + ".csv";
        }

        System.out.println("🥒 苦瓜指数数据导出工具 (JDBC → CSV)");
        System.out.println("============================================");

        // 确保输出目录存在
        java.io.File outFile = new java.io.File(outputPath);
        java.io.File parentDir = outFile.getParentFile();
        if (parentDir != null && !parentDir.exists()) {
            parentDir.mkdirs();
        }

        String sql = "SELECT id, record_date, overtime, meeting, commute, boss, req_change, note, created_at " +
                     "FROM bitter_records ORDER BY record_date";

        try (Connection conn = DriverManager.getConnection(JDBC_URL, USER, PASSWORD);
             Statement stmt = conn.createStatement();
             ResultSet rs = stmt.executeQuery(sql);
             PrintWriter writer = new PrintWriter(new FileWriter(outputPath))) {

            // 写入 CSV 表头
            writer.println("id,record_date,overtime,meeting,commute,boss,req_change,note,created_at");

            int count = 0;
            while (rs.next()) {
                writer.printf("%d,%s,%d,%d,%d,%d,%d,\"%s\",%s%n",
                    rs.getInt("id"),
                    rs.getDate("record_date"),
                    rs.getInt("overtime"),
                    rs.getInt("meeting"),
                    rs.getInt("commute"),
                    rs.getInt("boss"),
                    rs.getInt("req_change"),
                    escapeCsv(rs.getString("note")),
                    rs.getTimestamp("created_at")
                );
                count++;
            }

            System.out.printf("✅ 导出成功！%d 条记录 → %s%n", count, outputPath);

        } catch (SQLException e) {
            System.err.println("❌ 数据库错误: " + e.getMessage());
            System.err.println("   请确认 MySQL 服务已启动，且已执行 scripts/init_db.sql");
            System.exit(1);
        } catch (IOException e) {
            System.err.println("❌ 文件写入错误: " + e.getMessage());
            System.exit(1);
        }
    }

    private static String escapeCsv(String value) {
        if (value == null || value.isEmpty()) return "";
        return value.replace("\"", "\"\"");
    }
}
