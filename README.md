# PySentinel – System Health Snapshot

Week 1 of the SkillMe Python Internship · Kotha Sanjay Bhargav

Run `python monitor.py` in the project folder with Python 3. No external packages are required.
Enter a folder path or press Enter to scan the current directory. The script reports space on the selected drive and lists up to five files, largest first.

## Sample terminal output

```text
Enter folder path (Enter = current folder): demo
PySentinel - System Health Snapshot
Date & Time: 29-12-2026 20:38:32
Total: 100.00 GB | Used: 40.00 GB | Free: 60.00 GB
Disk usage: 40.00% | Free: 60.00%
Folder: demo
Folder size: 6.0 MB
Top 5 largest files
1. photo.jpg - 5.0 MB
2. notes.pdf - 1.0 MB
Report saved to health_log.txt
```

## How it works

- `disk_usage(path)` returns total, used and free space in GB.
- `folder_size(path)` totals accessible files in the directory tree in bytes.
- `largest_files(path, n)` returns up to n (size, filepath) pairs in descending order.
- `human_size(num_bytes)` formats bytes using the guide's 1024-based KB, MB and GB units.

Each run appends one summary line to health_log.txt beside the script.
The log stays local. Example entries from test runs are in [health_log.sample.txt](health_log.sample.txt).

## Checks

Try a folder with files, an empty folder, a missing path and a blank input.
Missing paths show a message and log N/A for folder size, with disk data from the current drive.
Inaccessible files and symbolic links are skipped, so totals can be incomplete.
