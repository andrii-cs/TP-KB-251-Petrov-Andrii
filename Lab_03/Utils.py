import csv
from Student import Student
from StudentList import StudentList


class FileUtils:
    def __init__(self, fileName):
        self.fileName = fileName

    def load(self):
        studentList = StudentList()
        with open(self.fileName, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                student = Student(row["name"], row["phone"], row["email"], row["group"])
                studentList.addStudent(student)
        return studentList

    def save(self, studentList):
        with open(self.fileName, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=["name", "phone", "email", "group"])
            writer.writeheader()
            for student in studentList.students:
                writer.writerow({"name": student.name, "phone": student.phone, "email": student.email, "group": student.group})