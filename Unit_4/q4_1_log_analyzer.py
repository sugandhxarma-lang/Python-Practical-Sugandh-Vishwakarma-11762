# Name: Sugandh Vishwakarma
# Roll Number: 11762
# Unit: Unit 4
# Question Number: 4.1 - Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime
import re

LOG_FILE = "server.log"
REPORT_FILE = "report.txt"
AUDIT_FILE = "audit.txt"

SAMPLE_LOGS = [
    "2026-12-01 09:00:01 INFO Server started successfully on port 8080",
    "2026-12-01 09:02:15 INFO Connected to primary database cluster",
    "2026-12-01 09:05:30 WARNING High memory usage detected on worker-1",
    "2026-12-01 09:07:42 INFO User login succeeded for admin",
    "2026-12-01 09:10:00 ERROR Failed to reach payment gateway timeout",
    "2026-12-01 09:11:12 INFO Retrying payment gateway connection",
    "2026-12-01 09:12:45 INFO Payment gateway reconnected successfully",
    "2026-12-01 09:15:20 WARNING Disk space running low on volume /var/log",
    "2026-12-01 09:18:03 INFO Scheduled backup job started",
    "2026-12-01 09:20:55 ERROR Database query timeout on orders table",
    "2026-12-01 09:22:10 INFO Cache warmed up with 1200 entries",
    "2026-12-01 09:25:01 WARNING Slow API response time on /api/v1/reports",
    "2026-12-01 09:28:33 INFO User logout completed for guest_104",
    "2026-12-01 09:30:19 ERROR Authentication token expired for service-bot",
    "2026-12-01 09:33:47 INFO New authentication token issued",
    "2026-12-01 09:35:00 INFO Health check passed for all microservices",
    "2026-12-01 09:38:22 WARNING CPU spike observed on node-3",
    "2026-12-01 09:40:11 INFO Auto-scaling added one worker instance",
    "2026-12-01 09:43:58 ERROR Failed to send email notification SMTP error",
    "2026-12-01 09:45:00 INFO Server metrics exported to monitoring dashboard",
]


def create_sample_log():
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        for line in SAMPLE_LOGS:
            f.write(line + "\n")


def analyze_log():
    total_lines = 0
    total_words = 0
    total_chars = 0
    severity_counts = Counter({"INFO": 0, "WARNING": 0, "ERROR": 0})
    word_freq = Counter()

    with open(LOG_FILE, "r", encoding="utf-8") as f:
        for line in f:
            total_lines += 1
            total_chars += len(line)
            words = line.split()
            total_words += len(words)

            for level in ("INFO", "WARNING", "ERROR"):
                if f" {level} " in line:
                    severity_counts[level] += 1

            cleaned = re.findall(r"[a-zA-Z]{3,}", line.lower())
            word_freq.update(cleaned)

    top_5_words = word_freq.most_common(5)

    report_lines = [
        "=== SERVER LOG ANALYSIS REPORT ===",
        f"Log File Analyzed : {LOG_FILE}",
        f"Total Lines       : {total_lines}",
        f"Total Words       : {total_words}",
        f"Total Characters  : {total_chars}",
        "",
        "Severity Breakdown:",
        f"  INFO    : {severity_counts['INFO']}",
        f"  WARNING : {severity_counts['WARNING']}",
        f"  ERROR   : {severity_counts['ERROR']}",
        "",
        "Top 5 Most Frequent Words:",
    ]
    for word, count in top_5_words:
        report_lines.append(f"  - {word}: {count}")

    report_text = "\n".join(report_lines) + "\n"

    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write(report_text)

    with open(AUDIT_FILE, "a", encoding="utf-8") as f:
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{ts}] Analyzed {LOG_FILE} ({total_lines} lines) -> Generated {REPORT_FILE}\n")

    print(report_text)
    print(f"Audit log appended to {AUDIT_FILE}.")


def main():
    create_sample_log()
    analyze_log()


if __name__ == "__main__":
    main()
