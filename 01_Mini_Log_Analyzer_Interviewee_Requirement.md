## Problem Statement
You are given a log file that contains entries like this:

    [2025-10-14 18:35:53 +0800] [8] [CRITICAL] WORKER TIMEOUT (pid:1853)
    [2025-10-14 18:35:54 +0800] [8] [ERROR] Worker (pid:1853) was sent SIGKILL! Perhaps out of memory?
    [2025-10-14 18:35:54 +0800] [1893] [INFO] Booting worker with pid: 1893

Your task is to build a Python script (log_analyzer.py) that analyzes this file (01_Mini_Log_Analyzer.log) and outputs a summary.

## Functional Requirement
1. Read the log file (logs.txt).

2. Count how many times each log level appears (INFO, WARNING, ERROR, CRITICAL).

3. Store log file's content into a SQL database.

4. Output summary by exporting it into an excel file.

5. (Bonus) Allow filtering by log level (e.g. --level ERROR) via command-line argument.

6. (Bonus) Show the top 3 most frequent error messages (grouped by message text).

7. (Bonus) Gracefully handle malformed log lines.

## Hints
1. Keep your code readable and structured.

2. You may use only the Python standard library.