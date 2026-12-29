# PySentinel – Automated Web Intelligence & System Monitor

## Week 1 – System Health Snapshot

### Project Overview

PySentinel is a Python-based monitoring tool designed
to analyse system storage, calculate folder sizes,
identify large files and maintain historical health
reports.

This project is developed as part of the SkillMe
Python Internship.

## Features

- Disk storage monitoring
- Total, used and available space calculation
- Disk usage percentage calculation
- Recursive folder size calculation
- Identification of the top five largest files
- Human-readable storage units
- Automatic date and time recording
- Historical report logging
- Invalid and empty folder handling

## Technologies Used

- Python 3.13
- Visual Studio Code
- Git and GitHub

## Python Modules

| Module | Purpose |
|--------|---------|
| os | File and directory operations |
| shutil | Disk storage monitoring |
| datetime | Date and time recording |

All modules are part of the Python standard library.
No external packages are required.

## Functions Implemented

| Function | Description |
|----------|-------------|
| human_size() | Converts bytes into readable units |
| disk_usage() | Retrieves disk storage information |
| folder_size() | Calculates total folder size |
| largest_files() | Identifies the largest files |

## Project Files

- monitor.py – Main Python program
- health_log.txt – Automatically generated reports
- README.md – Project documentation

## How to Run

1. Install Python 3.
2. Download or clone the repository.
3. Open the project directory in a terminal.
4. Run the following command.

```bash
python monitor.py
```

5. Enter a valid folder path when prompted.

Example:

```text
C:\TestFolder
```

The current implementation monitors the Windows C drive.

## Sample Output

```text
========================================
PySentinel - System Health Monitor
========================================
Date & Time : 29-12-2026 20:38:32
Total Space : 237.97 GiB
Used Space  : 85.46 GiB
Free Space  : 152.52 GiB
Disk Usage  : 35.91%
========================================
Folder Path : C:\TestFolder
Folder Size : 0.00 B
========================================
Top 5 Largest Files
========================================
No accessible files found.
========================================
Report saved to health_log.txt
```

## Testing Results

| Test Case | Result |
|-----------|--------|
| Valid folder | Passed |
| Invalid folder | Passed |
| Empty folder | Passed |
| Largest file sorting | Passed |
| Automatic logging | Passed |
| Multiple execution history | Passed |

## Limitations

Files that cannot be accessed are skipped during
scanning. Reported folder sizes may therefore
exclude inaccessible files.

## Learning Outcomes

- Python functions and loops
- File and directory handling
- Exception handling
- List sorting and lambda functions
- Date and time operations
- Automatic report generation

## Future Enhancements

- Object-oriented monitoring
- JSON-based configuration
- Website uptime monitoring
- Scheduled monitoring
- Automated alerts
- HTML status dashboard

## Author

**Kotha Sanjay Bhargav**

Python Intern – SkillMe