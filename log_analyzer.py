import re
import sqlite3
import csv
import argparse
import sys
from collections import Counter
from datetime import datetime

# Configuration
LOG_FILE = '01_Mini_Log_Analyzer.log'
DB_FILE = 'logs.db'
CSV_FILE = 'log_summary.csv'

# Regex pattern for parsing log lines
# Example: [2025-10-14 18:35:53 +0800] [8] [CRITICAL] WORKER TIMEOUT (pid:1853)
LOG_PATTERN = re.compile(r'^\[(.*?)\] \[(.*?)\] \[(.*?)\] (.*)$')

def init_db():
    """Initialize the SQLite database."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            pid TEXT,
            level TEXT,
            message TEXT
        )
    ''')
    # Clear existing data to avoid duplicates on re-run (optional, but good for idempotent runs during dev)
    cursor.execute('DELETE FROM logs')
    conn.commit()
    return conn

def parse_logs(log_file, conn):
    """Parse the log file and store entries in the database."""
    cursor = conn.cursor()
    log_counts = Counter()
    malformed_lines = 0
    
    print(f"Reading log file: {log_file}...")
    
    with open(log_file, 'r') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
                
            match = LOG_PATTERN.match(line)
            if match:
                timestamp, pid, level, message = match.groups()
                cursor.execute('INSERT INTO logs (timestamp, pid, level, message) VALUES (?, ?, ?, ?)', 
                               (timestamp, pid, level, message))
                log_counts[level] += 1
            else:
                malformed_lines += 1
                
    conn.commit()
    print(f"Processed logs. Malformed lines: {malformed_lines}")
    return log_counts

def export_summary(log_counts, top_errors):
    """Export summary to a CSV file."""
    print(f"Exporting summary to {CSV_FILE}...")
    with open(CSV_FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        
        # Write Log Level Counts
        writer.writerow(['Log Level', 'Count'])
        for level, count in log_counts.items():
            writer.writerow([level, count])
            
        writer.writerow([]) # Empty line
        
        # Write Top Errors
        writer.writerow(['Top 3 Error Messages', 'Count'])
        for message, count in top_errors:
            writer.writerow([message, count])

def get_top_errors(conn):
    """Retrieve top 3 error messages from the database, grouped by normalized message."""
    cursor = conn.cursor()
    cursor.execute("SELECT message FROM logs WHERE level = 'ERROR'")
    errors = cursor.fetchall()
    
    normalized_errors = []
    for (msg,) in errors:
        # Normalize message: remove PID (e.g., "(pid:1234)" -> "(pid:N)")
        normalized_msg = re.sub(r'\(pid:\d+\)', '(pid:N)', msg)
        normalized_errors.append(normalized_msg)
        
    return Counter(normalized_errors).most_common(3)

def main():
    parser = argparse.ArgumentParser(description='Analyze log files.')
    parser.add_argument('--level', help='Filter output by log level (INFO, WARNING, ERROR, CRITICAL)')
    args = parser.parse_args()

    conn = init_db()
    
    try:
        log_counts = parse_logs(LOG_FILE, conn)
        
        # Get top errors
        top_errors = get_top_errors(conn)
        
        # Export summary
        export_summary(log_counts, top_errors)
        
        # Command line output based on arguments
        if args.level:
            level = args.level.upper()
            print(f"\nFiltering by level: {level}")
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM logs WHERE level = ?', (level,))
            rows = cursor.fetchall()
            for row in rows:
                print(row)
            print(f"Total {level} records: {len(rows)}")
            
    except FileNotFoundError:
        print(f"Error: Log file '{LOG_FILE}' not found.")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        conn.close()

if __name__ == '__main__':
    main()
