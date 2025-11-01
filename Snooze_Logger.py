
import csv
from datetime import datetime

def log_snooze():
    with open('snooze_log.csv', 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([datetime.now().isoformat()])

if __name__ == '__main__':
    log_snooze()
    print("Snooze logged!")
