import os
import shutil
from datetime import datetime

# Function 1: Convert bytes into readable units
def human_size(num_bytes):
    for unit in ["B", "KiB", "MiB", "GiB", "TiB"]:
        if num_bytes < 1024 or unit == "TiB":
            return f"{num_bytes:.2f} {unit}"

        num_bytes = num_bytes / 1024


# Function 2: Check disk storage
def disk_usage(path):
    total, used, free = shutil.disk_usage(path)
    return total, used, free


# Function 3: Calculate folder size
def folder_size(path):
    total_size = 0

    for root, dirs, files in os.walk(path):
        for file in files:
            file_path = os.path.join(root, file)

            try:
                total_size += os.path.getsize(file_path)
            except OSError:
                continue

    return total_size


# Function 4: Find largest files
def largest_files(path, n=5):
    file_list = []

    for root, dirs, files in os.walk(path):
        for file in files:
            file_path = os.path.join(root, file)

            try:
                size = os.path.getsize(file_path)
                file_list.append((file_path, size))
            except OSError:
                continue

    file_list.sort(key=lambda x: x[1], reverse=True)

    return file_list[:n]

# Main program
total, used, free = disk_usage("C:/")

usage = (used / total) * 100

current_time = datetime.now().strftime(
    "%d-%m-%Y %H:%M:%S"
)

report = []

report.append("=" * 40)
report.append("PySentinel - System Health Monitor")
report.append("=" * 40)
report.append(f"Date & Time : {current_time}")
report.append(f"Total Space : {human_size(total)}")
report.append(f"Used Space  : {human_size(used)}")
report.append(f"Free Space  : {human_size(free)}")
report.append(f"Disk Usage  : {usage:.2f}%")
report.append("=" * 40)

# Folder monitoring
folder = input("Enter folder path: ").strip().strip('"')

if os.path.isdir(folder):

    size = folder_size(folder)

    report.append(f"Folder Path : {folder}")
    report.append(f"Folder Size : {human_size(size)}")

    report.append("=" * 40)
    report.append("Top 5 Largest Files")
    report.append("=" * 40)

    files = largest_files(folder, 5)

    if not files:
        report.append("No accessible files found.")

    for index, (file, size) in enumerate(files, 1):
        report.append(
            f"{index}. {os.path.basename(file)}"
            f" - {human_size(size)}"
        )

else:
    report.append("Invalid or inaccessible folder path!")

report.append("=" * 40)

# Convert report into text
final_report = "\n".join(report)

# Display report
print(final_report)

# Save report automatically
log_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "health_log.txt"
)

try:
    with open(log_path, "a", encoding="utf-8") as log:
        log.write(final_report + "\n\n")

    print("Report saved to health_log.txt")

except OSError as error:
    print("Unable to save report:", error)