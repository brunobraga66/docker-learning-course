import csv
import sys

# Small fixture application for container packaging exercises.
with open(sys.argv[1], newline='', encoding='utf-8') as file:
    rows = csv.DictReader(file)
    print(sum(int(row['parts']) for row in rows))
