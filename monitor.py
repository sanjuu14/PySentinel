"""PySentinel Week 1. Run with python monitor.py."""
import os
import shutil
from datetime import datetime
from pathlib import Path

LOG = Path(__file__).resolve().with_name("health_log.txt")


def human_size(num_bytes):
    # The task guide uses 1024 bytes per KB.
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if num_bytes < 1024 or unit == "TB":
            return f"{num_bytes:.1f} {unit}"
        num_bytes /= 1024


def disk_usage(path):
    total, used, free = shutil.disk_usage(path)
    return total / 1024**3, used / 1024**3, free / 1024**3


def file_sizes(path):
    for root, dirs, files in os.walk(path):
        for name in files:
            filepath = os.path.join(root, name)
            try:
                if not os.path.islink(filepath):
                    yield os.path.getsize(filepath), filepath
            except OSError:
                continue


def folder_size(path):
    return sum(size for size, filepath in file_sizes(path))


def largest_files(path, n=5):
    return sorted(file_sizes(path), reverse=True)[:max(0, n)]


def main():
    folder = input("Enter folder path (Enter = current folder): ").strip().strip('"') or "."
    now = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    valid = os.path.isdir(folder)
    folder_text = "N/A"
    free_text = "N/A"
    print("PySentinel - System Health Snapshot")
    print("Date & Time:", now)
    try:
        total, used, free = disk_usage(folder if valid else ".")
        print(f"Total: {total:.2f} GB | Used: {used:.2f} GB | Free: {free:.2f} GB")
        if total:
            free_text = f"{100 * free / total:.2f}%"
            print(f"Disk usage: {100 * used / total:.2f}% | Free: {free_text}")
    except OSError:
        print("Disk information unavailable.")

    if valid:
        folder_text = human_size(folder_size(folder))
        print("Folder:", folder)
        print("Folder size:", folder_text)
        print("Top 5 largest files")
        files = largest_files(folder)
        if not files:
            print("No accessible files found.")
        for i, (size, filepath) in enumerate(files, 1):
            print(f"{i}. {os.path.relpath(filepath, folder)} - {human_size(size)}")
    else:
        print("Invalid or inaccessible folder path!")

    summary = f"{now} | Free disk: {free_text} | Folder size: {folder_text}"
    try:
        with LOG.open("a", encoding="utf-8") as log:
            print(summary, file=log)
        print("Report saved to health_log.txt")
    except OSError as error:
        print("Unable to save report:", error)


if __name__ == "__main__":
    main()
