# Name: Kunal Kumar Sinha
# Roll Number: RU-25-10727
# Unit: 4
# Question: 4.1

from collections import Counter
from datetime import datetime

logs = [
    "2026-12-18 10:00:00 INFO Server started successfully",
    "2026-12-18 10:01:00 WARNING High memory usage detected",
    "2026-12-18 10:02:00 ERROR Database connection failed",
    "2026-12-18 10:03:00 INFO User logged in",
    "2026-12-18 10:04:00 INFO Request processed successfully",
    "2026-12-18 10:05:00 WARNING Disk space running low",
    "2026-12-18 10:06:00 ERROR File not found",
    "2026-12-18 10:07:00 INFO Backup completed",
    "2026-12-18 10:08:00 INFO Server running normally",
    "2026-12-18 10:09:00 WARNING Slow network detected",
    "2026-12-18 10:10:00 ERROR Login failed",
    "2026-12-18 10:11:00 INFO User logged out",
    "2026-12-18 10:12:00 INFO Data saved successfully",
    "2026-12-18 10:13:00 WARNING CPU usage high",
    "2026-12-18 10:14:00 ERROR Database error occurred",
    "2026-12-18 10:15:00 INFO Service restarted",
    "2026-12-18 10:16:00 INFO Request completed",
    "2026-12-18 10:17:00 WARNING Memory usage high",
    "2026-12-18 10:18:00 ERROR Server connection lost",
    "2026-12-18 10:19:00 INFO System running successfully"
]

# Create server log file
with open("server.log", "w") as file:
    for log in logs:
        file.write(log + "\n")

# Read log file
with open("server.log", "r") as file:
    data = file.read()

lines = data.splitlines()
words = data.split()

# Count severity levels
severity = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

for line in lines:
    for level in severity:
        if level in line:
            severity[level] += 1

# Count frequent words
word_count = Counter(
    word.strip(".,:!?").lower() for word in words
)

top_words = word_count.most_common(5)

# Generate report
report = f"""
===== SERVER LOG ANALYSIS REPORT =====

Total Lines: {len(lines)}
Total Words: {len(words)}
Total Characters: {len(data)}

Severity Report:
INFO: {severity['INFO']}
WARNING: {severity['WARNING']}
ERROR: {severity['ERROR']}

Top 5 Frequent Words:
"""

for word, count in top_words:
    report += f"{word}: {count}\n"

# Write report file
with open("report.txt", "w") as file:
    file.write(report)

# Append timestamp to audit file
with open("audit.txt", "a") as file:
    file.write("Executed at: " + str(datetime.now()) + "\n")

print(report)
print("Report saved in report.txt")
print("Audit timestamp saved in audit.txt")