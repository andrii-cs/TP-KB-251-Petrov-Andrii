students = [
    {"name": "Olena", "grade": 87},
    {"name": "Andrii", "grade": 95},
    {"name": "Maksym", "grade": 72},
    {"name": "Iryna", "grade": 90},
    {"name": "Bohdan", "grade": 64},
]

by_name = sorted(students, key=lambda s: s["name"])
by_grade = sorted(students, key=lambda s: s["grade"], reverse=True)

print("Sorted by name:")
for s in by_name:
    print(s["name"], s["grade"])

print("\nSorted by grade:")
for s in by_grade:
    print(s["name"], s["grade"])