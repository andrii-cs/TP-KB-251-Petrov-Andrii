class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name}, {self.age}"


students = [
    Student("Olena", 19),
    Student("Andrii", 18),
    Student("Maksym", 21),
    Student("Iryna", 20),
]

print("Sorted by name:")
for s in sorted(students, key=lambda s: s.name):
    print(s)

print("\nSorted by age:")
for s in sorted(students, key=lambda s: s.age):
    print(s)