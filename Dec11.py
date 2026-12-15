import csv
from pathlib import Path

# Find Student.csv in the same folder as Dec11.py
csv_path = Path(__file__).with_name("Student.csv")

with csv_path.open("r", newline="", encoding="utf-8-sig") as f:
    # Read each row as a list
    for row in csv.reader(f):
        print(row)

    # Go back to the header so DictReader can read the file again
    f.seek(0)

    # Read each student as a dictionary
    for student in csv.DictReader(f):
        print(student)

# Append one student after reading
with csv_path.open("a", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([106, "Radha", "ML", 2300])

print("Added Radha to", csv_path)