logs = [
    "2026-01-02 10:15:32 ERROR Database connection failed",
    "2026-01-02 10:16:10 INFO User logged in",
    "2026-01-02 10:17:45 WARNING Disk space low",
    "2026-01-02 10:18:02 ERROR Database connection failed",
    "2026-01-02 10:19:30 INFO File uploaded",
    "2026-01-02 10:20:55 ERROR Timeout occurred"
]

log_counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
error_messages = {}

for log in logs:
    parts = log.split()
    level = parts[2]
    message = " ".join(parts[3:])

    log_counts[level] += 1

    if level == "ERROR":
        error_messages[message] = error_messages.get(message, 0) + 1

most_common_error = max(error_messages, key=error_messages.get)

log_counts["most_common_error"] = most_common_error

print("Log Analysis Result:")
print(log_counts)
